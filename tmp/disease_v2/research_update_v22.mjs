import fs from 'node:fs/promises';
import {FileBlob,SpreadsheetFile} from '@oai/artifact-tool';
const base='/Users/anand/Documents/New project', dir=`${base}/tmp/disease_v2`;
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(`${base}/outputs/disease_v2/Disease_Intelligence_v2.1_RESEARCH_DRAFT.xlsx`));
const sheet=wb.worksheets.getItem('Draft queue');
const grid=sheet.getRange('A1:AG775').values;
const header=grid[0], col=Object.fromEntries(header.map((h,i)=>[h,i]));
const pos=Object.fromEntries(grid.slice(1).map((r,i)=>[r[0],i+1]));
function get(id,key){return sheet.getCell(pos[id],col[key]).values[0][0] ?? ''}
function set(id,key,v){if(pos[id]===undefined || col[key]===undefined)throw Error(`Unknown ${id} ${key}`);sheet.getCell(pos[id],col[key]).values=[[v]];}
function addNote(id,s){if(!s)return;let x=get(id,'Review_Notes');if(!x.includes(s))set(id,'Review_Notes',x+'; '+s);}
const insectIds=['APP-0007','BIT-0062','CAB-0069','CAU-0085','CIT-0104','CIT-0105','EGG-0211','EGG-0212','EGG-0218','EGG-0225','EGG-0234','MAI-0299','MAN-0309','MAN-0315','MAN-0334','OKR-0364','OKR-0371','OKR-0372','OKR-0375','OKR-0379','OLI-0389','PAP-0408','PEP-0462','PEP-0468','PEP-0471','PIG-0493','PIG-0497','POM-0512','RIC-0559','RIC-0563','RIC-0566','RIC-0576','RIC-0582','SOY-0612','TOM-0688','TOM-0694','TOM-0696','TUR-0715','CAS-0759'];
for(const id of insectIds){set(id,'Category','Insect');addNote(id,'Insect group inferred from common name; crop association, pest status and species remain to be checked');}
for(const id of ['BAN-0030','BAR-0038','COT-0140','COT-0161','MAI-0298']){set(id,'Scientific_Name','N/A');set(id,'Category','Physiological');addNote(id,'Physiological category is provisional; confirm specific cause and diagnosis');}
for(const id of ['COT-0158','MAI-0289','PEA-0438']){set(id,'Scientific_Name','');set(id,'Category','');addNote(id,'Variegation can have multiple causes; genetic or physiological identity requires evidence');}
set('POT-0547','Scientific_Name','');addNote('POT-0547','The former value Physiological was not a scientific name; identify the cause before assigning N/A');
for(const id of ['CIT-0102','MAN-0304']){set(id,'Category','');addNote(id,'Cephaleuros is a green alga; the fixed category list has no accurate option.');}
const versions=['batch_a.json','batch_b.json','batch_c.json','batch_d.json','batch_e.json','batch_f.json','batch_g.json','batch_h.json','batch_i.json','okra.json'];
let drafts={};for(const f of versions){try{const data=JSON.parse(await fs.readFile(`${dir}/${f}`,'utf8'));Object.assign(drafts,data);console.log(f,Object.keys(data).length)}catch(e){if(e.code!=='ENOENT')throw e;}}
const previous=JSON.parse(await fs.readFile(`${dir}/manual_drafts.json`,'utf8'));
for(const [id,template,hindiCrop] of [['CUC-0184','BIT-0059','खीरे'],['MEL-0342','BIT-0059','खरबूजे'],['CUC-0185','BIT-0060','खीरे'],['MEL-0344','BIT-0060','खरबूजे'],['CUC-0192','BIT-0064','खीरे'],['MEL-0350','BIT-0064','खरबूजे']]){
 const item={...previous[template]};
 for(const key of ['Hindi_Name','Hindi_Symptoms','Hindi_Treatment'])if(item[key])item[key]=item[key].replaceAll('करेले',hindiCrop).replaceAll('करेला',hindiCrop);
 item.Review_Notes='Evidence is for cucurbits as a group; verify diagnosis and crop-specific applicability.';
 drafts[id]=item;
}
drafts['COT-0161']={Category:'Physiological',Scientific_Name:'N/A',Cause:'Sudden waterlogging or soil saturation after dry conditions; other causes need assessment.',Symptoms:'Leaves can suddenly droop from the top after water accumulates around the roots. Leaves may fall within days while bolls remain attached.',Lookalike_Disease:'Fusarium wilt',How_To_Distinguish:'Parawilt can develop very rapidly after waterlogging, while Fusarium wilt can show vascular discoloration. Similar symptoms require local diagnosis.',Rainfall:'Sudden heavy rain or irrigation followed by waterlogging is described; an amount is not established.',Nonchemical_Management:'Improve drainage and choose locally recommended tolerant varieties.',Source_Link:'https://www.cicr.org.in/wp-content/uploads/Diseases-and-Disorders-of-Cotton.pdf',Hindi_Name:'कपास का अचानक मुरझाना (पैरा विल्ट)',Hindi_Symptoms:'जड़ों के आसपास पानी भरने के बाद ऊपर से पत्तियाँ अचानक लटक सकती हैं। कुछ दिनों में पत्तियाँ गिर सकती हैं जबकि टिंडे पौधे पर लगे रहते हैं।',Hindi_Treatment:'जल निकासी बेहतर रखें और स्थानीय सलाह से सहनशील किस्म चुनें।'};
let count=0;
for(const [id,fields] of Object.entries(drafts)){
 if(pos[id]===undefined)throw Error(`Unknown record ${id}`);
 for(const [key,value] of Object.entries(fields)){
  if(key==='Review_Notes'){addNote(id,String(value));continue;}
  if(key==='Season' && !['Kharif','Rabi','Zaid'].includes(value)){addNote(id,`Season context requires local classification: ${value}`);continue;}
  const field=key==='Humidity'?'Relative_Humidity':key;
  if(!(field in col) || value===null || value==='')continue;
  if(field==='Category' && !['Fungal','Bacterial','Viral','Phytoplasma','Nematode','Insect','Mite','Nutrient','Physiological'].includes(value)){addNote(id,`Category conflict: ${value}`);continue;}
  const prior=get(id,field);
  if(field==='Source_Link' && prior && !String(prior).includes(String(value))) {set(id,field,`${prior} | ${value}`);continue;}
  if(prior && field==='Scientific_Name' && String(prior)!==String(value)){
   if(id==='SUG-0650'){set(id,field,'Ceratovacuna lanigera');addNote(id,'Original Eriosoma lanigerum is apple woolly aphid; sugarcane woolly aphid identity still requires field confirmation.');}
   else addNote(id,`Source suggests ${value}; reconcile with the existing name`);
   continue;
  }
  if(prior && field==='Category' && String(prior)!==String(value)){addNote(id,`Source suggests category ${value}; reconcile before release`);continue;}
  if(!prior)set(id,field,value);
 }
 addNote(id,'Source-backed working draft; complete missing fields and independent review before release');
 if(get(id,'Hindi_Name'))addNote(id,'Hindi is a draft; native-speaker review and sign-off outstanding');
 count++;
}
for(let i=1;i<grid.length;i++){
 const id=grid[i][0], cat=get(id,'Category'), sci=get(id,'Scientific_Name');
 let n=get(id,'Review_Notes');
 if(cat)n=n.replace(/; Category unresolved/g,'');
 if(sci)n=n.replace(/; Scientific name missing/g,'');
 set(id,'Review_Notes',n);
 const row=i+1;
 const required=['A','B','C','E','F','H','I','J','K','L','M','N','O','P','W','X','Y','Z','AA','AC'].map(c=>`${c}${row}<>""`).join(',');
 const chemistry=`IF(Q${row}="",AND(R${row}="",S${row}="",T${row}="",U${row}="",V${row}=""),AND(R${row}<>"",S${row}<>"",T${row}<>"",U${row}<>"",V${row}<>""))`;
 const cause=`IF(OR(F${row}="Nutrient",F${row}="Physiological"),G${row}<>"",TRUE)`;
 const virus=`IF(OR(F${row}="Viral",F${row}="Phytoplasma"),LEFT(P${row},7)="No cure",TRUE)`;
 sheet.getCell(i,col.Status).formulas=[[`=IF(AND(${required},ISNUMBER(AB${row}),ISNUMBER(AD${row}),${chemistry},${cause},${virus}),"DRAFT - fields filled; review needed","DRAFT - incomplete")`]];
}
const log=wb.worksheets.getItem('Read me & changelog');
const images=wb.worksheets.getItem('Images');
const imageRows=[
 ['POT-0530','https://agritech.tnau.ac.in/crop_protection/images/potato_diseases/2.earlyblight1.jpg','Angular leaf spot','https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_potato_2.html; reuse rights unconfirmed'],
 ['POT-0530','https://agritech.tnau.ac.in/crop_protection/images/potato_diseases/2.earlyblight2.jpg','Concentric rings','https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_potato_2.html; reuse rights unconfirmed'],
 ...['1.1.lateblight_1.jpg','1.2.lateblight_2.jpg','1.3.lateblight_3.jpg','1.4.lateblight4.jpg'].map((f,i)=>['POT-0538',`https://agritech.tnau.ac.in/crop_protection/images/potato_diseases/${f}`,['Water-soaked spots','Black spot','White growth','Rusty-brown tuber'][i],'https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_potato_1.html; reuse rights unconfirmed']),
 ...['6.potatoscab2.jpg','6.potatoscab1.jpg','6.potatoscab3.jpg','6.potatoscab4.jpg'].map((f,i)=>['POT-0541',`https://agritech.tnau.ac.in/crop_protection/images/potato_ph_diseasess/${f}`,['Tuber lesions','Corky lesions','Pitted scab','Cross-section'][i],'https://agritech.tnau.ac.in/crop_protection/potato_phdiseases_5.html; reuse rights unconfirmed']),
 ...['grey%20mildew1.jpg','grey%20mildew2.jpg'].map(f=>['COT-0150',`https://agritech.tnau.ac.in/crop_protection/cotton_disease_images/${f}`,'Grey powdery growth','https://agritech.tnau.ac.in/crop_protection/cotton_diseases/cotton_d4.html; reuse rights unconfirmed']),
 ...['crop_prot_crop%20diseases_fruits_grapes_clip_image002.jpg','crop_prot_crop%20diseases_fruits_grapes_clip_image004.jpg'].map(f=>['GRA-0254',`https://agritech.tnau.ac.in/crop_protection/${f}`,'Infected grape leaf','https://agritech.tnau.ac.in/crop_protection/grapes_diseases_1.html; reuse rights unconfirmed']),
 ...['3.1.jpg','3.2.jpg'].map((f,i)=>['ONI-0396',`https://agritech.tnau.ac.in/crop_protection/images/onion_diseases/${f}`,['Downy growth on leaves','Downy growth on leaf'][i],'https://agritech.tnau.ac.in/crop_protection/onion_diseases_2.html; reuse rights unconfirmed']),
 ...['2.1.jpg','2.2.jpg'].map((f,i)=>['SUG-0640',`https://agritech.tnau.ac.in/crop_protection/images/sugarcane_diseases/${f}`,['Smut whip','Small narrow leaves'][i],'https://agritech.tnau.ac.in/crop_protection/sugarcane_diseases/sugarcane_d2.html; reuse rights unconfirmed'])
];
images.getRange(`A2:D${imageRows.length+1}`).values=imageRows;
log.getRange('A1').values=[['Disease intelligence — research draft v2.2']];
log.getRange('A24:B27').values=[['2026-11-01 — v2.2',`Added or extended ${count} source-backed drafts across fruit, vegetable, pulse, cereal and fibre crops; made further provisional category corrections.`],['Source interpretation','Crop-group sources are marked for crop-specific confirmation. Numerical conditions are included only when reported by a cited source and are not universal thresholds.'],['Release status','All records remain draft. Status checks required fields but cannot check their scientific accuracy, reviewer qualifications or native fluency. Independent release review remains mandatory.'],['Images',`${imageRows.length} source-page image links were added for seven crop problems. Links are not reuse permissions; rights must be checked before copying or publishing.`]];
log.getRange('A24:B27').format.wrapText=true;log.getRange('A24:B27').format.rowHeight=46;
const testId='APP-0007';
const inputKeys=['Scientific_Name','Symptoms','Lookalike_Disease','How_To_Distinguish','Temperature_C','Relative_Humidity','Rainfall','Crop_Stage','Season','Nonchemical_Management','Source_Link','Hindi_Name','Hindi_Symptoms','Hindi_Treatment','Hindi_Reviewed_By','Hindi_Review_Date','Verified_By','Last_Verified_Date','Chemical_Product_And_Formulation'];
const originals=Object.fromEntries(inputKeys.map(k=>[k,get(testId,k)]));
for(const k of inputKeys.slice(0,-1))set(testId,k,k==='Hindi_Review_Date'||k==='Last_Verified_Date'?45000:k==='Season'?'Rabi':'test');
set(testId,'Symptoms','');wb.recalculate();console.log('gate missing required field',get(testId,'Status'));
set(testId,'Symptoms','test');wb.recalculate();console.log('gate with all inputs',get(testId,'Status'));
set(testId,'Chemical_Product_And_Formulation','test');wb.recalculate();console.log('gate incomplete chemical record',get(testId,'Status'));
for(const [k,v] of Object.entries(originals))set(testId,k,v);
wb.recalculate();
console.log('Integrated drafts',count);
console.log((await wb.inspect({kind:'table',range:'Draft queue!A355:J361',include:'values,formulas',tableMaxRows:7,tableMaxCols:10})).ndjson);
for(const [s,r] of [['Draft queue','A1:G12'],['Read me & changelog','A23:B26']]){try{const b=await wb.render({sheetName:s,range:r,scale:1,format:'png'});await fs.writeFile(`${dir}/v22_${s.replaceAll(' ','_')}.png`,new Uint8Array(await b.arrayBuffer()));}catch(e){console.log('Render',e.message)}}
const out=await SpreadsheetFile.exportXlsx(wb);await out.save(`${base}/outputs/disease_v2/Disease_Intelligence_v2.2_RESEARCH_DRAFT.xlsx`);
console.log('Exported');
