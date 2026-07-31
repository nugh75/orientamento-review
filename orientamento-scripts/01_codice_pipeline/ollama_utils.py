#!/usr/bin/env python3
"""
Helper condivisi per le chiamate a Ollama: selezione modello e generate.

I modelli proposti sono solo quelli locali sotto i 15 GB (i cloud e gli
embedding sono esclusi). Il thinking è sempre disattivato (`think: false`).
"""

import json
import os
import sys
from urllib.request import Request, urlopen

from pathlib import Path
from dotenv import load_dotenv

# Carica le variabili dal file .env principale se disponibile
for env_path in (Path(__file__).resolve().parent / ".env", Path(__file__).resolve().parents[1] / ".env"):
    if env_path.exists():
        load_dotenv(env_path)

DEEPSEEK_API_KEY = os.environ.get("API_Key_DEEPSEECK") or os.environ.get("DEEPSEEK_API_KEY")


def get_ollama_base():
    """Trova la base URL di Ollama provando l'IP richiesto (192.168.129.14) e fallback su localhost."""
    env_custom = os.environ.get("OLLAMA_BASE_URL")
    if env_custom:
        return env_custom.rstrip("/").replace("/v1", "")

    candidates = [
        "http://192.168.129.14:11434",
        "http://localhost:11434",
        "http://127.0.0.1:11434"
    ]
    for base in candidates:
        try:
            req = Request(f"{base}/api/tags")
            with urlopen(req, timeout=2) as resp:
                if resp.status == 200:
                    return base
        except Exception:
            continue
    return "http://192.168.129.14:11434"

OLLAMA_BASE = get_ollama_base()
GENERATE_URL = f"{OLLAMA_BASE}/api/generate"
TAGS_URL = f"{OLLAMA_BASE}/api/tags"

MAX_SIZE_BYTES = 15 * 1024 ** 3
MIN_SIZE_BYTES = 100 * 1024 ** 2  # sotto questa soglia sono modelli cloud, non locali
EXCLUDE_TOKENS = ("embed", "-cloud", ":cloud", "ocr")
DEFAULT_MODEL = os.environ.get("OLLAMA_MODEL", "deepseek-chat" if DEEPSEEK_API_KEY else "ornith:9b")


def list_models():
    """Modelli locali generativi sotto i 15 GB, dal più piccolo al più grande."""
    with urlopen(TAGS_URL, timeout=5) as resp:
        data = json.loads(resp.read())
    models = []
    for m in data.get("models", []):
        name = m.get("name", "")
        size = m.get("size", 0)
        if not name or any(tok in name for tok in EXCLUDE_TOKENS):
            continue
        if size < MIN_SIZE_BYTES or size > MAX_SIZE_BYTES:
            continue
        models.append((name, size))
    return sorted(models, key=lambda x: x[1])


def choose_model(preselected=None):
    """Chiede quale modello usare. Se Ollama non c'è ed è presente la chiave DeepSeek, usa DeepSeek."""
    if preselected:
        if "deepseek" in preselected.lower():
            return "deepseek-chat"

    try:
        models = list_models()
    except Exception as e:
        if DEEPSEEK_API_KEY:
            print("Ollama non disponibile. Uso DeepSeek API (deepseek-chat).", file=sys.stderr)
            return "deepseek-chat"
        print(f"ATTENZIONE: impossibile leggere i modelli da Ollama ({e!r}), uso {DEFAULT_MODEL}", file=sys.stderr)
        return preselected or DEFAULT_MODEL

    names = [n for n, _ in models]

    if preselected:
        if preselected in names:
            return preselected
        print(f"ATTENZIONE: modello '{preselected}' non disponibile sotto i 15 GB.", file=sys.stderr)

    if not models:
        if DEEPSEEK_API_KEY:
            print("Nessun modello Ollama locale. Uso DeepSeek API (deepseek-chat).", file=sys.stderr)
            return "deepseek-chat"
        print(f"ATTENZIONE: nessun modello sotto i 15 GB, uso {DEFAULT_MODEL}", file=sys.stderr)
        return DEFAULT_MODEL

    if not sys.stdin.isatty():
        fallback = DEFAULT_MODEL if DEFAULT_MODEL in names else names[-1]
        print(f"Input non interattivo, uso il modello {fallback}", file=sys.stderr)
        return fallback

    print("\nModelli disponibili:", file=sys.stderr)
    print("--------------------", file=sys.stderr)
    default_idx = names.index(DEFAULT_MODEL) + 1 if DEFAULT_MODEL in names else len(names)
    for i, (name, size) in enumerate(models, 1):
        mark = " (default)" if i == default_idx else ""
        print(f"  {i:2d}) {name:30s} {size / 1024 ** 3:6.1f} GB{mark}", file=sys.stderr)

    while True:
        print(f"\nScegli il modello (1-{len(models)}) [{default_idx}]: ", end="", file=sys.stderr)
        sys.stderr.flush()
        raw = input().strip()
        if not raw:
            return names[default_idx - 1]
        if raw.isdigit() and 1 <= int(raw) <= len(models):
            return names[int(raw) - 1]
        print("Scelta non valida.", file=sys.stderr)


def generate_deepseek(prompt, timeout=120):
    """Chiamata a DeepSeek API (deepseek-chat) con risposta JSON."""
    url = "https://api.deepseek.com/chat/completions"
    payload = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "response_format": {"type": "json_object"},
        "temperature": 0.0
    }
    req = Request(url, data=json.dumps(payload).encode("utf-8"), headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
    })
    with urlopen(req, timeout=timeout) as resp:
        body = json.loads(resp.read())
        return body["choices"][0]["message"]["content"].strip()


def generate(model, prompt, num_predict=256, json_format=True, timeout=180, num_ctx=8192):
    """Esegue l'inferenza usando DeepSeek API se richiesto/attivo, altrimenti Ollama."""
    import urllib.error
    
    if (model and "deepseek" in model.lower()) or (DEEPSEEK_API_KEY and model in ("deepseek", "deepseek-chat", "cloud")):
        return generate_deepseek(prompt, timeout=timeout)

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "think": False,
        "options": {"temperature": 0.0, "num_predict": num_predict, "num_ctx": num_ctx},
    }
    if json_format:
        payload["format"] = "json"
    
    try:
        req = Request(GENERATE_URL, data=json.dumps(payload).encode(),
                      headers={"Content-Type": "application/json"})
        with urlopen(req, timeout=timeout) as resp:
            body = json.loads(resp.read())
        return (body.get("response", "") or body.get("thinking", "") or "").strip()
    except urllib.error.HTTPError as e:
        if e.code == 404:
            if DEEPSEEK_API_KEY:
                print("Modello Ollama non trovato. Fallback automatico su DeepSeek API...", file=sys.stderr)
                return generate_deepseek(prompt, timeout=timeout)
            raise RuntimeError(
                f"Modello '{model}' non trovato su Ollama ({OLLAMA_BASE}). "
                f"Esegui 'ollama pull {model}' sul tuo PC oppure inserisci API_Key_DEEPSEECK nel file .env."
            ) from e
        raise e
    except urllib.error.URLError as e:
        if DEEPSEEK_API_KEY:
            print("Ollama non connesso. Fallback automatico su DeepSeek API...", file=sys.stderr)
            return generate_deepseek(prompt, timeout=timeout)
        raise RuntimeError(
            f"Impossibile connettersi ad Ollama su {OLLAMA_BASE} ({e.reason}). "
            "Attiva la VPN oppure usa DeepSeek API inserendo la chiave nel file .env."
        ) from e


if __name__ == "__main__":
    # Usato da run.sh: menu su stderr, modello scelto su stdout
    print(choose_model())
