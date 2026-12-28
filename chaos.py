"""Original local planner for fictional holiday supplies; Box connector read-only adapter."""
import itertools,json,pathlib,re,subprocess,urllib.request,hashlib
FIXTURE=pathlib.Path(__file__).with_name("manifest.json")
def load():
 return json.loads(FIXTURE.read_text())
def fetch_box(folder):
 if not re.fullmatch(r"[0-9]+",folder):raise ValueError("Numeric authorized synthetic folder needed")
 data=json.loads(subprocess.check_output(["sprite-env","connectors","find","box"],text=True,timeout=15))
 if data.get("match")!="connected":raise RuntimeError("Box connector not connected")
 base=data["connector"]["gateway_base_url"].rstrip("/")
 if not base.endswith("/2.0"):base+="/2.0"
 def get(path):
  with urllib.request.urlopen(base+path,timeout=15) as r:
   body=r.read(32769)
   if len(body)>32768:raise ValueError("Response limit exceeded")
   return body
 items=json.loads(get(f"/folders/{folder}/items?limit=2&fields=id,type,name,size"))
 entries=items.get("entries",[])
 if items.get("total_count")!=1 or len(entries)!=1:raise ValueError("Dedicated one-file synthetic folder required")
 row=entries[0]
 if row.get("name")!="manifest.json" or row.get("type")!="file" or not re.fullmatch(r"[0-9]+",str(row.get("id"))):raise ValueError("Unexpected document")
 content=get(f"/files/{row['id']}/content")
 if content!=FIXTURE.read_bytes():raise ValueError("Public demo accepts exact synthetic fixture only")
 return json.loads(content)
def schedule(data):
 if data.get("synthetic") is not True:raise ValueError("Synthetic data required")
 hs=data["households"];inv=data["inventory"];budget=data["budget"]
 if len(hs)>8 or sum(len(h["requests"]) for h in hs)>18 or type(budget) is not int or budget<0:raise ValueError("Bounded demo")
 ids=[h["id"] for h in hs]
 if len(set(ids))!=len(ids):raise ValueError("Duplicate household")
 requests=[]
 for h in hs:
  seen=set()
  for r in h["requests"]:
   item=r["item"];p=r["priority"]
   if item in seen or item not in inv or type(p) is not int or not 1<=p<=3:raise ValueError("Invalid request")
   seen.add(item);requests.append((h["id"],item,p))
 for val in inv.values():
  if any(type(val[x]) is not int or val[x]<0 for x in ("quantity","cost")):raise ValueError("Invalid inventory")
 best=None;chosen=[]
 for bits in itertools.product((0,1),repeat=len(requests)):
  allocation=[r for r,b in zip(requests,bits) if b]
  cost=sum(inv[r[1]]["cost"] for r in allocation)
  if cost>budget or any(sum(r[1]==i for r in allocation)>v["quantity"] for i,v in inv.items()):continue
  covered={r[0] for r in allocation}
  key=(len(covered),sum(r[2] for r in allocation),-cost)
  if best is None or key>best:best=key;chosen=allocation
 selected={(r[0],r[1]) for r in chosen}
 return {"covered":best[0],"households":len(hs),"priority_points":best[1],"spent":-best[2],"budget":budget,"allocation":[{"household":h,"item":i,"priority":p} for h,i,p in chosen],"unfulfilled":[{"household":h,"item":i,"priority":p} for h,i,p in requests if (h,i) not in selected],"objective":"maximize households served, then priority, then minimize cost","source_digest":hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest(),"write_actions":0}
if __name__=="__main__":
 import argparse
 parser=argparse.ArgumentParser();parser.add_argument("--box-folder");args=parser.parse_args()
 print(json.dumps(schedule(fetch_box(args.box_folder) if args.box_folder else load()),indent=2))
