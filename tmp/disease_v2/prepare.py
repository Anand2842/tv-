import csv, json, re, sys
from collections import Counter

source = '/Users/anand/Downloads/Disease_Intelligence_Master - Disease_Intelligence_Master.csv'
with open(source, encoding='utf-8-sig', newline='') as f:
    rows = list(csv.reader(f))
header = rows[1]
records = [(i, dict(zip(header, r))) for i, r in enumerate(rows[2:], 3) if len(r)>6 and r[1].strip()]
output=[]
for index, (line, d) in enumerate(records, 1):
    crop=d['Crop'].strip().title()
    name=d['Disease_Name'].strip()
    if crop == 'Bitter':
        crop='Bitter Gourd'
        name=re.sub(r'^Gourd\s+', '', name, flags=re.I)
    scientific=d['Scientific_Name'].strip()
    oldcat=d['Category'].strip()
    cat=oldcat if oldcat in ['Fungal','Bacterial','Viral','Phytoplasma','Nematode','Insect','Mite','Nutrient','Physiological'] else ''
    cause=''
    issues=['Identity and category require qualified review']
    s=(name+' '+scientific).lower()
    if oldcat=='Nutrient/Physiological':
        cat='Nutrient' if 'deficiency' in name.lower() else 'Physiological'
        scientific='N/A'
        cause=name if cat=='Nutrient' else ''
    if 'leaf miner' in s:
        cat='Insect'
    if 'mite' in s:
        cat='Mite'
    if 'spotted bollworm' in s or 'tobacco caterpiller' in s or 'hadda beetle' in s:
        cat='Insect'
    if crop=='Potato' and name.lower()=='potato scabs':
        cat='Bacterial'
    if crop=='Coconut' and name=='Root (Wilt) Disease':
        cat='Phytoplasma'
    if any(x in s for x in ['phytophthora','pythium','downy mildew','peronospora','plasmopara']):
        cat=''
        issues.append('Oomycete or mixed cause: allowed categories do not cover this accurately')
    if oldcat=='Algal' or 'snail' in s:
        cat=''
        issues.append('Cause is outside the allowed category list')
    if not cat: issues.append('Category unresolved')
    if not scientific: issues.append('Scientific name missing')
    if crop=='Gram': issues.append('Crop identity ambiguous; distinguish gram types')
    if crop=='Eggplant' and 'of pepper' in name.lower(): issues.append('Crop and disease name conflict')
    prefix=re.sub('[^A-Z]','',crop.upper())[:3].ljust(3,'X')
    new_id=f'{prefix}-{index:04d}'
    output.append({'id':new_id,'old_id':d['Disease_ID'].strip(),'source_line':line,'crop':crop,'name':name,'synonyms':d['Synonyms'].strip(),'scientific':scientific,'category':cat,'cause':cause,'issues':'; '.join(issues)})
with open('/Users/anand/Documents/New project/tmp/disease_v2/data.json','w') as f:
    json.dump(output,f,ensure_ascii=False)
print('Rows',len(output),'blank categories',sum(not r['category'] for r in output),'blank scientific names',sum(not r['scientific'] for r in output),'crop labels',len(set(r['crop'] for r in output)))
