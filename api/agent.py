import hmac,json,os
from http.server import BaseHTTPRequestHandler
from factory import Model,build,run,optimize,catalog,validate,evaluate
def dispatch(body,token=""):
    if not isinstance(body,dict): raise ValueError("JSON object required")
    live,network=body.get("live",False),body.get("network",False)
    if type(live) is not bool or type(network) is not bool: raise ValueError("Invalid mode")
    if live or network:
        secret=os.environ.get("AGENTGENESIS_ACCESS_TOKEN","")
        if not secret or not hmac.compare_digest(token.encode(),secret.encode()): raise PermissionError("Authorization required")
    model=Model() if live else None
    action=body.get("action")
    if action=="build": return {"spec":build(body.get("prompt"),model,network),"tools":catalog(network)}
    if action=="validate": return {"spec":validate(body.get("spec"),network,live)}
    if action=="evaluate": return evaluate(body.get("spec"),body.get("cases"),model,network)
    if action=="run": return run(body.get("spec"),body.get("input"),model,network)
    if action=="optimize": return optimize(body.get("prompt"),body.get("cases"),model,network,body.get("attempts",2))
    raise ValueError("Unknown action")
class handler(BaseHTTPRequestHandler):
    def reply(self,code,data):
        raw=json.dumps(data,ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type","application/json; charset=utf-8")
        self.send_header("Cache-Control","no-store")
        self.send_header("X-Content-Type-Options","nosniff")
        self.send_header("Content-Length",str(len(raw)))
        self.end_headers();self.wfile.write(raw)
    def do_GET(self):
        self.reply(200,{"status":"ok","version":"0.3","tools":catalog()})
    def do_POST(self):
        try:
            if self.headers.get("Content-Type","").split(";")[0]!="application/json": raise ValueError("JSON required")
            size=int(self.headers.get("Content-Length","0"))
            if not 1<=size<=65536: raise ValueError("Request size")
            self.reply(200,dispatch(json.loads(self.rfile.read(size)),self.headers.get("X-Agent-Token","")))
        except PermissionError: self.reply(403,{"error":"Live/network mode requires server authorization"})
        except (ValueError,TypeError,KeyError): self.reply(400,{"error":"Invalid request, unsupported workflow or exhausted budget"})
        except Exception: self.reply(502,{"error":"Execution or provider failure"})
