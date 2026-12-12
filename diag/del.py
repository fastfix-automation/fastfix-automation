import os,sys,json,requests
sys.path.insert(0,"scripts")
import publish as p
pid="1399439873246044_122128044759489298"
r=requests.delete(f"{p.GRAPH_API}/{pid}",params={"access_token":p.PAGE_TOKEN},timeout=60)
j=r.json()
json.dump({"status":r.status_code,"success":j.get("success"),"error":j.get("error",{}).get("message","")[:200]},open("diag/del_result.json","w"))
