import csv,json,re,collections
base='/Users/anand/Documents/New project/tmp/rebuild/'
rows=list(csv.reader(open('/Users/anand/Downloads/Disease_Intelligence_Master - Disease_Intelligence_Master.csv',encoding='utf-8-sig',newline='')))[2:]
a,b,c=[json.load(open(base+'review_'+letter+'.json')) for letter in 'abc']
allrows=[]
allowed={'Fungal','Bacterial','Viral','Phytoplasma','Nematode','Insect','Mite','Nutrient','Physiological'}
for index,(source,x) in enumerate(zip(rows,a+b+c),1):
    if index<=260:
        crop=x['crop']; name=x['disease_name']; synonyms=x['synonyms']; sci=x['scientific_name_candidate']; cat=x['category_candidate']; cause=x['cause_candidate']; links=[x['source_link']] if x['source_link'] else []; notes=x['notes']
    elif index<=520:
        crop=x['crop']; name=x['disease_name']; synonyms=x['synonyms']; sci=x['scientific_name']; cat=x['candidate_category']; cause=x['cause']; links=x['source_links']; notes=x['review_notes']
    else:
        p=x['proposed']; crop=p['crop']; name=p['disease_name']; synonyms=p['synonyms']; sci=p['scientific_name']; cat=p['category']; cause=p['cause']; links=x['sources_for_identification_only']; notes=x['issues']
    cat=cat if cat in allowed else ''
    links=[v.get('url','') if isinstance(v,dict) else v for v in links]
    # AAA prefix is a stable label, global ordinal makes every new ID unique.
    prefix=''.join(re.findall(r'[A-Z]',crop.upper()))[:3].ljust(3,'X')
    proposed_id=f'{prefix}-{index:04d}'
    note=' | '.join(str(n) for n in notes if n)
    if not cat: note += ' | Category outside permitted list or unresolved; do not force a classification.'
    if not sci: note += ' | Scientific name unresolved.'
    if index==541:
        sci='Streptomyces spp.'; cat='Bacterial'; cause='Streptomyces species'; links=list(set(links+['https://www.icar.gov.in/sites/default/files/2022-06/IH-November-December-2019.pdf','https://agritech.tnau.ac.in/crop_protection/potato_phdiseases_5.html']))
        note += ' | Common scab may involve multiple Streptomyces species; example dossier on Scab draft.'
    allrows.append({'record':index,'original_id':source[1],'id':proposed_id,'crop':crop,'name':name,'synonyms':synonyms,'scientific':sci,'category':cat,'cause':cause,'source':'\n'.join(links),'notes':note,'old_category':source[6],'old_scientific':source[5]})
assert len(allrows)==774 and len({x['id'] for x in allrows})==774
json.dump(allrows,open(base+'merged.json','w'),ensure_ascii=False)
print('count',len(allrows),'no category',sum(not x['category'] for x in allrows),'no scientific',sum(not x['scientific'] for x in allrows),'sources',sum(bool(x['source']) for x in allrows),'category changes',sum(bool(x['category']) and x['category']!=x['old_category'] for x in allrows))
print('POT-0541',allrows[540]['id']); print('categories',collections.Counter(x['category'] for x in allrows))
