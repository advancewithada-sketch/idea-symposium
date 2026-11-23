# Usage: python3 trends.py "phrase" [geo] -> JSON {phrase, rising:[..], top:[..], trend:{first,last,direction}} from Google Trends (past 90 days)
import sys, json, time, urllib.parse, http.cookiejar, urllib.request
kw=sys.argv[1]; geo=sys.argv[2] if len(sys.argv)>2 else ""
cj=http.cookiejar.CookieJar(); op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
op.addheaders=[("User-Agent","Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/124 Safari/537.36"),("Accept-Language","en-US")]
def get(u,tries=4):
    for a in range(tries):
        try: return op.open(u,timeout=40).read().decode("utf-8","ignore")
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(4*(a+1)); continue
            raise
    raise SystemExit(json.dumps({"phrase":kw,"error":"rate-limited by Google Trends"}))
try: op.open("https://trends.google.com/trends/explore?q="+urllib.parse.quote(kw),timeout=40).read()
except Exception: pass
req={"comparisonItem":[{"keyword":kw,"geo":geo,"time":"today 3-m"}],"category":0,"property":""}
ex=json.loads(get("https://trends.google.com/trends/api/explore?hl=en-US&tz=300&req="+urllib.parse.quote(json.dumps(req)))[4:].lstrip(")]}',\n"))
out={"phrase":kw,"rising":[],"top":[],"trend":None,"source":"Google Trends, past 90 days"+(", "+geo if geo else ", worldwide")}
for w in ex.get("widgets",[]):
    tok=w["token"]; r=urllib.parse.quote(json.dumps(w["request"]))
    if w["id"]=="TIMESERIES":
        d=json.loads(get(f"https://trends.google.com/trends/api/widgetdata/multiline?hl=en-US&tz=300&req={r}&token={tok}")[5:])
        vals=[p["value"][0] for p in d["default"]["timelineData"]]
        if vals:
            n=max(1,len(vals)//3); a=sum(vals[:n])/n; b=sum(vals[-n:])/n
            low=b<5 and a<5
            out["trend"]={"first_month_avg":round(a,1),"last_month_avg":round(b,1),"direction":"too little search volume" if low else "rising" if b>a*1.2 else "falling" if b<a*0.8 else "steady"}
    if w["id"]=="RELATED_QUERIES":
        d=json.loads(get(f"https://trends.google.com/trends/api/widgetdata/relatedsearches?hl=en-US&tz=300&req={r}&token={tok}")[5:])
        L=d["default"]["rankedList"]
        if len(L)>0: out["top"]=[x["query"] for x in L[0]["rankedKeyword"][:8]]
        if len(L)>1: out["rising"]=[{"q":x["query"],"growth":x.get("formattedValue","")} for x in L[1]["rankedKeyword"][:8]]
print(json.dumps(out,ensure_ascii=False))