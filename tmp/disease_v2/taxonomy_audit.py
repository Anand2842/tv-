import concurrent.futures, json, re, time, requests
from urllib.parse import quote

path='/Users/anand/Documents/New project/tmp/disease_v2/'
rows=json.load(open(path+'data.json'))
names=sorted({re.sub(r'\s+spp?\.$','',r['scientific']) for r in rows if re.fullmatch(r'[A-Z][a-z]{3,}(?:\s+spp?\.)?',r['scientific']) and r['scientific'] not in ('Physiological','Phytoplasma','Genetic')})
def get(name):
    url='https://www.ebi.ac.uk/ena/taxonomy/rest/scientific-name/'+quote(name,safe='')
    try:
        r=requests.get(url,timeout=20,headers={'User-Agent':'DiseaseIntelligenceReview/2.1 contact research'})
        r.raise_for_status()
        results=r.json()
        exact=[x for x in results if x.get('scientificName','').lower()==name.lower()]
        if len(exact)!=1: return name, {'status':'ambiguous or no exact match','url':url}
        x=exact[0]
        lineage=x.get('lineage','')+'; '+x.get('scientificName','')
        if re.search(r'\bOomycota\b',lineage,re.I): cat='Oomycete (not in allowed list)'
        elif re.search(r'\bMollicutes\b|\bPhytoplasma\b',lineage,re.I): cat='Phytoplasma'
        elif re.search(r'\bBacteria\b',lineage,re.I): cat='Bacterial'
        elif re.search(r'\bFungi\b',lineage,re.I): cat='Fungal'
        elif re.search(r'\bNematoda\b',lineage,re.I): cat='Nematode'
        elif re.search(r'\bAcari\b|\bAcariformes\b|\bParasitiformes\b',lineage,re.I): cat='Mite'
        elif re.search(r'\bInsecta\b',lineage,re.I): cat='Insect'
        else: cat='Other or unresolved'
        return name, {'status':'exact name match','category':cat,'taxid':x.get('taxId'),'lineage':lineage,'url':'https://www.ebi.ac.uk/ena/taxonomy/rest/tax-id/'+x.get('taxId','')}
    except Exception as e:
        return name, {'status':'lookup failed','reason':str(e)[:120],'url':url}
out={}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    for i,(name,result) in enumerate(pool.map(get,names),1):
        out[name]=result
        if i%25==0: print(i,'/',len(names),flush=True)
json.dump(out,open(path+'taxonomy_extra.json','w'),ensure_ascii=False,indent=2)
print('Finished',len(out),'exact',sum(v['status']=='exact name match' for v in out.values()),flush=True)
