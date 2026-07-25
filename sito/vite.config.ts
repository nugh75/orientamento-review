import { defineConfig, type Plugin } from "vite";
import react from "@vitejs/plugin-react";
import { writeFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";

const REPORT_FILE = fileURLToPath(new URL("./public/data/report.html", import.meta.url));

/** In sviluppo non c'è nginx né ai4auth: questo middleware rimpiazza il servizio
    di scrittura, così l'editor funziona anche con `npm run dev`. */
function saveReport(): Plugin {
  return {
    name: "save-report",
    apply: "serve",
    configureServer(server) {
      server.middlewares.use("/api/report", (req, res) => {
        // In locale non c'è ai4auth: l'editor è sempre abilitato.
        if (req.method === "GET" && req.url?.startsWith("/whoami")) {
          res.writeHead(200, { "Content-Type": "application/json; charset=utf-8" });
          res.end(JSON.stringify({ user: "sviluppo", groups: [], canEdit: true }));
          return;
        }
        if (req.method !== "POST") {
          res.writeHead(405).end();
          return;
        }
        let body = "";
        req.on("data", (chunk) => (body += chunk));
        req.on("end", async () => {
          try {
            await writeFile(REPORT_FILE, body, "utf8");
            res.writeHead(204).end();
          } catch (err) {
            server.config.logger.error(`save-report: ${err}`);
            res.writeHead(500).end();
          }
        });
      });
    },
  };
}

export default defineConfig({
  base: "./",
  plugins: [react(), saveReport()],
  build: {
    chunkSizeWarningLimit: 1500,
  },
});
