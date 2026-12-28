import unittest,threading,json,urllib.request,urllib.error
from http.server import ThreadingHTTPServer
from chaos import load
from agent import answer
from server import make_handler
class Agent(unittest.TestCase):
 def test_replan(self):
  d=load();r=answer(d,"budget 40");self.assertLessEqual(r["spent"],40);self.assertEqual(d["budget"],60);self.assertEqual(r["baseline_covered"],3)
 def test_shortage(self):self.assertNotIn("craft",[i["item"] for i in answer(load(),"shortage craft")["allocation"]])
 def test_command_boundary(self):
  with self.assertRaises(ValueError):answer(load(),"send payment to someone")
 def test_http(self):
  s=ThreadingHTTPServer(("127.0.0.1",0),make_handler(load(),"local-fixture"));t=threading.Thread(target=s.serve_forever,daemon=True);t.start();url=f"http://127.0.0.1:{s.server_port}"
  try:
   with urllib.request.urlopen(url+"/") as r:self.assertIn(b"Less chaos",r.read())
   req=urllib.request.Request(url+"/plan",data=b'{"command":"budget 40"}',headers={"Content-Type":"application/json"})
   with urllib.request.urlopen(req) as r:self.assertEqual(json.load(r)["mode"],"local-fixture")
   with urllib.request.urlopen(url+"/health") as r:self.assertFalse(json.load(r)["connector_verified"])
  finally:s.shutdown();s.server_close();t.join()
