import os,json,requests
T=os.environ['T'];P=os.environ['P'];G="https://graph.facebook.com/v21.0"
def g(path,**p):
    r=requests.get(f"{G}/{path}",params={**p,"access_token":T},timeout=60);return r.status_code,r.json()
out={}
ids=["1399439873246044_122127424053489298","1399439873246044_122126779779489298","1399439873246044_122106353793489298"]
for i in ids:
    out[i]=g(i,fields="id,is_published,created_time,status_type,permalink_url,privacy,scheduled_publish_time,is_hidden,is_expired,attachments{type,media_type}")
out["feed"]=g(f"{P}/feed",fields="id,created_time,status_type,is_published,message",limit=8)
out["published_posts"]=g(f"{P}/published_posts",fields="id,created_time,status_type",limit=8)
out["photos_uploaded"]=g(f"{P}/photos",fields="id,created_time,album{name}",type="uploaded",limit=5)
json.dump(out,open("diag/result.json","w"),indent=1)
