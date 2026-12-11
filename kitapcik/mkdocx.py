# -*- coding: utf-8 -*-
import re,runpy,sys
from docx import Document
from docx.shared import Mm,Pt,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH,WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
ns=runpy.run_path('/home/user/s-lasimastar/kitapcik/build.py')
S=ns['S'];T=ns['T']
d=Document()
sec=d.sections[0]
sec.page_width=Mm(135);sec.page_height=Mm(210)
sec.top_margin=Mm(16);sec.bottom_margin=Mm(18);sec.left_margin=Mm(14);sec.right_margin=Mm(14)
st=d.styles['Normal'];st.font.name='Times New Roman';st.font.size=Pt(10.5)
st.element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman')
for nm,sz in (('Heading 1',17),('Heading 2',12),('Heading 3',11.5)):
    h=d.styles[nm];h.font.name='Times New Roman';h.font.size=Pt(sz);h.font.bold=True;h.font.color.rgb=RGBColor(0x4a,0x35,0x15)
    h.element.rPr.rFonts.set(qn('w:ascii'),'Times New Roman');h.element.rPr.rFonts.set(qn('w:hAnsi'),'Times New Roman')
# footer page number
fp=sec.footer.paragraphs[0];fp.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=fp.add_run()
for t,txt in (('begin',None),(None,'PAGE'),('end',None)):
    if t:
        e=OxmlElement('w:fldChar');e.set(qn('w:fldCharType'),t)
    else:
        e=OxmlElement('w:instrText');e.set(qn('xml:space'),'preserve');e.text=txt
    r._r.append(e)
def para(text,style=None,align=None,italic=False,size=None):
    p=d.add_paragraph(style=style)
    run=p.add_run(text);run.italic=italic
    if size:run.font.size=Pt(size)
    if align is not None:p.alignment=align
    return p
def pb(): d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
# cover
for _ in range(6): d.add_paragraph()
p=para('Mehdi, Melâhim ve Kıyamet Alametleri',align=WD_ALIGN_PARAGRAPH.CENTER);p.runs[0].font.size=Pt(26);p.runs[0].bold=True;p.runs[0].font.color.rgb=RGBColor(0x4a,0x35,0x15)
para('Ferec b. Muhammed el-Hasenî Yazılarından',align=WD_ALIGN_PARAGRAPH.CENTER,size=13)
para('Tematik Derleme · Tam Metin',align=WD_ALIGN_PARAGRAPH.CENTER,size=13)
para('139 yazı · 8 bölüm',align=WD_ALIGN_PARAGRAPH.CENTER,size=10)
pb()
d.add_heading('Önsöz ve Kullanım Notu',1)
para('Bu kitapçık, aynı yazara ait 139 kısa yazıyı konu birliğine göre sekiz bölümde toplar. Yazıların tam metni, özetlenmeden ve kısaltılmadan aktarılmıştır; yalnızca konu başlıkları ve sıralama eklenmiştir.')
para('Dikkat: Metinlerdeki tarih tahminleri, rüya yorumları, siyasi çıkarımlar ve diğer kişi/kanallara yönelik eleştiriler yazarın kendi kanaatleridir. Metinler yazarın görüşünü aktarır; bu görüşlerin doğruluğunu onaylamaz. Zayıf rivayetlerin değerlendirmesi de yazarın kendi tasnifine dayanır.',italic=True)
pb()
d.add_heading('İçindekiler',1)
for i,(c,subs) in enumerate(S,1):
    p=para(f'{i}. {c}');p.runs[0].bold=True;p.paragraph_format.space_before=Pt(6);p.paragraph_format.space_after=Pt(1)
    for j,(sn,es) in enumerate(subs,1):
        p=para(f'{i}.{j} {sn} ({len(es)} yazı)',size=9);p.paragraph_format.left_indent=Mm(5);p.paragraph_format.space_after=Pt(0)
for i,(c,subs) in enumerate(S,1):
    pb()
    d.add_heading(f'{i}. {c}',1)
    for j,(sn,es) in enumerate(subs,1):
        d.add_heading(f'{i}.{j} {sn}',2)
        for n,t,_ in es:
            d.add_heading(t,3)
            for q in [z for qq in T[n] for z in qq.split('\n') if z.strip()]:
                if q.startswith('[[h]]'):
                    p=para(q[5:],italic=True)
                else:
                    p=para(q)
                p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.space_after=Pt(5)
d.save('/home/user/s-lasimastar/kitapcik/kitapcik.docx')
