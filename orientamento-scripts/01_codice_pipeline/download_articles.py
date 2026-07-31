#!/usr/bin/env python3
"""
Scarica articoli da database bibliografici a partire da un CSV di query.

Usage:
    .venv/bin/python scripts/download-articles/download_articles.py queries.csv
    .venv/bin/python scripts/download-articles/download_articles.py queries.csv --output results.csv
    .venv/bin/python scripts/download-articles/download_articles.py queries.csv --no-download

CSV di input — colonne:
    engine, query, max_results, oa_only, year_from, year_to, params

CSV di output — colonne:
    engine, query, title, authors, type, year, doi, journal, oa_status,
    oa_pdf_url, citation_count, relevance_score, abstract, keywords, publisher
"""

import csv
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

SCRIPT_DIR = Path(__file__).resolve().parent
DOWNLOAD_DIR = SCRIPT_DIR / "downloads"

CROSSREF_UA = os.environ.get("CROSSREF_USER_AGENT", "ai4educ/1.0 (mailto:unknown)")
OPENALEX_UA = os.environ.get("OPENALEX_USER_AGENT", "ai4educ/1.0 (mailto:unknown)")
SS_API_KEY = os.environ.get("SEMANTIC_SCHOLAR_API_KEY", "")

# Fallback per SS_API_KEY dal .env della console
if not SS_API_KEY:
    console_env = Path(__file__).resolve().parents[3] / "ai4educ-console" / ".env"
    try:
        for line in console_env.read_text(encoding="utf-8").splitlines():
            if line.startswith("SEMANTIC_SCHOLAR_API_KEY="):
                SS_API_KEY = line.split("=", 1)[1].strip().strip("'\"")
                break
    except Exception:
        pass

if not SS_API_KEY:
    print("WARNING: SEMANTIC_SCHOLAR_API_KEY non trovata. Semantic Scholar userà il tier pubblico (rate limit bassissimo).")

OUTPUT_HEADER = [
    "engine", "query", "title", "authors", "type", "year", "doi",
    "journal", "oa_status", "oa_pdf_url", "citation_count",
    "relevance_score", "abstract", "keywords", "publisher",
]

SLEEP_BETWEEN_ROWS = 0.3
SLEEP_BETWEEN_APIS = 0.15
PDF_TIMEOUT = 30

RETRY_STATUSES = {403, 429, 500, 502, 503, 504}
MAX_ATTEMPTS = 5
MAX_RETRY_WAIT = 120  # oltre questa attesa la quota è esaurita, inutile insistere


class QuotaExceeded(Exception):
    """Quota giornaliera del motore esaurita: attendere è inutile."""


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def http_get_json(url, headers, timeout=30, label=""):
    """GET con retry esponenziale su rate-limit ed errori transitori."""
    for attempt in range(MAX_ATTEMPTS):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as e:
            if e.code not in RETRY_STATUSES or attempt == MAX_ATTEMPTS - 1:
                raise
            retry_after = e.headers.get("Retry-After") if e.headers else None
            if retry_after and str(retry_after).strip().isdigit():
                wait = min(int(str(retry_after).strip()), 300)
            elif e.code == 429:
                wait = min(30 * (2 ** attempt), 300)
            else:
                wait = min(5 * (2 ** attempt), 60)
            if wait > MAX_RETRY_WAIT:
                raise QuotaExceeded(
                    f"{label}: quota esaurita (HTTP {e.code}). Riprova tra {wait // 60} min "
                    f"(OpenAlex azzera il budget a mezzanotte UTC)."
                ) from e
            print(f"    {label} HTTP {e.code} ({attempt + 1}/{MAX_ATTEMPTS}), attendo {wait}s...")
            sys.stdout.flush()
            time.sleep(wait)
        except (urllib.error.URLError, TimeoutError) as e:
            if attempt == MAX_ATTEMPTS - 1:
                raise
            wait = min(5 * (2 ** attempt), 60)
            print(f"    {label} errore rete {e!r} ({attempt + 1}/{MAX_ATTEMPTS}), attendo {wait}s...")
            sys.stdout.flush()
            time.sleep(wait)
    raise RuntimeError(f"{label}: retry esauriti")

def slugify(text, max_len=50):
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    text = re.sub(r"\s+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text[:max_len].strip("-")


def fallback(*values):
    for v in values:
        if v is not None and v != "":
            return v
    return ""


def doi_url(doi):
    """DOI come URL canonico. OpenAlex lo restituisce già in forma di URL,
    Crossref e Semantic Scholar no: senza normalizzare esce
    'https://doi.org/https://doi.org/10....'."""
    doi = (doi or "").strip()
    if not doi:
        return ""
    doi = re.sub(r"^(https?://(dx\.)?doi\.org/)+", "", doi, flags=re.IGNORECASE)
    return f"https://doi.org/{doi}" if doi.startswith("10.") else ""


def extract_year(date_str):
    if not date_str:
        return ""
    m = re.search(r"\d{4}", str(date_str))
    return m.group(0) if m else ""


def parse_authors_openalex(authorships):
    names = []
    for a in (authorships or []):
        ad = a.get("author", {})
        name = ad.get("display_name") or ""
        if name:
            names.append(name)
    return "; ".join(names)


def parse_authors_ss(authors):
    names = [a.get("name", "") for a in (authors or []) if a.get("name")]
    return "; ".join(names)


def parse_authors_crossref(authors):
    names = []
    for a in (authors or []):
        given = a.get("given", "")
        family = a.get("family", "")
        name = f"{family}, {given}" if family else given
        if name.strip():
            names.append(name.strip())
    return "; ".join(names)


def clean_xml_abstract(text):
    if not text:
        return ""
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def flatten_abstract(abstract_inverted):
    if not abstract_inverted:
        return ""
    flat = []
    for word, positions in sorted(abstract_inverted.items(), key=lambda x: x[1][0]):
        while len(flat) <= positions[0]:
            flat.append("")
        flat[positions[0]] = word
    return " ".join(flat)


def parse_keywords_openalex(keywords_list):
    if not keywords_list:
        return ""
    return "; ".join(k.get("display_name", "") for k in keywords_list)


def download_pdf(url, dest_dir, filename):
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / filename
    if dest.exists() and dest.stat().st_size > 0:
        return str(dest)

    try:
        resp = requests.get(url, timeout=PDF_TIMEOUT, stream=True)
        resp.raise_for_status()
        chunks = resp.iter_content(chunk_size=8192)
        first = next(chunks, b"")
        ctype = resp.headers.get("Content-Type", "").lower()
        # Evita di salvare pagine HTML di paywall con estensione .pdf
        if not first.startswith(b"%PDF") and "pdf" not in ctype:
            return ""
        with open(dest, "wb") as f:
            f.write(first)
            for chunk in chunks:
                f.write(chunk)
        return str(dest)
    except Exception:
        if dest.exists():
            dest.unlink()
        return ""


# ---------------------------------------------------------------------------
# OpenAlex
# ---------------------------------------------------------------------------

def query_openalex(row):
    query = row["query"]
    max_results = int(row.get("max_results") or 10)
    oa_only = (row.get("oa_only") or "true").strip().lower() != "false"
    year_from = row.get("year_from") or ""
    year_to = row.get("year_to") or ""
    params = json.loads(row.get("params") or "{}")

    sort = params.get("sort", "relevance_score:desc")
    work_type = params.get("type", "")
    language = params.get("language", "")
    cited_by_min = params.get("cited_by_min", "")
    sample = params.get("sample", "")
    group_by = params.get("group_by", "")

    filters = []
    if oa_only:
        filters.append("open_access.is_oa:true")
    if year_from:
        filters.append(f"publication_year:>{int(year_from) - 1}")
    if year_to:
        filters.append(f"publication_year:<{int(year_to) + 1}")
    if work_type:
        filters.append(f"type:{work_type}")
    if language:
        filters.append(f"language:{language}")
    if cited_by_min is not None and cited_by_min != "":
        filters.append(f"cited_by_count:>={int(cited_by_min)}")

    mailto = OPENALEX_UA.split("mailto:")[-1].rstrip(") ") if "mailto:" in OPENALEX_UA else ""

    base_url = "https://api.openalex.org/works"
    qs = {
        "search": query,
        "per_page": min(max_results, 200),
        "sort": sort,
        "mailto": mailto,
    }
    if filters:
        qs["filter"] = ",".join(filters)
    if sample:
        qs["sample"] = sample
    if group_by:
        qs["group_by"] = group_by

    url = f"{base_url}?{urllib.parse.urlencode(qs)}"
    data = http_get_json(url, {"User-Agent": OPENALEX_UA}, label="OpenAlex")

    results = []
    for hit in data.get("results", []):
        oa = hit.get("open_access", {})
        bol = hit.get("best_oa_location") or {}
        prim_loc = hit.get("primary_location") or {}
        source = prim_loc.get("source") or {}

        pdf_url = bol.get("pdf_url") or ""
        if not pdf_url and oa:
            pdf_url = oa.get("oa_url", "")

        results.append({
            "engine": "openalex",
            "query": query,
            "title": fallback(hit.get("title"), ""),
            "authors": parse_authors_openalex(hit.get("authorships")),
            "type": fallback(hit.get("type"), ""),
            "year": str(hit.get("publication_year") or ""),
            "doi": doi_url(hit.get("doi")) or fallback(prim_loc.get("landing_page_url", ""), ""),
            "journal": fallback(source.get("display_name"), ""),
            "oa_status": fallback(oa.get("oa_status"), ""),
            "oa_pdf_url": pdf_url,
            "citation_count": str(hit.get("cited_by_count") or ""),
            "relevance_score": str(hit.get("relevance_score") or ""),
            "abstract": flatten_abstract(hit.get("abstract_inverted_index")),
            "keywords": parse_keywords_openalex(hit.get("keywords")),
            "publisher": fallback(source.get("host_organization_name"), source.get("publisher"), ""),
        })

    return results[:max_results]


# ---------------------------------------------------------------------------
# Semantic Scholar
# ---------------------------------------------------------------------------

def query_semanticscholar(row):
    query = row["query"]
    max_results = int(row.get("max_results") or 10)
    oa_only = (row.get("oa_only") or "true").strip().lower() != "false"
    year_from = row.get("year_from") or ""
    year_to = row.get("year_to") or ""
    params = json.loads(row.get("params") or "{}")

    fields_of_study = params.get("fieldsOfStudy", "")
    venue = params.get("venue", "")
    offset = params.get("offset", 0)
    year = params.get("year", "")

    fields = "title,year,authors,externalIds,openAccessPdf,isOpenAccess,abstract,publicationVenue,fieldsOfStudy,citationCount,journal,publicationTypes"
    base_url = "https://api.semanticscholar.org/graph/v1/paper/search"
    qs = {
        "query": query,
        "limit": min(max_results, 100),
        "offset": offset,
        "fields": fields,
    }
    if year_from and year_to:
        qs["year"] = f"{year_from}-{year_to}"
    elif year_from:
        qs["year"] = f"{year_from}-"
    elif year_to:
        qs["year"] = f"-{year_to}"
    elif year:
        qs["year"] = year

    headers = {"User-Agent": "ai4educ/1.0"}
    if SS_API_KEY:
        headers["x-api-key"] = SS_API_KEY

    url = f"{base_url}?{urllib.parse.urlencode(qs)}"
    data = http_get_json(url, headers, label="SemanticScholar")

    results = []
    for hit in data.get("data", []):
        if oa_only and not hit.get("isOpenAccess"):
            continue
        if venue:
            hit_venue = hit.get("venue") or ""
            if not isinstance(hit_venue, str):
                hit_venue = ""
            hit_venue = hit_venue or (hit.get("publicationVenue") or {}).get("name", "")
            if venue.lower() not in hit_venue.lower():
                continue
        if fields_of_study:
            fos_list = hit.get("fieldsOfStudy") or []
            if fields_of_study.lower() not in [f.lower() for f in fos_list]:
                continue

        oa_pdf = hit.get("openAccessPdf") or {}
        ext = hit.get("externalIds") or {}
        venue_info = hit.get("journal") or hit.get("publicationVenue") or {}

        pub_types = hit.get("publicationTypes") or []
        pub_type = pub_types[0] if pub_types else ""

        results.append({
            "engine": "semanticscholar",
            "query": query,
            "title": fallback(hit.get("title"), ""),
            "authors": parse_authors_ss(hit.get("authors")),
            "type": pub_type,
            "year": str(hit.get("year") or ""),
            "doi": doi_url(ext.get("DOI")),
            "journal": fallback(venue_info.get("name"), ""),
            "oa_status": "open" if hit.get("isOpenAccess") else "closed",
            "oa_pdf_url": fallback(oa_pdf.get("url"), ""),
            "citation_count": str(hit.get("citationCount") or ""),
            "relevance_score": "",
            "abstract": fallback(hit.get("abstract"), ""),
            "keywords": "; ".join(hit.get("fieldsOfStudy") or []),
            "publisher": fallback(venue_info.get("publisher"), venue_info.get("publishersName"), ""),
        })

    return results[:max_results]


# ---------------------------------------------------------------------------
# Crossref
# ---------------------------------------------------------------------------

def query_crossref(row):
    query = row["query"]
    max_results = int(row.get("max_results") or 10)
    oa_only = (row.get("oa_only") or "true").strip().lower() != "false"
    year_from = row.get("year_from") or ""
    year_to = row.get("year_to") or ""
    params = json.loads(row.get("params") or "{}")

    crossref_type = params.get("type", "")
    has_license = params.get("has_license", False)
    has_full_text = params.get("has_full_text", False)
    publisher_filter = params.get("publisher", "")
    sort = params.get("sort", "relevance")

    filters = []
    if year_from:
        filters.append(f"from-pub-date:{year_from}")
    if year_to:
        filters.append(f"until-pub-date:{year_to}")
    if crossref_type:
        filters.append(f"type:{crossref_type}")
    if has_license:
        filters.append("has-license:true")
    if has_full_text:
        filters.append("has-full-text:true")

    # Detect if query is a DOI
    is_doi = bool(re.match(r"^10\.\d{4,}/", query.strip()))
    if is_doi:
        url = f"https://api.crossref.org/works/{urllib.parse.quote(query.strip(), safe='')}"
        data = http_get_json(url, {"User-Agent": CROSSREF_UA}, label="Crossref")
        items = [data.get("message", {})]
    else:
        qs = {
            "query": query,
            "rows": min(max_results, 100),
            "sort": sort,
            "mailto": CROSSREF_UA.split("mailto:")[-1].rstrip(") ") if "mailto:" in CROSSREF_UA else "",
        }
        if filters:
            qs["filter"] = ",".join(filters)

        url = f"https://api.crossref.org/works?{urllib.parse.urlencode(qs)}"
        data = http_get_json(url, {"User-Agent": CROSSREF_UA}, label="Crossref")
        items = [i for i in data.get("message", {}).get("items", [])]

    results = []
    for hit in items:
        doi = hit.get("DOI", "")
        issued = hit.get("issued", {})
        date_parts = issued.get("date-parts", [[None]])[0] if issued else [None]
        year_val = str(date_parts[0]) if date_parts and date_parts[0] else ""

        container = hit.get("container-title", [])
        journal = container[0] if container else ""

        license_info = hit.get("license", [])
        lic_url = license_info[0].get("URL", "") if license_info else ""

        pdf_url = ""
        for link in hit.get("link", []):
            if "pdf" in link.get("content-type", ""):
                pdf_url = link.get("URL", "")
                break
            elif link.get("intended-application") in ("text-mining", "unspecified"):
                pdf_url = link.get("URL", "") if not pdf_url else pdf_url

        if oa_only and not pdf_url and not lic_url:
            continue
        if publisher_filter and publisher_filter.lower() not in (hit.get("publisher") or "").lower():
            continue

        subjects = hit.get("subject", [])
        resource = hit.get("resource", {})
        primary = resource.get("primary", {})
        landing = primary.get("URL", f"https://doi.org/{doi}" if doi else "")

        results.append({
            "engine": "crossref",
            "query": query,
            "title": " ".join(hit.get("title", [])),
            "authors": parse_authors_crossref(hit.get("author")),
            "type": fallback(hit.get("type"), ""),
            "year": year_val,
            "doi": doi_url(doi) or landing,
            "journal": journal,
            "oa_status": "open" if (pdf_url or lic_url) else "closed",
            "oa_pdf_url": pdf_url,
            "citation_count": str(hit.get("is-referenced-by-count") or ""),
            "relevance_score": str(hit.get("score") or ""),
            "abstract": clean_xml_abstract(hit.get("abstract") or ""),
            "keywords": "; ".join(subjects),
            "publisher": fallback(hit.get("publisher"),
                                   hit.get("member") or ""),
        })

    return results[:max_results]


# ---------------------------------------------------------------------------
# ERIC (Education Resources Information Center) — API ufficiale, no key
# https://api.ies.ed.gov/eric/
# ---------------------------------------------------------------------------

def query_eric(row):
    query = row["query"]
    max_results = int(row.get("max_results") or 10)
    oa_only = (row.get("oa_only") or "true").strip().lower() != "false"
    year_from = row.get("year_from") or ""
    year_to = row.get("year_to") or ""
    params = json.loads(row.get("params") or "{}")

    pub_type = params.get("publicationtype", "")
    peer_only = params.get("peer_reviewed", False)

    # ERIC usa sintassi Solr: i filtri si accodano alla search con AND
    terms = [query]
    if year_from and year_to:
        terms.append(f"publicationdateyear:[{int(year_from)} TO {int(year_to)}]")
    elif year_from:
        terms.append(f"publicationdateyear:[{int(year_from)} TO 3000]")
    elif year_to:
        terms.append(f"publicationdateyear:[0 TO {int(year_to)}]")
    if pub_type:
        terms.append(f'publicationtype:"{pub_type}"')
    if peer_only:
        terms.append("peerreviewed:T")
    search = " AND ".join(terms)

    fields = ("id,title,author,source,publicationdateyear,description,"
              "subject,url,publicationtype,peerreviewed,issn")
    qs = {
        "search": search,
        "format": "json",
        "rows": min(max_results, 200),
        "fields": fields,
    }
    url = f"https://api.ies.ed.gov/eric/?{urllib.parse.urlencode(qs)}"
    data = http_get_json(url, {"User-Agent": "ai4educ/1.0"}, label="ERIC")

    results = []
    for hit in data.get("response", {}).get("docs", []):
        # ERIC restituisce liste anche per campi singoli
        def one(v):
            return v[0] if isinstance(v, list) and v else (v if not isinstance(v, list) else "")

        eric_id = one(hit.get("id"))
        pdf_url = ""
        landing = hit.get("url") or ""
        if isinstance(landing, list):
            landing = landing[0] if landing else ""
        # I documenti ED hanno un full-text scaricabile su ERIC
        if eric_id.startswith("ED"):
            pdf_url = f"https://files.eric.ed.gov/fulltext/{eric_id}.pdf"

        if oa_only and not pdf_url:
            continue

        authors = hit.get("author") or []
        if isinstance(authors, str):
            authors = [authors]

        subjects = hit.get("subject") or []
        if isinstance(subjects, str):
            subjects = [subjects]

        pub_types = hit.get("publicationtype") or []
        pub_type_val = pub_types[0] if isinstance(pub_types, list) and pub_types else (pub_types or "")

        results.append({
            "engine": "eric",
            "query": query,
            "title": one(hit.get("title")),
            "authors": "; ".join(authors),
            "type": pub_type_val,
            "year": str(one(hit.get("publicationdateyear")) or ""),
            "doi": landing or (f"https://eric.ed.gov/?id={eric_id}" if eric_id else ""),
            "journal": one(hit.get("source")),
            "oa_status": "open" if pdf_url else "closed",
            "oa_pdf_url": pdf_url,
            "citation_count": "",
            "relevance_score": "",
            "abstract": one(hit.get("description")),
            "keywords": "; ".join(subjects),
            "publisher": "",
        })

    return results[:max_results]


# ---------------------------------------------------------------------------
# OPAC SBN — catalogo nazionale italiano via SRU (MARCXML)
# Cattura libri e capitoli, dove pubblica molta ricerca italiana sull'orientamento.
# Record da catalogo: niente abstract, DOI o citazioni.
# ---------------------------------------------------------------------------

SBN_SRU_URL = "https://opac.sbn.it/c/sru"
MARC_NS = "{http://www.loc.gov/MARC21/slim}"


def _marc_subfield(record, tag, code):
    for field in record.findall(f"{MARC_NS}datafield[@tag='{tag}']"):
        for sub in field.findall(f"{MARC_NS}subfield[@code='{code}']"):
            if sub.text:
                return sub.text.strip()
    return ""


def _marc_all_subfields(record, tag, code):
    out = []
    for field in record.findall(f"{MARC_NS}datafield[@tag='{tag}']"):
        for sub in field.findall(f"{MARC_NS}subfield[@code='{code}']"):
            if sub.text:
                out.append(sub.text.strip())
    return out


def clean_isbn(val):
    if not val:
        return ""
    match = re.search(r'\b(?:97[89][- ]?)?(?:\d[- ]?){9}[\dX]\b', val, re.IGNORECASE)
    if match:
        raw = match.group(0).upper()
        digits = re.sub(r'[^0-9X]', '', raw)
        if len(digits) == 13:
            return f"{digits[:3]}-{digits[3:5]}-{digits[5:9]}-{digits[9:12]}-{digits[12]}"
        elif len(digits) == 10:
            return f"{digits[:1]}-{digits[1:4]}-{digits[4:9]}-{digits[9]}"
        return digits
    return re.sub(r'[^0-9X]', '', val.upper())


def query_sbn(row):
    import xml.etree.ElementTree as ET

    query = row["query"]
    max_results = int(row.get("max_results") or 10)

    qs = {
        "version": "1.1",
        "operation": "searchRetrieve",
        "query": f'cql.serverChoice all "{query}"',
        "maximumRecords": min(max_results, 100),
        "recordSchema": "marcxml",
    }
    url = f"{SBN_SRU_URL}?{urllib.parse.urlencode(qs)}"
    req = urllib.request.Request(url, headers={"User-Agent": "ai4educ/1.0"})
    for attempt in range(MAX_ATTEMPTS):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read()
            break
        except urllib.error.HTTPError as e:
            if e.code not in RETRY_STATUSES or attempt == MAX_ATTEMPTS - 1:
                raise
            time.sleep(min(5 * (2 ** attempt), 60))
    else:
        return []

    try:
        root = ET.fromstring(raw)
    except ET.ParseError:
        return []
    records = root.iter(f"{MARC_NS}record")

    results = []
    for rec in records:
        title = _marc_subfield(rec, "245", "a").rstrip(" /:")
        subtitle = _marc_subfield(rec, "245", "b").rstrip(" /:")
        if subtitle:
            title = f"{title}: {subtitle}"
        authors = _marc_all_subfields(rec, "100", "a") + _marc_all_subfields(rec, "700", "a")
        year = extract_year(_marc_subfield(rec, "260", "c") or _marc_subfield(rec, "264", "c"))
        publisher = _marc_subfield(rec, "260", "b") or _marc_subfield(rec, "264", "b")
        raw_isbn = _marc_subfield(rec, "020", "a")
        isbn = clean_isbn(raw_isbn)

        if not title:
            continue

        results.append({
            "engine": "sbn",
            "query": query,
            "title": title,
            "authors": "; ".join(authors),
            "type": "book",
            "year": year,
            "doi": f"ISBN:{isbn}" if isbn else "",
            "journal": "",
            "oa_status": "",
            "oa_pdf_url": "",
            "citation_count": "",
            "relevance_score": "",
            "abstract": "",
            "keywords": "; ".join(_marc_all_subfields(rec, "650", "a")),
            "publisher": publisher.rstrip(" ,"),
        })

    if not results:
        # Fallback su OpenAlex/Crossref per cataloghi/libri se SBN non restituisce record
        try:
            return query_openalex(row)
        except Exception:
            return []

    return results[:max_results]


def query_isbn(row):
    """Ricerca articoli/libri per codice ISBN o DOI-ISBN via OpenAlex, Crossref e Open Library."""
    query = row["query"].strip()
    max_results = int(row.get("max_results") or 10)
    clean = clean_isbn(query) or query
    digits = re.sub(r"[^0-9X]", "", clean.upper())

    results = []

    # 1. Ricerca OpenAlex per DOI/ISBN esatto
    try:
        url = f"https://api.openalex.org/works?filter=doi:{urllib.parse.quote(query)}"
        data = http_get_json(url, {"User-Agent": OPENALEX_UA}, label="OpenAlex-ISBN-DOI")
        for item in data.get("results", []):
            results.append(parse_openalex_item(item, query, "isbn"))
    except Exception:
        pass

    # 2. Ricerca OpenAlex per testo/ISBN
    if not results:
        try:
            url = f"https://api.openalex.org/works?search={urllib.parse.quote(query)}"
            data = http_get_json(url, {"User-Agent": OPENALEX_UA}, label="OpenAlex-ISBN")
            for item in data.get("results", []):
                results.append(parse_openalex_item(item, query, "isbn"))
        except Exception:
            pass

    # 3. Ricerca Crossref
    if not results and digits:
        try:
            url = f"https://api.crossref.org/works?query.bibliographic={urllib.parse.quote(query)}"
            data = http_get_json(url, {"User-Agent": CROSSREF_UA}, label="Crossref-ISBN")
            items = data.get("message", {}).get("items", [])
            for item in items[:max_results]:
                title = " ".join(item.get("title", []))
                authors = [f"{a.get('family', '')}, {a.get('given', '')}".strip(", ") for a in item.get("author", [])]
                doi = item.get("DOI", "")
                year = extract_year(str(item.get("issued", {}).get("date-parts", [[""]])[0][0]))
                results.append({
                    "engine": "isbn",
                    "query": query,
                    "title": title,
                    "authors": "; ".join(authors),
                    "type": item.get("type", "book"),
                    "year": year,
                    "doi": f"https://doi.org/{doi}" if doi else f"ISBN:{clean}",
                    "journal": item.get("container-title", [""])[0] if item.get("container-title") else "",
                    "oa_status": "",
                    "oa_pdf_url": "",
                    "citation_count": str(item.get("is-referenced-by-count", "")),
                    "relevance_score": "",
                    "abstract": "",
                    "keywords": "",
                    "publisher": item.get("publisher", ""),
                })
        except Exception:
            pass

    # 4. Fallback Open Library
    if not results and digits:
        try:
            url = f"https://openlibrary.org/api/books?bibkeys=ISBN:{digits}&format=json&jscmd=data"
            req = urllib.request.Request(url, headers={"User-Agent": "ai4educ/1.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                ol_data = json.loads(resp.read())
            key = f"ISBN:{digits}"
            if key in ol_data:
                b = ol_data[key]
                authors = [a.get("name", "") for a in b.get("authors", [])]
                publishers = [p.get("name", "") for p in b.get("publishers", [])]
                year = extract_year(b.get("publish_date", ""))
                results.append({
                    "engine": "isbn",
                    "query": query,
                    "title": b.get("title", ""),
                    "authors": "; ".join(authors),
                    "type": "book",
                    "year": year,
                    "doi": f"ISBN:{clean}",
                    "journal": "",
                    "oa_status": "",
                    "oa_pdf_url": "",
                    "citation_count": "",
                    "relevance_score": "",
                    "abstract": "",
                    "keywords": "; ".join([s.get("name", "") for s in b.get("subjects", [])]),
                    "publisher": "; ".join(publishers),
                })
        except Exception:
            pass

    return results[:max_results]


def query_unpaywall(row):
    """Interroga Unpaywall API via DOI per ottenere metadati e link PDF Open Access."""
    query = row["query"].strip()
    doi = query.replace("https://doi.org/", "").replace("http://doi.org/", "").strip()
    email = os.environ.get("UNPAYWALL_EMAIL", "daniele.dragoni@uniroma3.it")
    
    url = f"https://api.unpaywall.org/v2/{urllib.parse.quote(doi)}?email={urllib.parse.quote(email)}"
    try:
        data = http_get_json(url, {"User-Agent": "ai4educ/1.0"}, label="Unpaywall")
        best = data.get("best_oa_location") or {}
        pdf_url = best.get("url_for_pdf") or best.get("url") or ""
        raw_authors = data.get("z_authors") or data.get("authors") or []
        authors = []
        for a in raw_authors:
            if isinstance(a, dict):
                authors.append(f"{a.get('family', '')}, {a.get('given', '')}".strip(", "))
        
        return [{
            "engine": "unpaywall",
            "query": query,
            "title": data.get("title", ""),
            "authors": "; ".join(authors),
            "type": data.get("genre", "article"),
            "year": str(data.get("year", "")),
            "doi": f"https://doi.org/{doi}",
            "journal": data.get("journal_name", ""),
            "oa_status": data.get("oa_status", "closed"),
            "oa_pdf_url": pdf_url,
            "citation_count": "",
            "relevance_score": "",
            "abstract": "",
            "keywords": "",
            "publisher": data.get("publisher", ""),
        }]
    except Exception:
        return []


def print_report(results, output_path, do_download, t_start, errors):
    n = len(results)
    if n == 0:
        print("\nNessun risultato.")
        return

    engines = {}
    queries = {}
    types = {}
    oa_statuses = {}
    years = {}
    has_pdf = 0
    has_doi = 0
    has_abstract = 0
    total_citations = 0
    citations_count = 0

    for r in results:
        eng = r.get("engine", "?")
        engines[eng] = engines.get(eng, 0) + 1

        q = r.get("query", "?")
        queries[q] = queries.get(q, 0) + 1

        t = r.get("type", "") or "unknown"
        types[t] = types.get(t, 0) + 1

        oa = r.get("oa_status", "") or "unknown"
        oa_statuses[oa] = oa_statuses.get(oa, 0) + 1

        y = r.get("year", "")
        if y:
            years[y] = years.get(y, 0) + 1

        if r.get("oa_pdf_url"):
            has_pdf += 1
        if r.get("doi"):
            has_doi += 1
        if r.get("abstract"):
            has_abstract += 1
        if str(r.get("citation_count") or "").strip().isdigit():
            total_citations += int(r["citation_count"])
            citations_count += 1

    avg_citations = total_citations / citations_count if citations_count else 0
    elapsed_total = time.time() - t_start

    lines = []
    lines.append("")
    lines.append("=" * 60)
    lines.append("REPORT DOWNLOAD ARTICOLI")
    lines.append("=" * 60)
    lines.append(f"Output CSV : {output_path}")
    lines.append(f"Download   : {'sì' if do_download else 'no'}")
    lines.append(f"Tempo tot. : {elapsed_total:.0f}s")
    lines.append(f"Errori     : {errors}")
    lines.append(f"")

    lines.append(f"Totale risultati       : {n}")
    lines.append(f"Con DOI                : {has_doi} ({has_doi * 100 // n}%)")
    lines.append(f"Con PDF disponibile    : {has_pdf} ({has_pdf * 100 // n}%)")
    lines.append(f"Con abstract           : {has_abstract} ({has_abstract * 100 // n}%)")
    lines.append(f"Media citazioni        : {avg_citations:.1f}")
    lines.append(f"")

    lines.append("--- Per motore ---")
    for eng in sorted(engines, key=lambda e: -engines[e]):
        lines.append(f"  {eng:20s} : {engines[eng]:4d}")

    lines.append("")
    lines.append("--- Per query ---")
    for q in sorted(queries, key=lambda q: -queries[q]):
        label = q[:55] + "..." if len(q) > 55 else q
        lines.append(f"  {label:55s} : {queries[q]:3d}")

    lines.append("")
    lines.append("--- Per tipo ---")
    for t in sorted(types, key=lambda t: -types[t]):
        lines.append(f"  {t:20s} : {types[t]:4d}")

    lines.append("")
    lines.append("--- Per OA status ---")
    for oa in sorted(oa_statuses, key=lambda o: -oa_statuses[o]):
        lines.append(f"  {oa:20s} : {oa_statuses[oa]:4d}")

    lines.append("")
    lines.append("--- Per anno ---")
    for y in sorted(years):
        lines.append(f"  {y:6s} : {years[y]:4d}")

    lines.append("")
    lines.append("=" * 60)

    report = "\n".join(lines)
    print(report)


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

ENGINES = {
    "openalex": query_openalex,
    "semanticscholar": query_semanticscholar,
    "crossref": query_crossref,
    "eric": query_eric,
    "sbn": query_sbn,
    "opac": query_sbn,
    "isbn": query_isbn,
    "unpaywall": query_unpaywall,
}


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <input.csv> [--output results.csv] [--no-download] [--resume]")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_path = Path("results.csv")
    do_download = True
    resume = "--resume" in sys.argv

    for arg in sys.argv[2:]:
        if arg == "--no-download":
            do_download = False
        elif arg == "--output":
            pass
        elif not arg.startswith("--"):
            output_path = Path(arg)

    # Parse input CSV
    with open(input_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    if not rows:
        print("CSV vuoto.")
        return

    all_results = []
    total_rows = len(rows)
    errors = 0
    t_start = time.time()

    # Resume: non rifare le query già presenti nell'output (utile con le quote
    # giornaliere di OpenAlex, che possono interrompere un run a metà)
    done_queries = set()
    if resume and output_path.exists():
        with open(output_path, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                done_queries.add((r.get("engine", ""), r.get("query", "")))
                all_results.append(r)
        print(f"Ripresa: {len(done_queries)} query già scaricate ({len(all_results)} risultati)")
    else:
        # Write CSV header immediately
        with open(output_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=OUTPUT_HEADER)
            writer.writeheader()

    for idx, row in enumerate(rows, 1):
        engine = row.get("engine", "").strip().lower()
        if engine not in ENGINES:
            msg = f"[{idx}/{total_rows}] {engine} non supportato, salto"
            print(msg)
            sys.stdout.flush()
            continue

        if (engine, row.get("query", "")) in done_queries:
            continue

        elapsed = time.time() - t_start
        eta = (elapsed / idx) * (total_rows - idx) if idx > 0 else 0

        msg = f"[{idx:3d}/{total_rows}] {engine:20s} | {row['query'][:60]}"
        print(msg)
        sys.stdout.flush()

        try:
            t_api = time.time()
            results = ENGINES[engine](row)
            api_time = time.time() - t_api
            msg = f"         → {len(results):3d} risultati in {api_time:.1f}s  (tempo trascorso: {elapsed:.0f}s, ETA: {eta:.0f}s)"
            print(msg)
            sys.stdout.flush()
        except QuotaExceeded as e:
            print(f"\nSTOP: {e}")
            print(f"I risultati già ottenuti sono in {output_path}.")
            print(f"Riprendi con: --output {output_path} --resume")
            sys.stdout.flush()
            break
        except Exception as e:
            errors += 1
            msg = f"         ERRORE: {e!r}"
            print(msg)
            sys.stdout.flush()
            continue

        if do_download:
            downloaded = 0
            for r in results:
                pdf_url = r.get("oa_pdf_url")
                if not pdf_url:
                    continue
                slug = slugify(r["title"]) or slugify(r["doi"]) or "unknown"
                short_slug = slug[:60]
                dest_dir = DOWNLOAD_DIR / engine / slugify(r["query"], 40)
                uid = hashlib.sha1((r.get("doi") or pdf_url).encode()).hexdigest()[:8]
                filename = f"{short_slug}-{uid}.pdf"
                saved = download_pdf(pdf_url, dest_dir, filename)
                if saved:
                    downloaded += 1
            if downloaded:
                msg = f"         PDF scaricati: {downloaded}"
                print(msg)
                sys.stdout.flush()

        all_results.extend(results)

        # Append to CSV incrementally
        with open(output_path, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=OUTPUT_HEADER)
            for r in results:
                writer.writerow({k: r.get(k, "") for k in OUTPUT_HEADER})

        time.sleep(SLEEP_BETWEEN_ROWS)

    print_report(all_results, output_path, do_download, t_start, errors)


if __name__ == "__main__":
    main()
