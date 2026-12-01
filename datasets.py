"""Fetch public World Bank indicators; retain provenance and missing values."""
import json,csv,urllib.request,datetime
from pathlib import Path
ROOT=Path(__file__).parent/'data'
INDICATORS={'SP.POP.TOTL':'Population','IT.NET.USER.ZS':'Internet users (%)','NY.GDP.MKTP.KD.ZG':'GDP growth (%)','SL.UEM.TOTL.ZS':'Unemployment (%)'}
def ingest():
 rows=[]
 for code,label in INDICATORS.items():
  url=f'https://api.worldbank.org/v2/country/IND/indicator/{code}?format=json&date=2015:2025&per_page=100'
  with urllib.request.urlopen(url,timeout=30) as r: data=json.load(r)
  for item in data[1]: rows.append(dict(country='India',indicator=label,code=code,year=item['date'],value=item['value'],source=url,retrieved=datetime.date.today().isoformat()))
 target=ROOT/'economic_indicators.csv'; temp=target.with_suffix('.tmp')
 with temp.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 temp.replace(target);return rows

def evidence():
 p=ROOT/'economic_indicators.csv'
 if not p.exists():return []
 with p.open() as f: rows=list(csv.DictReader(f))
 return [max((r for r in rows if r['code']==code and r['value']),key=lambda r:r['year'],default={}) for code in INDICATORS if any(r['code']==code and r['value'] for r in rows)]
if __name__=='__main__': print(f'Imported {len(ingest())} observations')
