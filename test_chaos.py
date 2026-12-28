import unittest
from chaos import load,schedule
class Test(unittest.TestCase):
 def test_fairness(self):
  r=schedule(load());self.assertEqual(r["covered"],3);self.assertEqual(r["priority_points"],8);self.assertEqual(r["spent"],55)
 def test_stock(self):
  d=load();r=schedule(d)
  for item,v in d["inventory"].items():self.assertLessEqual(sum(x["item"]==item for x in r["allocation"]),v["quantity"])
 def test_zero(self):
  d=load();d["budget"]=0;self.assertEqual(schedule(d)["covered"],0)
 def test_impermissible(self):
  d=load();d["synthetic"]=False
  with self.assertRaises(ValueError):schedule(d)
 def test_duplicates(self):
  d=load();d["households"].append(d["households"][0])
  with self.assertRaises(ValueError):schedule(d)
if __name__=="__main__":unittest.main()

class ConnectorContract(unittest.TestCase):
 def test_http_read_only_and_tamper(self):
  import json,threading
  from http.server import BaseHTTPRequestHandler,HTTPServer
  from unittest.mock import patch
  from chaos import fetch_box,FIXTURE
  paths=[]
  class Handler(BaseHTTPRequestHandler):
   def do_GET(self):
    paths.append(self.path)
    self.send_response(200);self.end_headers()
    if self.path.startswith("/2.0/folders/"):
     self.wfile.write(json.dumps({"total_count":1,"entries":[{"name":"manifest.json","type":"file","id":"123"}]}).encode())
    else:self.wfile.write(FIXTURE.read_bytes() if not self.server.tamper else b'{}')
   def log_message(self,*args):pass
  server=HTTPServer(("127.0.0.1",0),Handler);server.tamper=False
  t=threading.Thread(target=server.serve_forever,daemon=True);t.start()
  try:
   response=json.dumps({"match":"connected","connector":{"gateway_base_url":f"http://127.0.0.1:{server.server_port}"}})
   with patch("chaos.subprocess.check_output",return_value=response):
    self.assertEqual(fetch_box("123"),load())
    server.tamper=True
    with self.assertRaises(ValueError):fetch_box("123")
   self.assertEqual(len(paths),4)
  finally:server.shutdown();server.server_close();t.join()
