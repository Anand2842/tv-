import fs from 'node:fs/promises';
import {Workbook, SpreadsheetFile} from '@oai/artifact-tool';
const dir='/Users/anand/Documents/New project';
const data=JSON.parse(await fs.readFile(`${dir}/tmp/disease_v2/data.json`,'utf8'));
const wb=Workbook.create();
const draft=wb.worksheets.add('Draft queue');
const images=wb.worksheets.add('Images');
const lists=wb.worksheets.add('Lists');
const registry=wb.worksheets.add('ID register');
const log=wb.worksheets.add('Read me & changelog');
const headers=['Disease_ID','Crop','Disease_Name','Synonyms','Scientific_Name','Category','Cause','Symptoms','Lookalike_Disease','How_To_Distinguish','Temperature_C','Relative_Humidity','Rainfall','Crop_Stage','Season','Nonchemical_Management','Chemical_Product_And_Formulation','Approved_Use_Source','Restriction_Status_Source','Product_Dose','Preharvest_Interval','Maximum_Sprays','Source_Link','Hindi_Name','Hindi_Symptoms','Hindi_Treatment','Hindi_Reviewed_By','Hindi_Review_Date','Verified_By','Last_Verified_Date','Review_Notes','Image_Count','Status'];
const categories=['Fungal','Bacterial','Viral','Phytoplasma','Nematode','Insect','Mite','Nutrient','Physiological'];
const crops=[...new Set(data.map(d=>d.crop))].sort();
const matrix=data.map(d=>[d.id,d.crop,d.name,d.synonyms,d.scientific,d.category,d.cause,'','','','','','','','','','','','','','','','','','','','','','','',d.issues,null,'Draft']);
draft.getRange('A1:AG1').values=[headers];
draft.getRange(`A2:AG${data.length+1}`).values=matrix;
for(let i=0;i<data.length;i++) draft.getRange(`AF${i+2}`).formulas=[[`=COUNTIFS(Images!$A$2:$A$1001,A${i+2},Images!$B$2:$B$1001,"<>")`]];
draft.tables.add(`A1:AG${data.length+1}`,true,'DraftQueue');
draft.freezePanes.freezeRows(1);
draft.showGridLines=false;
draft.getRange('A:AG').format.columnWidth=20;
draft.getRange('C:E').format.columnWidth=29;
draft.getRange('H:J').format.columnWidth=31;
draft.getRange('P:AC').format.columnWidth=25;
draft.getRange('AE:AE').format.columnWidth=58;
draft.getRange('A1:AG1').format={fill:'#183D3B',font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},wrapText:true,rowHeight:42};
draft.getRange(`A2:AG${data.length+1}`).format.font={name:'Arial',size:10};
draft.getRange('AB:AB').setNumberFormat('yyyy-mm-dd');
draft.getRange('AD:AD').setNumberFormat('yyyy-mm-dd');
const alert={style:'stop',title:'Choose a listed value',message:'Select a value from the dropdown; leave unresolved values blank for review.'};
draft.getRange('F2:F2000').dataValidation={rule:{type:'list',values:categories},errorAlert:alert};
draft.getRange('O2:O2000').dataValidation={rule:{type:'list',values:['Kharif','Rabi','Zaid']},errorAlert:alert};
draft.getRange('B2:B2000').dataValidation={rule:{type:'list',formula1:`INDIRECT("Lists!$A$2:$A$${crops.length+1}")`},errorAlert:alert};
images.getRange('A1:D1').values=[['Disease_ID','Image_Link','Image_Description','Rights_Or_Source']];
images.getRange('A1:D1').format={fill:'#183D3B',font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},rowHeight:27};
images.getRange('A:A').format.columnWidth=18;
images.getRange('B:B').format.columnWidth=48;
images.getRange('C:D').format.columnWidth=36;
images.freezePanes.freezeRows(1); images.showGridLines=false;
lists.getRange('A1:B1').values=[['Approved crop labels','Allowed categories']];
lists.getRange(`A2:A${crops.length+1}`).values=crops.map(x=>[x]);
lists.getRange('B2:B10').values=categories.map(x=>[x]);
lists.getRange('D1').values=[['The fixed category list does not cover algae, molluscs or oomycetes. Leave Category blank and resolve the vocabulary with a subject expert.']];
lists.getRange('A1:B1').format={fill:'#183D3B',font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'}};
lists.getRange('A:B').format.columnWidth=25; lists.getRange('D:D').format.columnWidth=100; lists.showGridLines=false;
registry.getRange('A1:D1').values=[['Disease_ID','Original_ID','CSV_Row','Crop_and_Disease']];
registry.getRange(`A2:D${data.length+1}`).values=data.map(d=>[d.id,d.old_id,d.source_line,`${d.crop}: ${d.name}`]);
registry.getRange('A1:D1').format={fill:'#183D3B',font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'}};
registry.getRange('A:C').format.columnWidth=18; registry.getRange('D:D').format.columnWidth=65;
registry.tables.add(`A1:D${data.length+1}`,true,'IdRegister'); registry.freezePanes.freezeRows(1); registry.showGridLines=false;
const notes=[
 ['Disease intelligence — rebuild v2.0',''],
 ['Status','DRAFT QUEUE ONLY. No record is verified or cleared for use; no treatment advice is supplied.'],
 ['Input','One CSV, 774 source records. It contained no workbook sheets or cover page to remove.'],
 ['Release rule','A qualified reviewer must validate every required field and source for the specific crop and problem. Keep incomplete rows out of any released dataset.'],
 ['Required row fields','Identity, category, scientific name or N/A, cause when relevant, distinctive symptoms, lookalike and distinguishing feature, temperature, humidity, rainfall, crop stage, season, source, Hindi translation and native-speaker sign-off, verifier and verification date.'],
 ['Chemical fields','Optional. If populated, require current CIB&RC crop/pest approval, banned/restricted status, product formulation and dose, preharvest interval and maximum sprays; remove product if any requirement is missing.'],
 ['Viral and phytoplasma','Management must begin with No cure and cover vector control, removal and resistant varieties; do not list a fungicide as a cure.'],
 ['Quality control','Dropdowns assist entry but cannot establish scientific correctness or prevent copying draft rows. Qualified review and an independent release check remain mandatory.'],
 ['Missing vocabulary','Algae, molluscs and oomycetes do not fit the requested category list. These records have blank categories and need a vocabulary decision.'],
 ['Scientific names','Existing names are unverified. Unknown names are blank; N/A is used for nutrient and physiological problems only.'],
 ['ID policy','New IDs use a crop prefix and a unique sequence. Preserve the ID register permanently; never reuse retired IDs. CSV_Row identifies the physical source line.'],
 ['Images','Add one row per image in Images, keyed by Disease_ID, with a link. Image_Count counts linked entries in rows 2–1001; extend each formula when the register grows beyond row 1001. Zero means no image links have been entered, not that none exist.'],
 ['2026-11-01 — v2.0','Kept six source identity fields; discarded all original symptoms, treatments, doses, intervals, product links, costs, generic Hindi, confidence and evidence claims.'],
 ['2026-11-01 — v2.0','Standardized crop capitalization; repaired eight Bitter Gourd splits; replaced IDs; corrected obvious leaf-miner, mite, bollworm, potato scab and coconut root wilt categories; split nutritional and physiological entries. All classifications remain unverified.'],
 ['2026-11-01 — v2.0','Added blank rebuild fields, controlled crop/category/season lists, image register, ID register and draft-only status.'],
 ['Reference — potato scab','https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_potato_5.html'],
 ['Reference — coconut root wilt','https://agritech.tnau.ac.in/crop_protection/coconut_diseases_5.html'],
 ['Reference — leaf miner','https://agritech.tnau.ac.in/crop_protection/groundnut/Crop-production-entomology-2.html'],
 ['Reference — oomycetes','https://extension.psu.edu/downy-mildew']
];
log.getRange(`A1:B${notes.length}`).values=notes;
log.getRange('A:A').format.columnWidth=28; log.getRange('B:B').format.columnWidth=115;
log.getRange(`A1:B${notes.length}`).format.font={name:'Arial',size:10};
log.getRange('A1:B1').format={fill:'#183D3B',font:{name:'Arial',size:14,bold:true,color:'#FFFFFF'},rowHeight:30};
log.getRange(`A2:B${notes.length}`).format.wrapText=true;
log.getRange(`A2:B${notes.length}`).format.rowHeight=32;
log.getRange('B4:B8').format.rowHeight=48;
log.showGridLines=false;
images.getRange('A2:B2').values=[[data[0].id,'https://example.invalid/image']];
wb.recalculate();
console.log('Image count test with link:', draft.getRange('AF2').values);
images.getRange('B2').clear({applyTo:'contents'});
wb.recalculate();
console.log('Image count test without link:', draft.getRange('AF2').values);
images.getRange('A2').clear({applyTo:'contents'});
wb.recalculate();
console.log((await wb.inspect({kind:'table',range:'Draft queue!A1:G5',include:'values,formulas',tableMaxRows:5,tableMaxCols:7})).ndjson);
for(const [sheet,range] of [['Draft queue','A1:G12'],['Images','A1:D8'],['Lists','A1:D12'],['ID register','A1:D12'],['Read me & changelog','A1:B12']]){
  try { const pic=await wb.render({sheetName:sheet,range,scale:1,format:'png'}); await fs.writeFile(`${dir}/tmp/disease_v2/${sheet.replaceAll(' ','_').replaceAll('&','and')}.png`,new Uint8Array(await pic.arrayBuffer())); }
  catch(e){ console.log('Render warning',sheet,e.message); }
}
const out=await SpreadsheetFile.exportXlsx(wb);
await out.save(`${dir}/outputs/disease_v2/Disease_Intelligence_v2_DRAFT.xlsx`);
console.log('Exported');
