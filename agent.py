"""A bounded personal holiday planner. No external writes."""
import copy,re
from chaos import schedule
def answer(data,command):
 if not isinstance(command,str) or len(command)>120:raise ValueError("Use a short planning command")
 text=command.strip().casefold()
 baseline=schedule(data)
 plan=copy.deepcopy(data)
 budget=re.fullmatch(r"(?:budget|spend|what if budget)\s*\$?([0-9]{1,3})",text)
 stock=re.fullmatch(r"(?:shortage|remove) (craft|book|puzzle)",text)
 if budget:
  plan["budget"]=int(budget[1])
 elif stock:
  plan["inventory"][stock[1]]["quantity"]=0
 elif text not in ("plan","compare","explain","help"):
  raise ValueError("Try plan, budget 40, shortage craft, or explain")
 result=schedule(plan)
 result["baseline_covered"]=baseline["covered"]
 result["baseline_spent"]=baseline["spent"]
 result["source_digest"]=baseline["source_digest"]
 result["scenario_digest"]=schedule(plan)["source_digest"]
 result["message"]=f'{result["covered"]} of {result["households"]} households receive something; {result["spent"]} of {result["budget"]} fictional dollars used. The planner maximizes coverage first, then priority, then minimizes cost.'
 return result
