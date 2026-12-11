import os
from pathlib import Path
from http.server import HTTPServer
from api.agent import handler
ROOT=Path(__file__).resolve().parent
class LocalHandler(handler):
    def do_GET(self):
        if self.path=="/api/agent": return super().do_GET()
        name={"/":"index.html","/index.html":"index.html","/app.js":"app.js","/style.css":"style.css"}.get(self.path)
        if not name: return self.reply(404,{"error":"Not found"})
        raw=(ROOT/"public"/name).read_bytes()
        mime={"html":"text/html","js":"text/javascript","css":"text/css"}[name.split(".")[-1]]
        self.send_response(200)
        self.send_header("Content-Type",mime+"; charset=utf-8")
        self.send_header("Content-Security-Policy","default-src 'self'; object-src 'none'; base-uri 'none'")
        self.send_header("Content-Length",str(len(raw)));self.end_headers();self.wfile.write(raw)
    def do_POST(self):
        if self.path!="/api/agent": return self.reply(404,{"error":"Not found"})
        return super().do_POST()
if __name__=="__main__":
    host=os.environ.get("AGENTGENESIS_BIND","127.0.0.1");port=int(os.environ.get("PORT","8000"))
    print(f"Dashboard: http://{host}:{port}",flush=True)
    HTTPServer((host,port),LocalHandler).serve_forever()
