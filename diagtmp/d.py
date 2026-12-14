import os,requests,json
G="https://graph.facebook.com/v21.0"; pid=os.environ["FB_PAGE_ID"]; ig=os.environ["IG_USER_ID"]; t=os.environ["META_PAGE_ACCESS_TOKEN"]
def j(r):
    try: return r.json()
    except Exception: return r.text[:200]
r=requests.get(f"{G}/{pid}",params={"fields":"access_token,name","access_token":t}); d=j(r); print("page lookup",r.status_code,"has_page_token","access_token" in d if isinstance(d,dict) else d, d.get("name") if isinstance(d,dict) else "")
pt=d.get("access_token",t) if isinstance(d,dict) else t
dbg=j(requests.get(f"{G}/debug_token",params={"input_token":pt,"access_token":pt})); x=dbg.get("data",{}) if isinstance(dbg,dict) else {}
print("debug",{k:x.get(k) for k in ("type","is_valid","expires_at","scopes","app_id")}, x.get("error"))
img="https://fastfix-automation.github.io/fastfix-automation/images/24_Lockout_Auchenflower.png"
h=requests.head(img,allow_redirects=True); print("img",h.status_code,h.headers.get("content-type"),h.headers.get("content-length"))
print("ig account",j(requests.get(f"{G}/{ig}",params={"fields":"username","access_token":pt})))
r=requests.post(f"{G}/{pid}/photos",data={"url":img,"published":"false","access_token":pt}); print("fb photo test",r.status_code,j(r))
r=requests.post(f"{G}/{pid}/photos",data={"url":"https://upload.wikimedia.org/wikipedia/commons/thumb/4/47/PNG_transparency_demonstration_1.png/280px-PNG_transparency_demonstration_1.png","published":"false","access_token":pt}); print("fb photo other-host test",r.status_code,j(r))
