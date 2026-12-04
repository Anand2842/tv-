import fs from 'node:fs/promises';
import {Workbook, SpreadsheetFile} from '@oai/artifact-tool';
const base='/Users/anand/Documents/New project';
const data=JSON.parse(await fs.readFile(base+'/tmp/rebuild/merged.json','utf8'));
const out=base+'/outputs/rebuild';
const w=Workbook.create();
const g=w.worksheets.add('START HERE');
const q=w.worksheets.add('Review queue');
const images=w.worksheets.add('Image links');
const d=w.worksheets.add('Scab draft');
for(const s of [g,q,images,d]){s.showGridLines=false;s.getRange('A:U').format.font.name='Arial';}
function header(range){range.format={fill:'#195646',font:{name:'Arial',bold:true,color:'#FFFFFF',size:10},wrapText:true,rowHeight:35};}
g.getRange('A1:B12').values=[
 ['WORKING REVIEW • v2.0','NOT APPROVED FOR ADVISORY OR DISTRIBUTION'],
 ['What this is','A review ledger for the supplied 774 source records. It is not the disease master and contains no release-ready rows.'],
 ['Current status','All proposed names, classifications and causes need review. No row is approved; do not publish or use as treatment advice.'],
 ['IDs and traceability','A new unique AAA-0000 ID is assigned to every source record. Source record is the data-record ordinal after the two CSV header records, not a physical line number. Original IDs may be duplicated. Never recycle allocated IDs.'],
 ['Candidate category','Values are provisional. A blank means uncertain or outside the fixed list; do not force an alga, oomycete or mollusc into an inaccurate category.'],
 ['What remains','Check crop splits, scientific names and all categories against authoritative evidence; prepare unique symptoms, differential, local conditions, season, management and sources for each row.'],
 ['Hindi review','Prepare complete translations of disease, symptoms and management; a native Hindi speaker must sign off. No native-speaker sign-off has occurred.'],
 ['Chemical controls','Legacy chemicals, doses and spray intervals were discarded. Only add a chemical after all crop/pest registration, restriction, product dose, waiting-period and maximum-spray checks are documented.'],
 ['Images','Three public image links for potato common scab are linked to POT-0541, from a disease-specific TNAU page. The source page credits outside image owners; rights and reuse permissions remain unverified. Other records have zero links, not proof that no images exist.'],
 ['Counting','The count in the review queue counts linked entries on Image links. This count does not imply final disease-identification or copyright approval.'],
 ['Scab draft','One evidence-backed potato scab example includes proposed English and Hindi text. It is incomplete and not signed off; local seasonal and numerical humidity/rainfall evidence is still required.'],
 ['Release gate','Only independently reviewed, fully compliant and signed-off entries may be copied into the separate release master. The Excel dropdown and ID controls in that template are not a substitute for human review.']
];
g.getRange('A:A').format.columnWidth=28;g.getRange('B:B').format.columnWidth=105;
header(g.getRange('A1:B1'));g.getRange('A2:A12').format.font.bold=true;g.getRange('A2:B12').format.wrapText=true;g.getRange('A2:B12').format.rowHeight=43;

const cols=['Disease_ID','Source_Record','Original_ID','Crop_candidate','Disease_Name_candidate','Synonyms_candidate','Scientific_Name_candidate','Category_candidate','Cause_candidate','Identification_source_only','Review_notes','Image_Count','Release_Status'];
q.getRange('A1:M1').values=[cols];header(q.getRange('A1:M1'));
q.getRange('A:M').format.columnWidth=21;q.getRange('E:G').format.columnWidth=29;q.getRange('J:J').format.columnWidth=38;q.getRange('K:K').format.columnWidth=55;q.getRange('M:M').format.columnWidth=24;
const queue=data.map(x=>[x.id,x.record,x.original_id,x.crop,x.name,x.synonyms,x.scientific,x.category,x.cause,x.source,x.notes,null,'NOT APPROVED']);
q.getRange('A2:M775').values=queue;
q.getRange('L2:L775').formulas=data.map((_,i)=>[`=COUNTIF('Image links'!$A$2:$A$1001,A${i+2})`]);
q.freezePanes.freezeRows(1);

images.getRange('A1:F1').values=[['Disease_ID','Image_URL','Source_page','Image_description','Rights_status','Link_review']];header(images.getRange('A1:F1'));
images.getRange('A2:F4').values=[
 ['POT-0541','https://agritech.tnau.ac.in/crop_protection/images/potato_ph_diseasess/6.potatoscab2.jpg','https://agritech.tnau.ac.in/crop_protection/potato_phdiseases_5.html','Potato scab; lesions on potato','Reuse permission not verified','Page associates image with scab'],
 ['POT-0541','https://agritech.tnau.ac.in/crop_protection/images/potato_ph_diseasess/6.potatoscab1.jpg','https://agritech.tnau.ac.in/crop_protection/potato_phdiseases_5.html','Potato scab; corky lesions','Reuse permission not verified','Page associates image with scab'],
 ['POT-0541','https://agritech.tnau.ac.in/crop_protection/images/potato_ph_diseasess/6.potatoscab4.jpg','https://agritech.tnau.ac.in/crop_protection/potato_phdiseases_5.html','Potato scab; section of infected tuber','Reuse permission not verified','Page associates image with scab']
];
images.getRange('A:F').format.columnWidth=29;images.getRange('B:C').format.columnWidth=65;images.freezePanes.freezeRows(1);

d.getRange('A1:B19').values=[
 ['POT-0541 • POTATO COMMON SCAB','DRAFT ONLY — NOT RELEASED'],
 ['Identity','Potato common scab; bacterial disease caused by Streptomyces species.'],
 ['Distinctive symptoms','Rough, corky patches or raised scabs on tubers; lesions may be pitted and surrounded by hard corky tissue.'],
 ['Lookalike','Powdery scab: raised lesions can break open to expose brown powdery material, often with ragged skin at the edge. Appearance alone can overlap; microscopy can confirm powdery scab.'],
 ['Temperature','Soil temperature 20–30 °C is reported as favourable.'],
 ['Moisture and stage','Low soil moisture favours common scab; newly forming tubers are most susceptible. Keep soil moist at tuber initiation while avoiding waterlogging.'],
 ['Humidity and rainfall','PENDING: numeric relative humidity and rainfall evidence for the intended region. Do not infer numbers from soil moisture.'],
 ['Season','PENDING: select Kharif, Rabi or Zaid only after a region and cropping calendar are specified.'],
 ['Nonchemical management','Use disease-free seed tubers, resistant varieties where locally suitable, crop rotation, and adequate soil moisture during early tuber formation.'],
 ['Chemical recommendations','None proposed.'],
 ['Hindi name — draft','आलू की खुरंड बीमारी (कॉमन स्कैब)'],
 ['Hindi symptoms — draft','आलू के कंद की सतह पर खुरदरे, सख्त पपड़ी जैसे उभरे धब्बे बनते हैं। कुछ धब्बे गड्ढे जैसे हो सकते हैं और उनके किनारे सख्त पपड़ीदार होते हैं।'],
 ['Hindi management — draft','रोगमुक्त बीज आलू लगाएँ। जहाँ उपयुक्त हो वहाँ प्रतिरोधी किस्म चुनें और फसल चक्र अपनाएँ। कंद बनना शुरू होने पर मिट्टी में पर्याप्त नमी रखें, लेकिन पानी भरने न दें।'],
 ['Native-speaker sign-off','PENDING — no sign-off has been obtained.'],
 ['Source — ICAR','https://www.icar.gov.in/sites/default/files/2022-06/IH-November-December-2019.pdf'],
 ['Source — TNAU','https://agritech.tnau.ac.in/crop_protection/potato_phdiseases_5.html'],
 ['Differential reference','https://www.agritech.tnau.ac.in/horticulture/pdf/tech_bulletin/Guidde%20for%20Seed%20Potatos.pdf'],
 ['Source caution','Sources may contain old pesticide advice; none of it is adopted here. The differential reference is hosted by TNAU and is a UNECE publication.'],
 ['Release status','NOT APPROVED: local conditions, season, native Hindi review and full independent review remain open.']
];
d.getRange('A:A').format.columnWidth=28;d.getRange('B:B').format.columnWidth=105;header(d.getRange('A1:B1'));d.getRange('A2:A19').format.font.bold=true;d.getRange('A2:B19').format.wrapText=true;d.getRange('A2:B19').format.rowHeight=41;
w.recalculate();
console.log((await w.inspect({kind:'table',range:'Review queue!A540:M544',include:'values,formulas',tableMaxRows:5,tableMaxCols:13})).ndjson);
try{const blob=await w.render({sheetName:'START HERE',range:'A1:B12',scale:1,format:'png'});await fs.writeFile(out+'/preview.png',new Uint8Array(await blob.arrayBuffer()));}catch(e){console.log('render',e.message)}
await (await SpreadsheetFile.exportXlsx(w)).save(out+'/Disease_Intelligence_v2_REVIEW_ONLY.xlsx');
