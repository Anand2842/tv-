import csv,json,re,collections
path='/Users/anand/Downloads/Disease_Intelligence_Master - Disease_Intelligence_Master.csv'
with open(path,encoding='utf-8-sig',newline='') as f: rows=list(csv.reader(f))[2:]
# Candidate curation, not a scientific validation or a release decision.
insects={267,273,307,309,320,331,346,364,369,377,397,421,434,465,480,492,514}
mites={317,336,376,386,456,474,500}
bacteria={284,287,388}
phys={289,298,339,343,347,367,370,405,418,438,455,466,475,516}
# A strict list omits oomycetes and algae. Classifying these as fungi is inaccurate.
outside={280:'Downy mildew caused by an oomycete; no permitted category.',304:'Cephaleuros is an alga; no permitted category.',340:'Cottony leak is caused by an oomycete; no permitted category.',342:'Downy mildew caused by an oomycete; no permitted category.',353:'Downy mildew caused by an oomycete; no permitted category.',396:'Peronospora is an oomycete; no permitted category.',411:'Phytophthora is an oomycete; no permitted category.'}
review_notes={261:'Common name does not establish species; synonym soft scale is a different group.',271:'Confirm host and actual pest identity before use.',279:'Check geographical and host relevance before inclusion.',284:'Correct bacterium classification; species assignment requires review.',289:'Variegation can have genetic or infectious causes; confirm diagnosis.',291:'The disease name and scientific-name field may refer to different viruses; confirm identity.',298:'Crazy top is an oomycete disease, not a synonym of rapid growth syndrome; remove synonym pending review.',312:'Gummosis has multiple possible causes; confirm organism and synonym.',329:'Weaver ant is commonly a beneficial predator; confirm pest status on this crop before inclusion.',335:'Cassava mosaic disease is caused by multiple possible viruses; identify pathogen or retain a pathogen group.',339:'Blossom-end rot is physiological and associated with impaired calcium supply, not always soil calcium deficiency.',343:'Fruit cracking can have multiple causes; confirm.',347:'Variegation has multiple possible causes; confirm.',367:'Confirm diagnosis of herbicide injury.',370:'Variegation has multiple possible causes; confirm.',405:'Variegation has multiple possible causes; confirm.',416:'Didymella rabiei is associated with chickpea; do not assume it causes pea Ascochyta blight. Verify pathogen.',433:'Expand virus name; confirm identity.',437:'Two separate diseases/causes are combined; split or clearly resolve before release.',438:'Variegation can have multiple causes; confirm.',455:'Blossom-end rot is physiological and associated with impaired calcium supply, not always soil calcium deficiency.',466:'Variegation has multiple possible causes; confirm.',472:'Sooty mould is a complex of fungi; exact causal identity needs verification.',475:'Sunburn is physiological damage.',495:'Confirm virus identity and pigeonpea host.',503:'Confirm pathogen name and species: pigeonpea sterility mosaic is associated with more than one virus.',516:'Fruit cracking can have multiple causes; confirm.',520:'Confirm pest identity because more than one species is called pomegranate fruit borer.'}
links={275:[{'url':'https://agritech.tnau.ac.in/pdf/8.pdf','scope':'TNAU lists maize bacterial stalk rot and the causal organism Erwinia dissolvens; taxonomy should be checked.'}],304:[{'url':'https://www.agritech.tnau.ac.in/govt_schemes_services/aas/mango_ex.html','scope':'TNAU identifies mango red rust as an algal disease caused by Cephaleuros virescens.'}],434:[{'url':'https://agritech.tnau.ac.in/crop_protection/groundnut/Crop-production-entomology-2.html','scope':'TNAU identifies groundnut leaf miner as the insect Aproaerema modicella.'}],437:[{'url':'https://agritech.tnau.ac.in/org_farm/orgfarm_prac_agri_groundnut_diseases.html','scope':'TNAU describes early and late groundnut leaf spots as separate types with different causal fungi.'}],520:[{'url':'https://agritech.tnau.ac.in/crop_protection/pests%20of%20pome.html','scope':'TNAU names the anar butterfly Deudorix isocrates and distinguishes another fruit borer, Conogethes punctiferalis.'}]}
source_names={275:'Erwinia dissolvens'}
elems={'Iron':'Iron deficiency','Nitrogen':'Nitrogen deficiency','Phosphorus':'Phosphorus deficiency','Potassium':'Potassium deficiency','Magnesium':'Magnesium deficiency','Manganese':'Manganese deficiency'}
result=[]
for n in range(261,521):
 r=rows[n-1]; old_id,crop,name,syn,sci,cat=r[1:7]; reasons=[]; cause=''; candidate=cat; name2=name; syn2=syn; sci2=sci
 if n in insects: candidate='Insect'; reasons.append('Original fungal classification conflicts with the named insect.')
 elif n in mites: candidate='Mite'; reasons.append('Original pest classification refined to mite.')
 elif n in bacteria: candidate='Bacterial'; reasons.append('Original fungal classification conflicts with named bacterium.')
 elif n in phys: candidate='Physiological'; sci2='N/A'; reasons.append('Candidate physiological problem; confirm diagnosis.')
 elif cat=='Pest': candidate='Insect'; reasons.append('Named pest appears to be an insect; confirm identity and crop association.')
 elif cat=='Nutrient/Physiological':
  candidate='Nutrient' if 'Deficiency' in name else 'Physiological'; sci2='N/A';
  reasons.append('Cause and diagnosis require verification.')
 if n in outside: candidate=''; reasons.append(outside[n])
 if name.endswith('Deficiency'):
  for elem,desc in elems.items():
   if name.startswith(elem): cause=desc
 if n==298: syn2='RGS'
 if n==291: sci2=''; syn2=''; reasons.append('Conflicting viral identity suppressed pending evidence.')
 if n==335: sci2=''; reasons.append('Disease name is not a scientific name of one causative virus.')
 if n==416: sci2=''; reasons.append('Potentially incorrect causal organism suppressed.')
 if n==433: sci2=''; reasons.append('Abbreviation alone is insufficient to identify causative organism.')
 if n in source_names and not sci2: sci2=source_names[n]; reasons.append('Causal name copied from linked TNAU source; taxonomic revision still required.')
 if n in review_notes: reasons.append(review_notes[n])
 if not sci2: reasons.append('Scientific name unresolved.')
 if sci2 and sci2!='N/A' and n not in links: reasons.append('Scientific name retained from source, not independently verified.')
 reasons.append('Not release-ready: required content, verified sources, conditions, and native-speaker Hindi sign-off missing.')
 result.append({'source_row':n,'source_id':old_id,'crop':crop,'disease_name':name2,'synonyms':syn2,'scientific_name':sci2,'candidate_category':candidate,'cause':cause,'source_links':links.get(n,[]),'review_notes':reasons,'release_ready':False,'category_review_status':'candidate; specialist verification required'})
out='/Users/anand/Documents/New project/tmp/rebuild/review_b.json'
with open(out,'w',encoding='utf8') as f: json.dump(result,f,ensure_ascii=False,indent=2)
print('records',len(result),'categories',collections.Counter(x['candidate_category'] for x in result),'linked',sum(bool(x['source_links']) for x in result),'unresolved name',sum(not x['scientific_name'] for x in result),'outfile',out)
