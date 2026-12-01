"""Public Wikipedia discovery + Wikidata company metadata; no AI invented names."""
import json, re, urllib.request, urllib.parse
from datetime import datetime, timezone

def fetch(host, params):
    req=urllib.request.Request(host+'?'+urllib.parse.urlencode(dict(params,format='json',maxlag=5)),headers={'User-Agent':'LaunchLensLocalStudentProject/1.0 (interactive company research)'})
    with urllib.request.urlopen(req,timeout=15) as response:
        data=json.load(response)
    if 'error' in data: raise RuntimeError('Public API error')
    return data

def collect(topic):
    rows=[]; notes=[]
    try:
        data=fetch('https://en.wikipedia.org/w/api.php',{'action':'query','generator':'search','gsrsearch':topic+' company','gsrlimit':20,'prop':'pageprops|extracts','ppprop':'wikibase_item','exintro':1,'explaintext':1,'exsentences':3})
        pages=list(data.get('query',{}).get('pages',{}).values())
        ids=[p.get('pageprops',{}).get('wikibase_item') for p in pages]
        ids=[i for i in ids if i and re.fullmatch(r'Q\d+',i)]
        entities=fetch('https://www.wikidata.org/w/api.php',{'action':'wbgetentities','ids':'|'.join(ids),'props':'claims|descriptions','languages':'en'}).get('entities',{}) if ids else {}
        for p in sorted(pages,key=lambda x:x.get('index',999)):
            q=p.get('pageprops',{}).get('wikibase_item'); entity=entities.get(q,{})
            desc=entity.get('descriptions',{}).get('en',{}).get('value','')
            extract=p.get('extract',''); claims=entity.get('claims',{})
            if not re.search(r'\b(company|corporation|startup|enterprise|business|firm|manufacturer|provider)\b',desc,re.I): continue
            websites=[c.get('mainsnak',{}).get('datavalue',{}).get('value','') for c in claims.get('P856',[])]
            website=next((w for w in websites if isinstance(w,str) and urllib.parse.urlsplit(w).scheme in ('http','https')), '')
            rows.append({'name':p['title'],'description':desc,'summary':extract[:1000],'website':website,'source':'https://www.wikidata.org/wiki/'+q,'article':'https://en.wikipedia.org/?curid='+str(p['pageid']),'retrieved':datetime.now(timezone.utc).isoformat(timespec='seconds')})
            if len(rows)>=8: break
        notes.append('Public database candidates; compare products, customers and geography manually. Coverage of small startups is limited.')
    except Exception as e:
        notes.append('Company lookup unavailable: '+type(e).__name__+'. Retry later.')
    return {'competitors':rows,'competitorNotes':notes}
