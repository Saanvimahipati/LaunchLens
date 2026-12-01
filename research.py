import datetime, json, re, urllib.request, urllib.parse

def collect(idea):
    # Only send public topic keywords, not the full startup submission.
    topic=' '.join(re.findall(r'[\w-]+',str(idea.get('industry',''))+' '+str(idea.get('solution','')))[:12])
    stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
    results=[]; notes=[]
    def get(url, params):
        req=urllib.request.Request(url+'?'+urllib.parse.urlencode(params),headers={'User-Agent':'LaunchLensResearch/1.0 (educational local prototype)','Accept':'application/json'})
        with urllib.request.urlopen(req,timeout=15) as response: return json.load(response)
    try:
        data=get('https://en.wikipedia.org/w/api.php',{'action':'query','generator':'search','gsrsearch':topic,'gsrlimit':3,'prop':'extracts|info','exintro':1,'explaintext':1,'exchars':500,'inprop':'url','format':'json'})
        for p in data.get('query',{}).get('pages',{}).values():
            results.append(dict(title=p['title'],url=p['fullurl'],description=p.get('extract',''),provider='Wikipedia',kind='Background (not verified competitor)',retrieved=stamp))
        notes.append('Wikipedia: request completed.')
    except Exception as e: notes.append('Wikipedia unavailable: '+type(e).__name__)
    try:
        data=get('https://api.crossref.org/works',{'query.bibliographic':topic,'rows':4,'select':'title,DOI,published,container-title'})
        for p in data.get('message',{}).get('items',[]):
            if not p.get('DOI') or not p.get('title'): continue
            date=p.get('published',{}).get('date-parts',[[]])[0]
            results.append(dict(title=p['title'][0],url='https://doi.org/'+urllib.parse.quote(p['DOI'],safe='/'),description='Publication metadata only; findings not retrieved. '+', '.join(p.get('container-title',[])),provider='Crossref',kind='Research reference',published='-'.join(map(str,date)),retrieved=stamp))
        notes.append('Crossref: request completed.')
    except Exception as e: notes.append('Crossref unavailable: '+type(e).__name__)
    return results,notes
