import os,json,requests
T=os.environ['T'];P=os.environ['P'];G="https://graph.facebook.com/v21.0"
out={}
r=requests.get(f"{G}/{P}",params={"fields":"access_token,name","access_token":T},timeout=60);j=r.json()
out["page_lookup"]={"status":r.status_code,"has_page_token":"access_token" in j,"error":j.get("error",{}).get("message","")[:200]}
pt=j.get("access_token")
if pt:
    cap=open("diag/trial_caption.txt",encoding="utf-8").read()
    r=requests.post(f"{G}/{P}/feed",data={"message":cap,"link":"https://fastfixlocksmith.com.au/service-areas/milton/","access_token":pt},timeout=60);j=r.json()
    out["trial"]={"status":r.status_code,"id":j.get("id"),"error":j.get("error",{}).get("message","")[:200]}
    if j.get("id"):
        g=requests.get(f"{G}/{j['id']}",params={"fields":"status_type,permalink_url","access_token":pt},timeout=60).json()
        out["trial"].update({k:g.get(k) for k in("status_type","permalink_url")})
json.dump(out,open("diag/result.json","w"),indent=1)
