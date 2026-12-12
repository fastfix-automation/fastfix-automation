import os,json,requests
T=os.environ['T'];P=os.environ['P'];G="https://graph.facebook.com/v21.0"
out={}
r=requests.get(f"{G}/debug_token",params={"input_token":T,"access_token":T},timeout=60).json().get("data",{})
out["type"]=r.get("type");out["scopes"]=r.get("scopes");out["expires_at"]=r.get("expires_at");out["is_valid"]=r.get("is_valid")
out["granular"]=[{"scope":x.get("scope"),"targets":len(x.get("target_ids",[]) or [])} for x in r.get("granular_scopes",[])]
out["page_in_targets"]=any(P in (x.get("target_ids") or []) for x in r.get("granular_scopes",[]))
json.dump(out,open("diag/result.json","w"),indent=1)
