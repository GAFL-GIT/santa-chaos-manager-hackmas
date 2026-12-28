import json,os,pathlib
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from chaos import load,fetch_box
from agent import answer
ROOT=pathlib.Path(__file__).parent
def make_handler(data,mode):
 class Handler(BaseHTTPRequestHandler):
  def reply(self,status,body,typ="application/json"):
   payload=body if isinstance(body,bytes) else json.dumps(body).encode()
   self.send_response(status);self.send_header("Content-Type",typ);self.send_header("Content-Length",str(len(payload)));self.send_header("Cache-Control","no-store");self.send_header("X-Content-Type-Options","nosniff");self.send_header("Content-Security-Policy","default-src 'self'; script-src 'self'; style-src 'self'; frame-ancestors 'none'");self.end_headers();self.wfile.write(payload)
  def do_GET(self):
   files={"/":("index.html","text/html; charset=utf-8"),"/ui.js":("ui.js","text/javascript"),"/style.css":("style.css","text/css"),"/hero.webp":("hero.webp","image/webp")}
   if self.path in files:
    f,t=files[self.path];return self.reply(200,(ROOT/f).read_bytes(),t)
   if self.path=="/health":return self.reply(200,{"mode":mode,"connector_verified":mode=="live-box","writes":0})
   return self.reply(404,{"error":"Unknown path"})
  def do_POST(self):
   if self.path!="/plan":return self.reply(404,{"error":"Unknown path"})
   try:
    n=int(self.headers.get("Content-Length","0"))
    if not 0<n<=1024:raise ValueError("Invalid request size")
    b=json.loads(self.rfile.read(n));r=answer(data,b["command"]);r["mode"]=mode
    return self.reply(200,r)
   except (ValueError,KeyError,TypeError,AttributeError):return self.reply(400,{"error":"Use plan, budget 40, shortage craft or explain"})
  def log_message(self,*args):pass
 return Handler
if __name__=="__main__":
 folder=os.getenv("SANTA_BOX_FOLDER")
 data=fetch_box(folder) if folder else load()
 ThreadingHTTPServer(("0.0.0.0",int(os.getenv("PORT","8080"))),make_handler(data,"live-box" if folder else "local-fixture")).serve_forever()
