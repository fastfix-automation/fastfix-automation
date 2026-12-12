import os,json,requests
T=os.environ['T'];P=os.environ['P'];G="https://graph.facebook.com/v21.0"
cap=open("diag/trial_caption.txt",encoding="utf-8").read()
r=requests.post(f"{G}/{P}/feed",data={"message":cap,"link":"https://fastfixlocksmith.com.au/service-areas/milton/","access_token":T},timeout=60)
j=r.json();out={"status":r.status_code,"id":j.get("id"),"error":j.get("error",{}).get("message","")[:200]}
if j.get("id"):
    g=requests.get(f"{G}/{j['id']}",params={"fields":"status_type,permalink_url,is_published","access_token":T},timeout=60).json()
    out.update({k:g.get(k) for k in("status_type","permalink_url","is_published")})
json.dump(out,open("diag/result.json","w"),indent=1)
