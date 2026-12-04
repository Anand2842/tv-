from pathlib import Path
import re, html, json
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, PageBreak, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader

root=Path('/Users/anand/Documents/New project/output/rice-blast-research')
fonts=Path('/System/Library/Fonts/Supplemental')
for name,file in [('Arial','Arial.ttf'),('Arial-Bold','Arial Bold.ttf'),('Arial-Italic','Arial Italic.ttf'),('Arial-BoldItalic','Arial Bold Italic.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(fonts/file)))
pdfmetrics.registerFontFamily('Arial',normal='Arial',bold='Arial-Bold',italic='Arial-Italic',boldItalic='Arial-BoldItalic')
navy=colors.HexColor('#17374B'); teal=colors.HexColor('#087D83'); grey=colors.HexColor('#516371')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='DocTitle',fontName='Arial-Bold',fontSize=25,leading=29,textColor=navy,spaceAfter=11,keepWithNext=True))
styles.add(ParagraphStyle(name='Subtitle',fontName='Arial',fontSize=14,leading=19,textColor=teal,spaceAfter=13,keepWithNext=True))
styles.add(ParagraphStyle(name='Meta',fontName='Arial',fontSize=8.5,leading=12,textColor=grey,spaceAfter=12))
styles.add(ParagraphStyle(name='Section',fontName='Arial-Bold',fontSize=13,leading=17,textColor=navy,spaceBefore=17,spaceAfter=8,keepWithNext=True))
styles.add(ParagraphStyle(name='Text',fontName='Arial',fontSize=10,leading=14.2,spaceAfter=8,textColor=colors.HexColor('#20313D'),allowWidows=0,allowOrphans=0))
styles.add(ParagraphStyle(name='Ref',parent=styles['Text'],fontSize=8.2,leading=11,spaceAfter=7))
styles.add(ParagraphStyle(name='Caption',parent=styles['Text'],fontSize=8.3,leading=11.4,textColor=grey,spaceAfter=10))
styles.add(ParagraphStyle(name='Cell',fontName='Arial',fontSize=8,leading=10.6,spaceAfter=0,textColor=colors.HexColor('#20313D')))
styles.add(ParagraphStyle(name='CellHead',parent=styles['Cell'],fontName='Arial-Bold',textColor=colors.white,fontSize=8.1,leading=10.7))
styles.add(ParagraphStyle(name='List',parent=styles['Text'],leftIndent=12,firstLineIndent=-9))

def norm(text):
    return text.translate(str.maketrans({'\u2011':'-','\u2010':'-','\u2013':'-','\u2014':'-','\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"','\u00a0':' '}))

def inline(text):
    text=norm(text)
    links=[]
    def link(m):
        label,url=m.groups();token=f'LINKTOKEN{len(links)}END'
        links.append('<link href="'+html.escape(url,quote=True)+'" color="#087D83">'+html.escape(label)+'</link>')
        return token
    text=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,text)
    text=html.escape(text)
    text=re.sub(r'\*\*(.*?)\*\*',r'<b>\1</b>',text)
    text=re.sub(r'`([^`]+)`',r'<font color="#516371">\1</font>',text)
    for i,l in enumerate(links):text=text.replace(f'LINKTOKEN{i}END',l)
    return text

class ResearchDoc(SimpleDocTemplate):
    def afterFlowable(self,flow):
        if isinstance(flow,Paragraph) and flow.style.name=='Section':
            label=flow.getPlainText(); key='section-'+str(self.seq.nextf('outline'))
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(label,key,0,False)

def footer(canvas,doc):
    canvas.saveState();w,h=A4
    canvas.setStrokeColor(colors.HexColor('#C9DADD'));canvas.setLineWidth(.5)
    canvas.line(45, h-34, w-45,h-34)
    canvas.setFillColor(grey);canvas.setFont('Arial',7)
    canvas.drawString(45,h-25,'RICE BLAST RESEARCH  |  '+doc.short_title)
    canvas.line(45,36,w-45,36)
    canvas.drawString(45,24,'Proposed Indian pilot  |  28 October 2026')
    canvas.drawRightString(w-45,24,str(doc.page))
    canvas.restoreState()

def parse(md,width):
    lines=md.splitlines();story=[];i=0;refs=False
    while i<len(lines):
        line=lines[i].strip()
        if not line:i+=1;continue
        if line.startswith('# '):story.append(Paragraph(inline(line[2:]),styles['DocTitle']));i+=1;continue
        if line.startswith('## '):story.append(Paragraph(inline(line[3:]),styles['Subtitle']));i+=1;continue
        if line.startswith('### '):
            title=line[4:];refs='references' in title.lower()
            story.append(Paragraph(inline(title),styles['Section']));i+=1;continue
        if line.startswith('Prepared '):
            story.append(Paragraph(inline(line),styles['Meta']));story.append(HRFlowable(width='100%',thickness=1.2,color=teal,spaceAfter=7));i+=1;continue
        if line.startswith('!['):
            m=re.match(r'!\[.*?\]\((.*?)\)',line);p=root/m.group(1)
            from PIL import Image as PILImage
            with PILImage.open(p) as im:iw,ih=im.size
            story.append(Image(str(p),width=width,height=width*ih/iw));story.append(Spacer(1,8));i+=1;continue
        if line.startswith('|'):
            tablelines=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                tablelines.append(lines[i].strip());i+=1
            cells=[]
            for row in tablelines:
                raw=[x.strip() for x in row.strip('|').split('|')]
                if all(re.fullmatch(r'[:\- ]+',x) for x in raw):continue
                sty=styles['CellHead'] if not cells else styles['Cell']
                cells.append([Paragraph(inline(x),sty) for x in raw])
            n=len(cells[0]);ratios={2:[.25,.75],3:[.23,.40,.37],4:[.19,.27,.27,.27]}.get(n,[1/n]*n)
            table=Table(cells,colWidths=[width*x for x in ratios],repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([
                ('BACKGROUND',(0,0),(-1,0),navy),('VALIGN',(0,0),(-1,-1),'TOP'),
                ('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),
                ('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),
                ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#F0F6F7'),colors.white]),
                ('LINEBELOW',(0,0),(-1,0),.7,teal),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#D7E2E5'))]))
            story.append(table);story.append(Spacer(1,10));continue
        pieces=[line];i+=1
        while i<len(lines) and lines[i].strip() and not lines[i].startswith(('#','|','![')):
            pieces.append(lines[i].strip());i+=1
        txt=' '.join(pieces)
        style=styles['Ref'] if refs else styles['Caption'] if txt.startswith('Figure 1.') else styles['Text']
        story.append(Paragraph(inline(txt),style))
    return story

summary=[]
labels=['01  LITERATURE AND FEASIBILITY','02  RESEARCH PROPOSAL','03  ARCHITECTURE AND IMPLEMENTATION']
for idx,mdfile in enumerate(sorted(root.glob('0*.md'))):
    out=mdfile.with_suffix('.pdf');doc=ResearchDoc(str(out),pagesize=A4,rightMargin=45,leftMargin=45,topMargin=48,bottomMargin=48,title=mdfile.read_text().splitlines()[0][2:],author='Research proposal prepared for Anand',subject=labels[idx],pageCompression=1)
    doc.short_title=labels[idx]
    doc.build(parse(mdfile.read_text(),A4[0]-90),onFirstPage=footer,onLaterPages=footer)
    reader=PdfReader(out); texts=[p.extract_text() or '' for p in reader.pages]
    assert all(len(t.strip())>100 for t in texts), 'Unexpected nearly empty page'
    assert '{{REFERENCES' not in '\n'.join(texts)
    summary.append({'file':out.name,'pages':len(reader.pages),'bytes':out.stat().st_size,'characters_per_page':[len(t) for t in texts]})
    (root.parent.parent/'tmp/pdfs/rice-blast'/mdfile.with_suffix('.txt').name).write_text('\n\n'.join(texts))
print(json.dumps(summary,indent=2))
(root.parent.parent/'tmp/pdfs/rice-blast/pdf-validation.json').write_text(json.dumps(summary,indent=2))
