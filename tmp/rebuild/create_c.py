import csv,json,re
from pathlib import Path
p='/Users/anand/Downloads/Disease_Intelligence_Master - Disease_Intelligence_Master.csv'
rows=[]; physical_lines=[]
with open(p,encoding='utf-8-sig',newline='') as f:
 reader=csv.reader(f); previous_end=0
 for row in reader:
  start=previous_end+1; previous_end=reader.line_num
  rows.append(row); physical_lines.append(start)
rows=rows[2:]; physical_lines=physical_lines[2:]
ins={534,548,570,571,573,598,604,613,645,656,668,690,708,713,733}
mites={615,643,660,701,746,768}
phys={522,580,606,677,678,681,683,684,686,702,706,712,724}
uncertain={547:'Tuber discoloration is a broad symptom; cause is unspecified.',558:'Snail is a mollusc, outside the permitted category vocabulary.',670:'Yellow stunt and listed organism complex need crop-specific verification.',671:'Adventitious roots can reflect different stresses; original row does not specify cause.',692:'Leaf variegation can reflect genetic, viral or other causes.',709:'Russeting is a nonspecific symptom with multiple possible causes.',740:'Cephaleuros is an alga, outside the permitted category vocabulary.'}
correctcat={738:'Phytoplasma',541:'Bacterial',552:'Bacterial',623:'Bacterial',664:'Viral',669:'Bacterial',689:'Viral'}
# Source-supported specific corrections, not full-row evidence.
correctscient={551:'Xanthomonas oryzae pv. oryzae',559:'Nephotettix spp.',572:'Rhizoctonia solani',574:'Sarocladium oryzae',650:'Ceratovacuna lanigera',699:'Leveillula taurica / Oidiopsis neolycopersici'}
sources={541:'https://agritech.tnau.ac.in/crop_protection/potato_phdiseases_5.html',551:'https://www.agritech.tnau.ac.in/crop_protection/rice_diseases/rice_23.html',552:'https://agritech.tnau.ac.in/expert_system/paddy/cpdisbls.html',559:'https://agritech.tnau.ac.in/crop_protection/crop_pdf/rice.pdf',570:'https://agritech.tnau.ac.in/crop_protection/crop_pdf/rice.pdf',572:'https://www.agritech.tnau.ac.in/govt_schemes_services/aas/paddy.html',574:'https://www.agritech.tnau.ac.in/crop_protection/rice_diseases/rice_5.html',638:'https://agritech.tnau.ac.in/crop_protection/crop_pdf/Sugarcane.pdf',645:'https://agritech.tnau.ac.in/crop_protection/crop_pdf/Sugarcane.pdf',650:'https://agritech.tnau.ac.in/crop_protection/sugarcane/crop_prot_crop_insectpest%20_sugarcane_9.html',689:'https://agritech.tnau.ac.in/org_farm/orgfarm_tomato_diseases.html',699:'https://www.agritech.tnau.ac.in/crop_protection/tomato_diseases_10.html'}
oomycete_names=('Phytophthora','Pythium','Albugo','Plasmopara','Peronospora')
oomycete_inds={538,599,653,707,735,742,747,749,752,756,760,763}
ret=[]
for i,r in enumerate(rows,1):
 if i<521: continue
 oldid,crop,name,syn,sci,cat=(r[j].strip() for j in range(1,7))
 crop=crop.title() if crop.isupper() else crop
 category=cat; scientific=sci; cause=''; issues=[]; changes=[]
 def change(field,old,new,conf='candidate, needs expert review'):
  if old != new: changes.append({'field':field,'from':old,'to':new,'confidence':conf,'review_required':True})
 if crop != r[2].strip(): change('crop',r[2].strip(),crop,'case normalization; needs vocabulary review')
 if cat=='Pest': category='Insect'
 if i in ins: category='Insect'
 if i in mites: category='Mite'
 if cat=='Nutrient/Physiological': category='Nutrient' if 'deficiency' in name.lower() else 'Physiological'
 if i in phys: category='Physiological'
 if i in correctcat: category=correctcat[i]
 if i in uncertain: category=''; issues.append(uncertain[i])
 if i in oomycete_inds or any(x.lower() in sci.lower() for x in oomycete_names) or 'downy mildew' in name.lower():
  category=''; issues.append('Oomycete is not a fungus; required fixed category vocabulary lacks Oomycete. Do not classify as fungal without taxonomy decision.')
 if i==670: scientific=''; issues.append('Mixed pathogen label does not establish cause of yellow stunt.')
 if i in correctscient: scientific=correctscient[i]
 if category in ('Nutrient','Physiological'):
  scientific='N/A'
  if 'deficiency' in name.lower(): cause=name
  elif i==678: cause='Calcium-related physiological disorder; confirm causal conditions.'
  else: cause=name
 if not scientific: issues.append('Scientific name missing or unresolved.')
 if scientific and scientific!='N/A' and i not in sources: issues.append('Supplied scientific name not independently verified for this crop and condition.')
 if not category: issues.append('Category unresolved; exclude from release.')
 if i==699: issues.append('Multiple organisms cause tomato powdery mildew; source gives alternatives, not proof of which applies to this entry.')
 if i==650: issues.append('Source lists both C. lanigera and C. graminum; the broader common name may include more than one species.')
 if i==674 or i==675: issues.append('Check disease identity and possibility of multiple bacterial species; avoid forcing one species.')
 change('category',cat,category,'high-confidence correction' if i in sources or category in ('Nutrient','Physiological') else 'candidate; independent confirmation required')
 change('scientific_name',sci,scientific,'source-supported candidate' if i in correctscient else ('category-driven N/A; cause needs review' if scientific=='N/A' else 'candidate; independent confirmation required'))
 ret.append({'source_record_number':i,'source_csv_row_number':i+2,'source_csv_start_line':physical_lines[i-1],'original_id':oldid,'original':{'crop':r[2].strip(),'disease_name':name,'synonyms':syn,'scientific_name':sci,'category':cat},'proposed':{'crop':crop,'disease_name':name,'synonyms':syn,'scientific_name':scientific,'category':category,'cause':cause},'changes':changes,'category_confidence':'candidate; not fully independently verified','review_required':True,'release_ready':False,'issues':issues,'sources_for_identification_only':[sources[i]] if i in sources else []})
out='/Users/anand/Documents/New project/tmp/rebuild/review_c.json'
Path(out).write_text(json.dumps(ret,ensure_ascii=False,indent=2)+'\n')
from collections import Counter
print('rows',len(ret),'changes',sum(len(x['changes']) for x in ret),'missing category',sum(not x['proposed']['category'] for x in ret),'missing scientific',sum(not x['proposed']['scientific_name'] for x in ret))
print(Counter(x['proposed']['category'] or 'Unresolved' for x in ret))
print(out)
