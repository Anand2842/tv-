import fs from 'node:fs/promises';
import {FileBlob,SpreadsheetFile} from '@oai/artifact-tool';
const base='/Users/anand/Documents/New project';
const root=`${base}/tmp/disease_v2`;
const rows=JSON.parse(await fs.readFile(`${root}/data.json`,'utf8'));
const tax=JSON.parse(await fs.readFile(`${root}/taxonomy.json`,'utf8'));
const extraTax=JSON.parse(await fs.readFile(`${root}/taxonomy_extra.json`,'utf8'));
const manual=JSON.parse(await fs.readFile(`${root}/manual_drafts.json`,'utf8'));
const tomato=JSON.parse(await fs.readFile(`${base}/outputs/disease_v2/research/tomato_drafts.json`,'utf8')).rows;
const hindi=JSON.parse(await fs.readFile(`${base}/outputs/disease_v2/research/tomato_hindi_drafts.json`,'utf8'));
const extensions=Object.assign({},...await Promise.all(['rice.json','cotton.json','eggplant.json','pepper.json'].map(async f=>JSON.parse(await fs.readFile(`${root}/${f}`,'utf8')))));
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(`${base}/outputs/disease_v2/Disease_Intelligence_v2_DRAFT.xlsx`));
const sh=wb.worksheets.getItem('Draft queue');
const header=sh.getRange('A1:AG1').values[0];
const col=Object.fromEntries(header.map((h,i)=>[h,i]));
const pos=Object.fromEntries(rows.map((r,i)=>[r.id,i+1]));
const valid=new Set(['Fungal','Bacterial','Viral','Phytoplasma','Nematode','Insect','Mite']);
let filled=0, corrected=0, conflicts=0;
function set(id,field,value) {if(value!==undefined && value!==null) sh.getCell(pos[id],col[field]).values=[[value]];}
function get(id,field) {return sh.getCell(pos[id],col[field]).values[0][0] ?? '';}
function note(id,s){let v=get(id,'Review_Notes');if(!v.includes(s))set(id,'Review_Notes',v+'; '+s);}
for(const r of rows){
 const genusOrFamily=r.scientific.replace(/\s+spp?\.$/,'');
 const t=tax[r.scientific] || extraTax[genusOrFamily];
 if(!t || t.status!=='exact name match') continue;
 if(valid.has(t.category)){
   if(!r.category){ set(r.id,'Category',t.category);filled++; }
   else if(r.category!==t.category){ set(r.id,'Category',t.category);corrected++; }
 }else if(t.category.startsWith('Oomycete') && r.category){set(r.id,'Category','');conflicts++;}
 note(r.id,`Taxonomy matches supplied name or its genus/family only; crop association and pest status unverified: ${t.url}`);
}
const phys=['TOM-0671','TOM-0678','TOM-0681','TOM-0684','TOM-0706','TOM-0709','TOM-0712','PEP-0455','MEL-0339'];
for(const id of phys){set(id,'Category','Physiological');set(id,'Scientific_Name','N/A');note(id,'Physiological classification provisional; verify diagnosis and other possible causes');}
for(const id of ['POT-0548']){set(id,'Category','Insect');note(id,'Family Aleyrodidae identifies whiteflies; verify species and host association');}
set('TOM-0689','Category','Viral');
set('EGG-0219','Category','Phytoplasma');set('EGG-0219','Scientific_Name','Phytoplasma; species unconfirmed');
set('RIC-0552','Category','Bacterial');
note('EGG-0219','Little leaf is a phytoplasma disease; some older TNAU pages incorrectly call it viral. Confirm organism: https://www.agritech.tnau.ac.in/pdf/Phytoplasmas_%20Plant%20Pathogenic%20Bacteria%20-%20II_%20Tran_240131_092344.pdf');
for(const id of ['EGG-0202','EGG-0203','EGG-0221','COT-0139','COT-0159','COT-0169','PEP-0459']) {set(id,'Category','Insect');note(id,'Insect category provisional; verify organism and crop association');}
set('TOM-0699','Scientific_Name','');note('TOM-0699','Blumeria graminis is associated with cereal powdery mildew; source name removed pending tomato pathogen identification');
set('TOM-0707','Category','');set('TOM-0707','Scientific_Name','Phytophthora infestans');
note('TOM-0707','Oomycete: correct category is absent from the controlled list');
note('TOM-0675','Bacterial spot and bacterial speck are distinct conditions; separate after identity is resolved and allocate new IDs without reuse');
note('TOM-0689','Possible overlap with TOM-0711; do not merge without pathogen verification');
note('TOM-0711','Possible overlap with TOM-0689; do not merge without pathogen verification');
note('BIT-0061','Multiple Hadda beetle species affect bitter gourd; species assignment requires confirmation');
note('POT-0547','Discoloration has multiple causes; physiological source identity requires diagnosis');set('POT-0547','Category','');
note('MAN-0329','Weaver ants can be beneficial; verify whether this entry represents a pest at all');
let syn=get('TOM-0682','Synonyms'); set('TOM-0682','Synonyms',syn.split(',').map(s=>s.trim()).filter(s=>!s.toLowerCase().includes('panama')).join(', '));
manual['TOM-0707']={Symptoms:'Water-soaked black lesions expand on leaves and stems; white growth can appear on leaves, and fruit develops dark brown lesions.',Lookalike_Disease:'Early blight',How_To_Distinguish:'Late blight lesions are water-soaked and may show white growth; early blight often produces dry spots with concentric rings.',Temperature_C:'18–22°C optimum for sporulation, as reported by TNAU.',Rainfall:'Extended wet conditions from rain and fog favour disease; rainfall amount not established.',Nonchemical_Management:'Use good drainage and crop rotation with non-host crops, following local advice.',Source_Link:'https://agritech.tnau.ac.in/crop_protection/tomato_diseases_8.html | https://agritech.tnau.ac.in/pdf/9.pdf',Hindi_Name:'टमाटर का पछेता झुलसा',Hindi_Symptoms:'पत्तियों और तनों पर पानी से भीगे काले धब्बे बढ़ते हैं। पत्तियों पर सफेद बढ़वार दिख सकती है और फल पर गहरे भूरे धब्बे बनते हैं।',Hindi_Treatment:'पानी की अच्छी निकासी रखें और स्थानीय सलाह के अनुसार फसल चक्र अपनाएँ।'};
for(const [id,fields] of Object.entries({...tomato,...manual,...extensions})){
 for(const [field,value] of Object.entries(fields)){
  if(!(field in col) || field==='Review_Notes' || field==='Season')continue;
  if(typeof value==='string' && value.startsWith('Not specified'))continue;
  set(id,field,value);
 }
 note(id,'Source-backed working draft; missing required conditions and independent review remain');
 if(fields.Review_Notes) note(id,fields.Review_Notes);
}
for(const [id,fields] of Object.entries(hindi)) for(const [field,value] of Object.entries(fields))set(id,field,value);
for(const id of new Set([...Object.keys(manual),...Object.keys(hindi),...Object.keys(extensions)])) if(get(id,'Hindi_Name')) note(id,'Hindi translation is a draft; native-speaker review and sign-off are outstanding');
const log=wb.worksheets.getItem('Read me & changelog');
log.getRange('A1').values=[['Disease intelligence — research draft v2.1']];
log.getRange('A20:B23').values=[
 ['2026-11-01 — v2.1','Added source-backed research drafts for selected potato, tomato, bitter gourd, rice, cotton, eggplant and pepper records, including provisional Hindi translations.'],
 ['2026-11-01 — v2.1',`Compared supplied scientific names or genus/family with ENA taxonomy. Filled ${filled} empty categories and corrected ${corrected} conflicts provisionally; taxonomy does not verify host association, causal identity or pest status.`],
 ['Taxonomy source','https://www.ebi.ac.uk/ena/browser/taxonomy. The row review note links to the matched taxon. Missing or ambiguous taxonomy matches were not filled.'],
 ['Release status','All rows remain DRAFT. Independent agricultural verification, native Hindi sign-off and unsupported required weather and other fields remain outstanding.']
];
log.getRange('A20:B23').format.wrapText=true;
log.getRange('A20:B23').format.rowHeight=46;
wb.recalculate();
console.log('taxonomy',JSON.stringify({filled,corrected,conflicts}));
console.log((await wb.inspect({kind:'table',range:'Draft queue!A59:J62',include:'values,formulas',tableMaxRows:4,tableMaxCols:10})).ndjson);
for(const [sheet,range] of [['Draft queue','A1:G12'],['Read me & changelog','A19:B23']]){
 try{let b=await wb.render({sheetName:sheet,range,scale:1,format:'png'});await fs.writeFile(`${root}/v21_${sheet.replaceAll(' ','_')}.png`,new Uint8Array(await b.arrayBuffer()));}catch(e){console.log('render warning',sheet,e.message);}
}
const output=await SpreadsheetFile.exportXlsx(wb);await output.save(`${base}/outputs/disease_v2/Disease_Intelligence_v2.1_RESEARCH_DRAFT.xlsx`);
console.log('Exported');
