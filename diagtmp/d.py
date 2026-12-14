import os,requests
G="https://graph.facebook.com/v21.0"; pid=os.environ["FB_PAGE_ID"]; t=os.environ["META_PAGE_ACCESS_TOKEN"]
pt=requests.get(f"{G}/{pid}",params={"fields":"access_token","access_token":t}).json()["access_token"]
B="https://fastfix-automation.github.io/fastfix-automation/images/"
for n in ["30_Garage_Door_Key_Preparation_Milton.png","31_Rekeying_Newstead.png","24_Lockout_Auchenflower.png"]:
    r=requests.post(f"{G}/{pid}/photos",data={"url":B+n,"published":"false","access_token":pt}); print("url",n,r.status_code,str(r.json())[:160])
b=requests.get(B+"24_Lockout_Auchenflower.png").content
r=requests.post(f"{G}/{pid}/photos",data={"published":"false","access_token":pt},files={"source":("a.png",b,"image/png")}); print("upload source",r.status_code,str(r.json())[:200])
