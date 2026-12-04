import csv,json,re,collections
p='/Users/anand/Downloads/Disease_Intelligence_Master - Disease_Intelligence_Master.csv'
with open(p,encoding='utf-8-sig',newline='') as f: rows=list(csv.reader(f))[2:262]
out=[]
# Explicitly identifiable taxonomy corrections from original causal agent or pest name; candidates still require source review.
insects={33,47,53,57,69,74,75,85,88,89,98,112,135,146,147,156,174,187,197,198,206,208,210,211,212,216,218,221,225,233,234,237,245,250,258}
mites={54,111,115,194,228,256}
phys={30,38,121,140,152,153,154,158,161,186,209,214}
bact={70,86,109,110,176}
ambiguous={48:'Leaf variegation is a symptom with multiple causes; category and causal agent unresolved.',76:'Leaf variegation is a symptom with multiple causes; category and causal agent unresolved.',79:'Wet rot is ambiguous; pathogen and condition need source confirmation.',91:'Wet rot is ambiguous; pathogen and condition need source confirmation.',102:'Cephaleuros is an alga; no matching category exists in the requested list.',148:'Disease complex includes true fungi and Phytophthora (an oomycete); fixed categories are taxonomically incomplete.',157:'Leaf reddening can have several causes; category and cause require specific diagnosis.',188:'Leaf variegation is a symptom with multiple causes; category and causal agent unresolved.',217:'Leaf variegation is a symptom with multiple causes; category and causal agent unresolved.',236:'Wet rot is ambiguous; pathogen and condition need source confirmation.'}
# Insect is a category candidate even when source gives only common name, but no invented scientific name.
specific_sources={110:'https://agritech.tnau.ac.in/crop_protection/citrus_diseases_5.html',112:'https://agritech.tnau.ac.in/crop_protection/citrus_pest/citrus_8.html',146:'https://www.agritech.tnau.ac.in/crop_protection/crop_prot_crop_insectpest%20_cotton.html',219:'https://agritech.tnau.ac.in/pdf/9.pdf'}
causes={'Iron':'Iron deficiency','Nitrogen':'Nitrogen deficiency','Phosphorus':'Phosphorus deficiency','Potassium':'Potassium deficiency','Magnesium':'Magnesium deficiency','Calcium':'Calcium deficiency','Zinc':'Zinc deficiency'}
for i,r in enumerate(rows,1):
 _,id,crop,name,syn,scientific,cat=r[:7]; notes=[]; source=specific_sources.get(i,''); scientific=scientific.strip(); cause=''; orig=(crop,name,scientific,cat)
 if crop=='Bitter' and name.startswith('Gourd '): crop='Bitter Gourd'; name=name[6:]; notes.append('Crop/name split corrected.')
 if i==198: name='Redcurrant Blister Aphid'
 if i==250: name='Tobacco Caterpillar'
 if i==146: name='Dusky Cotton Bug'; notes.append('Scientific name indicates dusky cotton bug; former common name Dusty Cotton Stainer should be checked.')
 if i in ambiguous: category=''; notes.append(ambiguous[i])
 elif i in insects: category='Insect'
 elif i in mites: category='Mite'
 elif i in bact: category='Bacterial'
 elif i==113: category='Viral'
 elif i==219: category='Phytoplasma'; scientific='Phytoplasma'
 elif i in phys: category='Physiological'
 elif 'Deficiency' in name:
  category='Nutrient'; cause=next((v for k,v in causes.items() if k.lower() in name.lower()),'');
 elif cat=='Pest': category='Insect'; notes.append('Insect candidate from pest common name; source confirmation required.')
 elif cat in ('Fungal','Bacterial','Viral','Phytoplasma','Nematode','Insect','Mite','Nutrient','Physiological'): category=cat
 else: category=''; notes.append('Category unresolved.')
 if i==110: scientific='Candidatus Liberibacter asiaticus'; notes.append('Candidate agent specified in TNAU source; other agents of citrus greening also exist.')
 if category in ('Nutrient','Physiological'):
  if not cause:
   if 'Herbicide' in name: cause='Herbicide injury'
   elif i==140: cause='Premature germination in boll'
   else: cause=''; notes.append('Specific non-infectious cause needs review.')
  scientific='N/A'
 if not scientific: notes.append('Scientific name is missing; do not infer a species without a disease-specific source.')
 if crop=='Gram': notes.append('Gram may mean chickpea, black gram or green gram; crop identity must be resolved for this row.')
 if i==34: notes.append('Yellow and black Sigatoka are distinct diseases with distinct causal agents; split into separately sourced records.')
 if i in (40,63,73,80,84,191,201,241,254): notes.append('Crop/pathogen name, taxonomy and/or disease grouping requires particular source verification; oomycetes are not true fungi.')
 if i==56 or i==251: notes.append('Leaf crinkle agent and crop identity need verification; disease etiology may be unresolved.')
 notes.append('Candidate only: row is not release-ready; disease-specific evidence and native Hindi sign-off remain required.')
 out.append({'source_row':i,'source_id':id,'crop':crop,'disease_name':name,'synonyms':syn,'scientific_name_candidate':scientific,'category_candidate':category,'cause_candidate':cause,'source_link':source,'review_status':'UNVERIFIED / EXCLUDE FROM RELEASE','notes':notes,'original':{'crop':orig[0],'disease_name':orig[1],'scientific_name':orig[2],'category':orig[3]}})
path='/Users/anand/Documents/New project/tmp/rebuild/review_a.json'
with open(path,'w',encoding='utf-8') as f: json.dump(out,f,ensure_ascii=False,indent=2)
print(len(out), collections.Counter(x['category_candidate'] for x in out)); print('Missing scientific names',sum(not x['scientific_name_candidate'] for x in out));print('Source links',sum(bool(x['source_link']) for x in out))
