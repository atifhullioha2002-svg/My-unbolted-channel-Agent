# YouTube videos of the last month by views: python3 agent/yt_views.py "query" "query"
import sys,re,json,urllib.request,urllib.parse,concurrent.futures as c
qs=sys.argv[1:] or ["actually works (3D Animation)","why 3D animation engineering explained","how works cutaway 3D animation"]
def f(q):
    u="https://www.youtube.com/results?sp=CAMSBAgEEAE%253D&hl=en&gl=US&search_query="+urllib.parse.quote(q)
    try: h=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0","Accept-Language":"en-US","Cookie":"CONSENT=YES+1"}),timeout=25).read().decode()
    except Exception as e: return q,str(e),[]
    m=re.search(r'ytInitialData = (\{.*?\});</script>',h,re.S)
    if not m: return q,"nodata %d"%len(h),[]
    out=[]
    def w(o):
        if isinstance(o,dict):
            if 'videoRenderer' in o:
                v=o['videoRenderer'];g=lambda k:(v.get(k)or{}).get('simpleText') or ''.join(r['text'] for r in (v.get(k)or{}).get('runs',[]))
                out.append((v['videoId'],g('title')[:80],g('viewCountText'),g('publishedTimeText'),g('lengthText'),g('ownerText')))
            for x in o.values(): w(x)
        elif isinstance(o,list):
            for x in o: w(x)
    w(json.loads(m[1])); 
    n=lambda s:int(re.sub(r'\D','',s) or 0)
    return q,"ok",sorted(out,key=lambda x:-n(x[2]))[:9]
with c.ThreadPoolExecutor(6) as p:
    for q,s,o in p.map(f,qs):
        print("##",q,s); [print("  ",*x,sep=" | ") for x in o]
