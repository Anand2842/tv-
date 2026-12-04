from pathlib import Path
import json, re, csv, html

root=Path('/Users/anand/Documents/New project/output/rice-blast-research')
src=root/'sources'
data=json.loads((src/'citation-verification.json').read_text())
refs={}
def clean(t): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',str(t))).strip()
for i,r in enumerate(data['records'],1):
    m={k:clean(v) for k,v in r['metadata'].items()}
    key=f'R{i:02}'
    refs[key]={**m,'id':key,'url':'https://doi.org/'+r['doi'],'accessed':'2026-10-28'}
refs['R21']={'id':'R21','authors':'Guo, C., Pleiss, G., Sun, Y., Weinberger, K. Q.','year':'2017','title':'On Calibration of Modern Neural Networks','journal':'Proceedings of Machine Learning Research','volume':'70','pages':'1321-1330','url':'https://proceedings.mlr.press/v70/guo17a.html','accessed':'2026-10-28'}
official=[
('D01','India Meteorological Department','IMD public API reference','https://api.imd.gov.in/public/api_reference.html'),
('D02','Press Information Bureau, Government of India','Official account of district and block agrometeorological forecast services, 4 February 2026','https://www.pib.gov.in/PressReleasePage.aspx?PRID=2223075&lang=2&reg=48'),
('D03','Copernicus Data Space Ecosystem','Sentinel-2 data and mission documentation','https://documentation.dataspace.copernicus.eu/Data/SentinelMissions/Sentinel2.html'),
('D04','India Meteorological Department','Data Supply Portal: historical meteorological observations','https://dsp.imdpune.gov.in/')]
for key,author,title,url in official:
    refs[key]={'id':key,'authors':author,'year':'accessed 2026','title':title,'journal':'Official documentation','url':url,'accessed':'2026-10-28'}
(src/'references.json').write_text(json.dumps(refs,ensure_ascii=False,indent=2)+'\n')

def reference(key):
    r=refs[key]; tail=r.get('journal','')
    if r.get('volume'): tail+=', '+r['volume']
    if r.get('pages'): tail+=': '+r['pages']
    return f"**{key}.** {r['authors']} ({r['year']}). [{r['title']}]({r['url']}). {tail}."

def cite(match):
    content=match.group(1)
    if not re.fullmatch(r'[RD0-9, \-]+',content):return match.group(0)
    keys=[]
    for part in content.split(','):
        part=part.strip()
        if '-' in part:
            a,b=part.split('-');keys.extend(f'{a[0]}{i:02}' for i in range(int(a[1:]),int(b[1:])+1))
        else: keys.append(part)
    if not all(k in refs for k in keys):return match.group(0)
    return ', '.join(f'[{k}]({refs[k]["url"]})' for k in keys)

for path in sorted(root.glob('0*.md')):
    text=path.read_text()
    text=re.sub(r'\[([^\]\n]+)\](?!\()',cite,text)
    used=set(re.findall(r'\[([RD]\d{2})\]\(',text))
    order=list(refs)
    text=text.replace('{{REFERENCES_ALL}}','\n\n'.join(reference(k) for k in order))
    text=text.replace('{{REFERENCES_USED}}','\n\n'.join(reference(k) for k in order if k in used))
    path.write_text(text)

rows=[
('R01','Indian weather-based forecasting','Historical local weather and disease datasets; ML versus statistical models','Established an Indian precedent for weather-based ML prediction','Historical performance is not operational forecast or new-region validation','Retain a strong weather-plus-records baseline'),
('R02','Process models versus ML','Four European site-season datasets; disease-severity forecasting','Reported average R-squared about 0.50 for ML versus 0.40 for process models','Small site-season sample; R-squared is not probability calibration','Compare process and statistical baselines using independent seasons'),
('R03','Leaf-wetness measurement','Dielectric wetness sensors and leaf-blast forecasting in Japan','Sensor installation and interpretation influence forecasting','Local instrument configuration cannot be universalized','Calibrate measured and inferred wetness locally'),
('R04','Short-term early warning','About 1000 surveys, 50 Taiwan fields, 2014-2021; weather and WRF forecasts','Reported 87.3% accuracy and a seven-day warning capability in that setting','Historical lookback is not future lead time; India transfer untested','Archive actual issued weather forecasts and define onset timing'),
('R05','Panicle occurrence and incidence','18 years of county data in China; occurrence and seasonal incidence models','Occurrence accuracy 78.39%; incidence model also evaluated','County seasonal endpoints differ from three-day field neck-blast onset','Separate spatial scale, prediction horizon and disease endpoint'),
('R06','Satellite disease-associated classification','Spanish rice fields over 2021-2024; 2024 held out; reported 94 fields','Classification up to about 94% at 55 days after sowing','Classes largely based on yield; diagnostic observations in smaller subset; not direct onset labels','Use independent field diagnosis and retain yield as a distinct outcome'),
('R07','UAV RGB panicle symptom segmentation','1175 images from low-altitude UAV imagery','Reported 91.4% overall accuracy and about 79% IoU','Current visible panicle symptoms; image split does not establish future field risk','Use for symptom localization; validate separate confirmed neck endpoint'),
('R08','UAV multispectral leaf severity','1801 curated image regions from small experimental plots over two years','Reported 98.90% holdout classification accuracy','Image regions are not independent farms; limited cultivar/acquisition domain','Evaluate with field, season and flight grouping'),
('R09','Indian ANN and logistic advisory models','Weather and disease observations across three cropping seasons','Reported severity R-squared 0.86 and AUC about 0.98','Accessible abstract/publisher text does not establish independent prospective transfer','Treat local thresholds as candidates requiring prospective calibration'),
('R10','Korean epidemic ANN','Seasonal weather and previous disease histories','Best reported recall 66.3%','Seasonal epidemic endpoint; missed events remain substantial','Report sensitivity and false alerts, not accuracy alone'),
('R11','Satellite spectral-index models','Spectral indices and deep learning for disease-condition classification','Reported EVI-based accuracy 89.67%','Accessible account does not establish directly comparable prospective symptom lead time','Audit labels and independent evaluation before operational use'),
('R12','Panicle stage and temperature','Controlled panicle-infection experiments','Developmental stage and temperature influence infection','Artificial inoculation cannot define a universal natural field window','Observe stage and recalibrate local susceptibility relationships'),
('R13','Leaf-to-neck transmission','Two microfield experiments with susceptible cultivars and protected/unprotected tillers','Neck disease occurred under both protected and unprotected conditions','Experimental context does not establish a universal conversion from leaf to neck disease','Include prior leaf severity as a predictor, not a deterministic rule'),
('R14','Assam UAV-Sentinel crop monitoring','Farm-scale crop attributes under variable cropping scenarios','Demonstrates integration for crop growth and canopy measurements','Not a blast-forecasting study; does not settle monsoon cloud limitations','Use as an engineering precedent only'),
('R15','Structured-data cross-validation','Methodological analysis of spatial, temporal and hierarchical validation','Supports validation aligned to the intended generalization task','Not a rice-blast performance study','Keep fields, flights and seasons grouped; reserve external evaluation'),
('R16','Daily epidemiological modelling','EPIRICE structure with temperature, wetness, age and cultivar factors','Provides a biologically organized daily suitability framework','Suitability is not an observed infection probability without calibration and inoculum context','Use as a process baseline or mechanistic feature set'),
('R17','Crop-disease coupling','WARM-linked leaf and panicle blast impacts; Italian sites and cultivars','Supports linking crop development, disease and damage','Impact modelling differs from short-term onset forecasting','Model disease and stage jointly while retaining distinct outcomes'),
('R18','Panicle susceptibility window','Field protection experiments at different heading periods','Infection remained possible through 15 days after initial heading in these experiments','Specific cultivars, weather and fields; not a universal schedule','Monitor across reproductive development and freeze a local operational window'),
('R19','UAV phenology','Multispectral estimation of heading rate across rice varieties','Helps identify crop-development timing','Heading prediction is not blast diagnosis or future infection probability','Ground-check stage estimates and use them as susceptibility context'),
('R20','UAV hyperspectral detection','Artificial and natural disease observations; narrow-band index and ML','Reported 95.9% detection accuracy','Symptomatic acquisition; narrow bands may not exist on generic multispectral sensors','Separate current detection from presymptomatic forecasting and verify sensor bands')]
with (src/'evidence-matrix.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['reference_id','authors','year','topic','setting_and_endpoint','reported_evidence','critical_limitation','design_implication','primary_source'])
    for key,topic,setting,result,limit,implication in rows:
        r=refs[key];w.writerow([key,r['authors'],r['year'],topic,setting,result,limit,implication,r['url']])

bib=[]
for key,r in refs.items():
    fields={'author':r['authors'],'title':r['title'],'year':r['year'],'url':r['url'],'note':'Accessed 28 October 2026; abbreviated author list as verified in source metadata'}
    if 'doi' in r:fields['doi']=r['doi']
    if r.get('journal'):fields['journal']=r['journal']
    body=',\n'.join('  '+k+' = {'+v.replace('&','\\&')+'}' for k,v in fields.items())
    bib.append('@misc{'+key+',\n'+body+'\n}')
(src/'references.bib').write_text('\n\n'.join(bib)+'\n')
(root/'figures/system-architecture.mmd').write_text('''flowchart TB
  W["Weather: issued IMD forecasts and observations"]
  S["Satellite: Sentinel-2 canopy time series"]
  D["Drone: RGB and multispectral; thermal optional"]
  F["Field records: cultivar, stage, diagnosis, management"]
  Q["Time-aligned field data: quality, availability, observation age"]
  W --> Q
  S --> Q
  D --> Q
  F --> Q
  Q --> E["Weather and epidemiological suitability"]
  Q --> C["Canopy condition"]
  Q --> P["Crop-stage susceptibility"]
  E --> X["Fusion; separate disease and horizon calibrators"]
  C --> X
  P --> X
  X --> L["Leaf blast: symptom onset and severity progression"]
  X --> N["Neck blast: stage-specific onset and later panicle damage"]
  L --> O["Field risk maps; forecast window; uncertainty; scouting alerts"]
  N --> O
  O --> V["Field verification and diagnostic review"]
  V -. "New observations; no automatic retraining" .-> F
  V --> G["Versioned evaluation and release review"]
''')
print('Prepared references:',len(refs),'Evidence rows:',len(rows))
