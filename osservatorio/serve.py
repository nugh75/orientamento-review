#!/usr/bin/env python3
import http.server, socketserver, sys
port=int(sys.argv[1]) if len(sys.argv)>1 else 8080
class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,'.webmanifest':'application/manifest+json'}
with socketserver.TCPServer(("",port),Handler) as httpd:
    print(f"Sito disponibile su http://localhost:{port}")
    httpd.serve_forever()
