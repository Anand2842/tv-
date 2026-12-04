import sys,zipfile,os,xml.etree.ElementTree as E
path=sys.argv[1]
n='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
r='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
p='http://schemas.openxmlformats.org/package/2006/relationships'
q=lambda name:'{%s}%s'%(n,name)
with zipfile.ZipFile(path) as z: content={i.filename:z.read(i.filename) for i in z.infolist()}
sheet=E.fromstring(content['xl/worksheets/sheet2.xml']); sheet.insert(list(sheet).index(sheet.find(q('pageMargins'))),E.Element(q('autoFilter'),{'ref':'A1:M775'})); content['xl/worksheets/sheet2.xml']=E.tostring(sheet,encoding='utf-8',xml_declaration=True)
sheet=E.fromstring(content['xl/worksheets/sheet3.xml']); hyperlinks=E.Element(q('hyperlinks')); rels=E.Element('{%s}Relationships'%p)
urls=['https://agritech.tnau.ac.in/crop_protection/images/potato_ph_diseasess/6.potatoscab2.jpg','https://agritech.tnau.ac.in/crop_protection/images/potato_ph_diseasess/6.potatoscab1.jpg','https://agritech.tnau.ac.in/crop_protection/images/potato_ph_diseasess/6.potatoscab4.jpg']
for i,url in enumerate(urls,2):
    for col,target in [('B',url),('C','https://agritech.tnau.ac.in/crop_protection/potato_phdiseases_5.html')]:
        rid='rId%s%s'%(col,i)
        E.SubElement(hyperlinks,q('hyperlink'),{'ref':col+str(i),'{%s}id'%r:rid})
        E.SubElement(rels,'{%s}Relationship'%p,{'Id':rid,'Type':r+'/hyperlink','Target':target,'TargetMode':'External'})
sheet.insert(list(sheet).index(sheet.find(q('pageMargins'))),hyperlinks)
content['xl/worksheets/sheet3.xml']=E.tostring(sheet,encoding='utf-8',xml_declaration=True)
content['xl/worksheets/_rels/sheet3.xml.rels']=E.tostring(rels,encoding='utf-8',xml_declaration=True)
tmp=path+'.tmp'
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
    for name,value in content.items(): z.writestr(name,value)
os.replace(tmp,path)
