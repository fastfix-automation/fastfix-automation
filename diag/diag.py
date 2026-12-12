import os,json,requests
T=os.environ['T'];P=os.environ['P'];I=os.environ['I'];G="https://graph.facebook.com/v21.0"
def g(path,**p):
    r=requests.get(f"{G}/{path}",params={**p,"access_token":T},timeout=60);j=r.json()
    return {"status":r.status_code,"error":(j.get("error",{}).get("message","")[:200] if isinstance(j,dict) else ""),"ok":"error" not in j}
out={"page":g(P,fields="id,name"),"ig":g(I,fields="id,username"),"debug":g("debug_token",input_token=T)}
json.dump(out,open("diag/result.json","w"),indent=1)
