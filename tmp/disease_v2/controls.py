import os, sys, zipfile
from xml.etree import ElementTree as ET

path=sys.argv[1]
ns='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
q=lambda n:'{%s}%s'%(ns,n)
with zipfile.ZipFile(path) as z:
    contents={x.filename:z.read(x.filename) for x in z.infolist()}
book=ET.fromstring(contents['xl/workbook.xml'])
book.insert(0,ET.Element(q('workbookProtection'),{'lockStructure':'1'}))
book.append(ET.Element(q('calcPr'),{'calcMode':'auto','fullCalcOnLoad':'1','forceFullCalc':'1'}))
contents['xl/workbook.xml']=ET.tostring(book,encoding='utf-8',xml_declaration=True)
sheet=ET.fromstring(contents['xl/worksheets/sheet1.xml'])
dvs=sheet.find(q('dataValidations'))
for dv in dvs:
    dv.set('showErrorMessage','1')
    dv.set('errorStyle','stop')
    dv.set('errorTitle','Choose a permitted value')
    dv.set('error','Use a value from the dropdown.')
    if dv.get('sqref')=='B2:B1001':
        dv.find(q('formula1')).text='INDIRECT("Lists!$A$2:$A$79")'
dv=ET.SubElement(dvs,q('dataValidation'),{'type':'custom','allowBlank':'1','showErrorMessage':'1','errorStyle':'stop','errorTitle':'Invalid or duplicate ID','error':'Use a unique ID such as TOM-0001. IDs cannot be reused.','sqref':'A2:A1001'})
ET.SubElement(dv,q('formula1')).text='AND(LEN(A2)=8,MID(A2,4,1)="-",IFERROR(AND(CODE(LEFT(A2,1))>=65,CODE(LEFT(A2,1))<=90,CODE(MID(A2,2,1))>=65,CODE(MID(A2,2,1))<=90,CODE(MID(A2,3,1))>=65,CODE(MID(A2,3,1))<=90,ISNUMBER(--RIGHT(A2,4))),FALSE),COUNTIF($A$2:$A$1001,A2)=1)'
dvs.set('count',str(len(dvs)))
contents['xl/worksheets/sheet1.xml']=ET.tostring(sheet,encoding='utf-8',xml_declaration=True)
tmp=path+'.tmp'
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
    for name, data in contents.items(): z.writestr(name,data)
os.replace(tmp,path)
