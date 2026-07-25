// Servizio minimo che riscrive il rapporto. Non è raggiungibile dall'esterno:
// ascolta solo su 127.0.0.1 e il vhost nginx lo espone sotto auth_request
// (ai4auth). Le intestazioni Remote-* sono iniettate da nginx dopo la verifica.
import { writeFile } from "node:fs/promises";
import { createServer } from "node:http";

const FILE = process.env.REPORT_FILE || "/data/report.html";
const PORT = Number(process.env.PORT || 8131);
const MAX_BYTES = 8 * 1024 * 1024;
const ALLOWED_GROUPS = (process.env.EDITOR_GROUPS || "admins")
  .split(",")
  .map((g) => g.trim())
  .filter(Boolean);

function send(res, code, text) {
  res.writeHead(code, { "Content-Type": "text/plain; charset=utf-8" });
  res.end(text);
}

const identity = (req) => {
  const user = String(req.headers["remote-user"] || "").trim();
  const groups = String(req.headers["remote-groups"] || "")
    .split(",")
    .map((g) => g.trim())
    .filter(Boolean);
  return { user, groups, canEdit: groups.some((g) => ALLOWED_GROUPS.includes(g)) };
};

createServer((req, res) => {
  if (req.method === "GET" && req.url === "/healthz") return send(res, 200, "ok");

  // Dice al frontend se mostrare il pulsante di modifica. Senza sessione nginx
  // non arriva nemmeno qui: risponde 401 e il pulsante resta nascosto.
  if (req.method === "GET" && req.url === "/api/report/whoami") {
    const me = identity(req);
    if (!me.user) return send(res, 401, "non autenticato");
    res.writeHead(200, { "Content-Type": "application/json; charset=utf-8" });
    return res.end(JSON.stringify({ ...me, name: req.headers["remote-name"] || me.user }));
  }

  if (req.method !== "POST" || req.url !== "/api/report") return send(res, 404, "not found");

  // Senza Remote-User la richiesta non è passata da nginx+ai4auth: la si rifiuta.
  const { user, groups, canEdit } = identity(req);
  if (!user) return send(res, 401, "non autenticato");
  if (!canEdit) {
    console.warn(`[report] rifiutato ${user} — gruppi: ${groups.join(",") || "nessuno"}`);
    return send(res, 403, "gruppo non abilitato");
  }

  let body = "";
  let size = 0;
  let aborted = false;
  req.on("data", (chunk) => {
    size += chunk.length;
    if (size > MAX_BYTES) {
      aborted = true;
      send(res, 413, "documento troppo grande");
      req.destroy();
      return;
    }
    body += chunk;
  });
  req.on("end", async () => {
    if (aborted) return;
    if (!body.trim()) return send(res, 400, "corpo vuoto");
    try {
      await writeFile(FILE, body, "utf8");
      console.log(`[report] salvato da ${user} — ${size} byte`);
      res.writeHead(204).end();
    } catch (err) {
      console.error(`[report] scrittura fallita: ${err}`);
      send(res, 500, "scrittura fallita");
    }
  });
}).listen(PORT, "0.0.0.0", () => {
  console.log(`report-writer su :${PORT} → ${FILE} — gruppi: ${ALLOWED_GROUPS.join(",")}`);
});
