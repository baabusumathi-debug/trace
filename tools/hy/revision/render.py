#!/usr/bin/env python3
"""HY Neuro deck renderer (HY4 look, neuro in shades of yellow).
Usage: python3 render.py deck.json out.pdf
deck.json = {"deck": {...cover...}, "sections": [ <section json as written by the writer> ]}
"""
import json, re, sys, html
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import Paragraph, Table, TableStyle, KeepInFrame, Spacer, Flowable
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_LEFT, TA_CENTER

G = '/usr/share/fonts/truetype/google-fonts/'
D = '/usr/share/fonts/truetype/dejavu/'
for n, f in [('Pop', G + 'Poppins-Regular.ttf'), ('PopM', G + 'Poppins-Medium.ttf'), ('PopB', G + 'Poppins-Bold.ttf'),
             ('PopL', G + 'Poppins-Light.ttf'), ('PopI', G + 'Poppins-Italic.ttf'),
             ('DV', D + 'DejaVuSans.ttf'), ('DVB', D + 'DejaVuSans-Bold.ttf'), ('DVI', D + 'DejaVuSans-Oblique.ttf')]:
    pdfmetrics.registerFont(TTFont(n, f))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily('DV', normal='DV', bold='DVB', italic='DVI', boldItalic='DVB')
registerFontFamily('Pop', normal='Pop', bold='PopB', italic='PopI', boldItalic='PopB')

W, H = 405, 720
M = 30  # margin
INK = HexColor('#2B2A26'); SUB = HexColor('#6E6A60'); PAPER = HexColor('#FBFAF6'); RULE = HexColor('#E6E1D6')
WHY_BG = HexColor('#EEF1F4'); WHY_INK = HexColor('#3E4A57')
TRAP_BG = HexColor('#FBE9E4'); TRAP_BAR = HexColor('#B4532A'); TRAP_INK = HexColor('#7A3418')
HOOK = HexColor('#8A8478')

# neuro = shades of yellow; one per section (code -> (strong, mid, tint))
SHADES = {
    'N0': ('#B8860B', '#E0B33A', '#FBF3DA'),   # deck cover: dark goldenrod
    'N1': ('#C99A06', '#F0C53D', '#FCF4D6'),   # neuromuscular: mustard
    'N2': ('#D4A017', '#F5D25E', '#FDF6DE'),
    'N3': ('#B7950B', '#E8CC4A', '#FBF6DC'),
    'N4': ('#CC8A00', '#F2B84B', '#FDF0D8'),
    'N5': ('#A68A00', '#DCC24A', '#FAF5D6'),   # TBI/ICP: olive gold
    'N6': ('#D9A400', '#FFD54F', '#FFF8DC'),   # sedation: bright yellow
    'N7': ('#B07A00', '#E3A832', '#FBEFD6'),   # stroke: amber
    'N8': ('#9C7C00', '#CFB53B', '#F8F2D4'),   # coma/cord: brass
    # infection = deep green and teal, alternating; section number and name are always printed (agreed 4 Dec).
    'I0': ('#0F4D3A', '#3E8F72', '#E1EFEA'),   # deck cover: deep green-teal
    'I1': ('#14613F', '#46A274', '#E3F2EA'),   # bugs & drugs: deep green
    'I2': ('#0E5E5C', '#3FA19C', '#E0F1F0'),   # resistance: deep teal
    'I3': ('#1B6B4A', '#52AC84', '#E4F2EB'),   # ICU-acquired: emerald
    'I4': ('#11616E', '#3F9EAD', '#E0EFF2'),   # pneumonia: petrol teal
    'I5': ('#2A6B3C', '#5FA872', '#E6F1E8'),   # fungi: forest
    'I6': ('#0B5563', '#3A93A3', '#DFEDF0'),   # immunocompromised: dark teal
    'I7': ('#1F5F50', '#4E9C88', '#E2EFEB'),   # site & tropical: pine
    # revision resp & MV = shades of blue, never violet/purple (Naven cannot separate blue from purple); number + name always printed.
    'R0': ('#123A5E', '#3F7FB0', '#E2ECF5'),   # cover: deep navy
    'R1': ('#1A4F7A', '#4B8BC0', '#E3EEF7'),   # injured lung: navy
    'R2': ('#0F5A8A', '#3E95CC', '#E0EFF8'),   # reading the ventilator: cobalt
    'R3': ('#1C6E8C', '#4FA3C2', '#E2F1F6'),   # off the ventilator: steel blue
    'R4': ('#24527A', '#5A8DB8', '#E5EDF5'),   # obstructive: slate
    'R5': ('#0D4F6E', '#3B8BB0', '#DFEDF4'),   # gas exchange & PE: deep sky
    'R6': ('#2F5D80', '#6A97BD', '#E7EEF5'),   # airway & pleura: denim
    # revision cardiac = shades of red, alternating crimson/brick/rose; section number and name always printed.
    'C0': ('#7A1420', '#C0444F', '#F7E3E4'),   # cover: deep crimson
    'C1': ('#8E1B2A', '#D0505E', '#F9E4E6'),   # arrest and after: crimson
    'C2': ('#A33A1F', '#DA7254', '#FBE9E3'),   # rhythm: brick
    'C3': ('#9C1F3F', '#D65A78', '#F9E3EA'),   # ACS: raspberry
    'C4': ('#8A2A1B', '#C9634F', '#F8E6E1'),   # pump failure: rust
    'C5': ('#7E2235', '#C25A6C', '#F6E3E7'),   # measuring: wine
    'C6': ('#B0302E', '#E0706B', '#FCE7E5'),   # pericardium aorta valves: scarlet
    # revision renal = shades of brown and copper (apart from neuro yellow, infection green, resp blue, cardiac red); number + name always printed.
    'K0': ('#4E342E', '#8D6E63', '#EFEBE9'),   # cover: dark brown
    'K1': ('#5D4037', '#A1887F', '#F1ECE9'),   # finding AKI: brown
    'K2': ('#7B4A1E', '#B9824F', '#F6EDE4'),   # causes: copper
    'K3': ('#4A3B2A', '#8C7A62', '#EEEAE3'),   # deciding on dialysis: umber
    'K4': ('#6D4C2F', '#AD8A66', '#F3EDE6'),   # running CRRT: tan brown
    'K5': ('#5A3A22', '#9C7653', '#F2ECE6'),   # drugs: walnut
    'K6': ('#6B5444', '#A8917F', '#F2EEEA'),   # kidney patient: taupe
    # revision toxicology = shades of orange and rust (never violet/purple, and kept clear of renal brown); number + name always printed.
    'T0': ('#8C3203', '#D2691E', '#FBE8DA'),   # cover: deep burnt orange
    'T1': ('#A8420A', '#E07B3C', '#FCEADB'),   # approach & toxidromes: rust orange
    'T2': ('#B35309', '#EC8B3C', '#FDEEDC'),   # getting it out: amber rust
    'T3': ('#97380C', '#D4793F', '#FBEADC'),   # antidotes: burnt sienna
    'T4': ('#BF5B10', '#F2954A', '#FEF0E0'),   # paracetamol & salicylate: tangerine
    'T5': ('#8E3A14', '#CC7349', '#FAE9DF'),   # cardiac drugs: terracotta
    'T6': ('#A64B07', '#E08A33', '#FCEDD9'),   # organophosphates: ochre orange
    'T7': ('#C2541A', '#F08B50', '#FEEDE3'),   # gases: flame
    'T8': ('#9E400E', '#DB8142', '#FBEBDD'),   # alcohols: copper orange
    'T9': ('#B06012', '#E79A4E', '#FDF1E1'),   # lithium: bronze orange
    'T10': ('#AA3D16', '#E0784B', '#FCE9E0'),  # recreational drugs: brick orange
    'T11': ('#C06A10', '#F0A445', '#FEF3DF'),  # bites & stings: marigold
    'T12': ('#93300F', '#CE6E42', '#FAE8DD'),  # hyperthermic syndromes: dark rust
    'T13': ('#B4480D', '#EE8740', '#FDEDDD'),  # the rest: pumpkin
    # revision biostats & epi = fuchsia pink (cardiac already has raspberry/rose; violet avoided, Naven cannot split blue from purple); number + name always printed.
    'B0': ('#8E0F55', '#D4498F', '#FBE1EE'),   # cover: deep fuchsia
    'B1': ('#B0136A', '#E363A4', '#FCE6F1'),   # data and significance: fuchsia
    'B2': ('#96105B', '#D2508F', '#FAE2EE'),   # choosing the test: dark fuchsia
    'B3': ('#C21A78', '#EE77B4', '#FDE9F3'),   # epidemiology: bright fuchsia
    # revision transplant = olive (kept apart from yellow, green, blue, red, brown, orange and GI slate); number + name always printed.
    'X0': ('#4F5B1E', '#8C9A48', '#EFF2E0'),   # cover: dark olive
    'X1': ('#5E6B22', '#9AA852', '#F1F4E2'),   # transplant in one place: olive
    # revision endocrine = deep teal; deck name and section number are always printed.
    'E0': ('#0B5357', '#3E9599', '#E0F0F0'),   # cover: dark teal
    'E1': ('#0E6A6F', '#4FA7AB', '#E3F2F2'),   # endocrine emergencies: teal
    # revision sodium-water = charcoal; deck name and section number always printed.
    'W0': ('#2E2E2E', '#7A7A7A', '#EEEDEA'),
    'W1': ('#3A3A3A', '#8A8A86', '#F0EFEB'),
    'W2': ('#3A3A3A', '#8A8A86', '#F0EFEB'),
    'W3': ('#3A3A3A', '#8A8A86', '#F0EFEB'),
    'W4': ('#3A3A3A', '#8A8A86', '#F0EFEB'),
    'W5': ('#3A3A3A', '#8A8A86', '#F0EFEB'),
    'W6': ('#3A3A3A', '#8A8A86', '#F0EFEB'),
    'W7': ('#3A3A3A', '#8A8A86', '#F0EFEB'),
    # revision GI & liver = slate greys, kept near-neutral so they never read as resp blue or any violet; number + name always printed.
    'G0': ('#33383C', '#6B7378', '#E9EBEC'),   # cover: charcoal slate
    'G1': ('#3E4549', '#7C858A', '#ECEEEF'),   # acute liver failure: slate
    'G2': ('#4B5154', '#8A9195', '#EFF0F0'),   # cirrhosis & HE: graphite
    'G3': ('#2F3437', '#687075', '#E8EAEB'),   # portal hypertension complications: dark slate
    'G4': ('#575D60', '#979EA1', '#F1F2F2'),   # pancreas: pewter
    'G5': ('#444A4D', '#838B8F', '#EDEEEF'),   # nutrition: iron grey
    'G6': ('#3A3F42', '#757D81', '#EBECED'),   # bleeding & the abdomen: gunmetal
    # revision special topics = dark magenta, held at the dark end so it reads apart from the bright biostats fuchsia; never next to blue; deck name and section number always printed.
    'S0': ('#4A0F33', '#8E3A6B', '#F2E2EB'),   # cover: darkest magenta
    'S1': ('#5E1240', '#9C4579', '#F4E3EC'),   # obstetrics
    'S2': ('#531038', '#933F71', '#F3E2EB'),   # bleeding and transfusion
    'S3': ('#5E1240', '#9C4579', '#F4E3EC'),   # trauma
    'S4': ('#531038', '#933F71', '#F3E2EB'),   # cancer
    'S5': ('#5E1240', '#9C4579', '#F4E3EC'),   # burns, cold, current
    'S6': ('#531038', '#933F71', '#F3E2EB'),   # ethics and law
    'S7': ('#5E1240', '#9C4579', '#F4E3EC'),   # scores
    'S8': ('#531038', '#933F71', '#F3E2EB'),   # anaphylaxis and ultrasound
    # revision sepsis & shock = coral and salmon, alternating (kept lighter and pinker than cardiac red and tox orange); deck name and section number always printed.
    'V0': ('#8F3B2E', '#D9705C', '#FBE6E0'),   # cover: deep coral
    'V1': ('#B4503E', '#EE8A73', '#FDEAE4'),   # recognising sepsis: coral
    'V2': ('#A35A4C', '#E39C8A', '#FBEDE8'),   # fluids: salmon
    'V3': ('#B4503E', '#EE8A73', '#FDEAE4'),   # perfusion: coral
    'V4': ('#A35A4C', '#E39C8A', '#FBEDE8'),   # drugs: salmon
    'V5': ('#B4503E', '#EE8A73', '#FDEAE4'),   # every shock: coral
    'V6': ('#A35A4C', '#E39C8A', '#FBEDE8'),   # mechanisms and trials: salmon
}
def shade(code):
    c = str(code)
    return [HexColor(x) for x in SHADES.get(c, SHADES.get(c[0] + '1', SHADES['N1']))]

SUBJ = {'N': 'neuro', 'I': 'infection', 'R': 'resp & MV', 'C': 'cardiac', 'K': 'renal & CRRT', 'T': 'toxicology', 'X': 'transplant', 'G': 'GI & liver', 'B': 'biostats & epi', 'E': 'endocrine', 'S': 'special topics', 'V': 'sepsis & shock', 'W': 'sodium & water'}
KIND = {'N': 'high yield', 'I': 'high yield', 'R': 'revision', 'C': 'revision', 'K': 'revision', 'T': 'revision', 'X': 'revision', 'G': 'revision', 'B': 'revision', 'E': 'revision', 'S': 'revision', 'V': 'revision', 'W': 'revision'}

def md(s):
    s = html.escape(str(s), quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', s)
    # Poppins has no Greek: draw β, α, γ, μ etc. in DejaVu (keeps bold/italic via the DV family)
    s = re.sub(r'([\u0370-\u03ff\u2264\u2265\u2192\u2191\u2193])', r'<font name="DV">\1</font>', s)
    return s

def P(text, size=11, font='DV', color=INK, lead=1.38, align=TA_LEFT, space=0, raw=False):
    st = ParagraphStyle('p', fontName=font, fontSize=size, leading=size * lead, textColor=color,
                        alignment=align, spaceAfter=space)
    return Paragraph(str(text) if raw else md(text), st)
def R(text, *a, **k):
    k['raw'] = True; return P(text, *a, **k)

def label(c, x, y, txt, fill, ink, size=6.6, pad=6, h=14, radius=7):
    c.setFont('PopM', size)
    w = c.stringWidth(txt, 'PopM', size) + 2 * pad + len(txt) * 0.9
    c.setFillColor(fill); c.roundRect(x, y, w, h, radius, fill=1, stroke=0)
    c.setFillColor(ink); c.drawString(x + pad, y + (h - size) / 2 + 1.2, '  '.join([]) or spaced(txt))
    return w

def spaced(t):  # letter-spaced caps like the old decks
    return ''.join(ch + ' ' for ch in t.upper()).rstrip(' ')

class Box(Flowable):
    """rounded tinted box with a small caps label, holding flowables"""
    def __init__(self, title, flows, bg, ink, bar=None, w=W - 2 * M, pad=11, foot=None):
        super().__init__(); self.title, self.flows, self.bg, self.ink, self.bar, self.bw, self.pad, self.foot = title, flows, bg, ink, bar, w, pad, foot
    def wrap(self, aw, ah):
        iw = self.bw - 2 * self.pad - (4 if self.bar else 0)
        self.hs = [f.wrap(iw, 10000)[1] for f in self.flows]
        th = 14 if self.title else 0
        fh = 0
        if self.foot: self.fp = P(self.foot, 7.6, 'DVI', self.ink); fh = self.fp.wrap(iw, 1000)[1] + 4
        self.h = self.pad * 2 + th + sum(self.hs) + 3 * max(0, len(self.flows) - 1) + fh
        return self.bw, self.h
    def draw(self):
        c = self.canv
        c.setFillColor(self.bg); c.roundRect(0, 0, self.bw, self.h, 9, fill=1, stroke=0)
        x0 = self.pad
        if self.bar:
            c.setFillColor(self.bar); c.rect(0, 0, 3.5, self.h, fill=1, stroke=0); x0 += 4
        y = self.h - self.pad
        if self.title:
            t = self.title; c.setFillColor(self.ink)
            if t.startswith('\u26a0'):
                c.setFont('DVB', 8); c.drawString(x0, y - 7.5, '\u26a0'); c.setFont('PopM', 6.6); c.drawString(x0 + 11, y - 7, spaced(t[1:].strip()))
            else:
                c.setFont('PopM', 6.6); c.drawString(x0, y - 7, spaced(t))
            y -= 14
        iw = self.bw - 2 * self.pad - (4 if self.bar else 0)
        for f, h in zip(self.flows, self.hs):
            y -= h; f.drawOn(c, x0, y); y -= 3
        if self.foot:
            fh = self.fp.wrap(iw, 1000)[1]; self.fp.drawOn(c, x0, self.pad - 1)

def lettered(lines, size, ink=INK):
    if isinstance(lines, str): lines = [l for l in lines.split('\n') if l.strip()]
    lines = [l for ln in lines for l in str(ln).split('\n') if l.strip()]   # list items may carry embedded bullet lines
    out = []
    for ln in lines:
        m = re.match(r'^\s*([a-h])[\.\)]?\s+(.*)$', ln)
        if m:
            out.append(R(f'<font name="PopB" color="#1F1E1B">{m.group(1)}</font>&nbsp;&nbsp;' + md(m.group(2)), size, color=ink, space=1))
        elif ln.strip().startswith(('- ', '• ')):
            out.append(R('•&nbsp;&nbsp;' + md(ln.strip()[2:]), size, color=ink, space=1))
        else:
            out.append(R(md(ln), size, color=ink, space=1))
    return out

def answer_flows(card, sec, size):
    S, Mid, T = shade(sec['code'])
    t, a = card['type'], card['a']
    fl = []
    if t in ('qa', 'foundation'):
        fl.append(Box('the answer' if t == 'qa' else 'the foundation', lettered(a, size), T, INK))
        if t == 'foundation' and card.get('click'):
            fl.append(Spacer(1, 7))
            fl.append(Box('the click', [P(card['click'], size + 0.6, 'PopM', INK, 1.4)], Mid, INK))
    elif t == 'compare':
        cols, rows = a['cols'], a['rows']
        cw = W - 2 * M - 22
        sz0 = size - 1.6
        longest = max([pdfmetrics.stringWidth(w_, 'DVB', sz0) for r in [cols] + rows for w_ in re.sub(r'[*()]', '', str(r[0])).split()] or [0])
        first = max(cw * (0.26 if len(cols) > 2 else 0.4), min(longest + 10, cw * 0.4))
        rest = (cw - first) / max(1, len(cols) - 1)
        sz = size - 1.6
        data = [[R(f'<b>{md(h)}</b>', sz, 'DV', INK) for h in cols]]
        for r in rows:
            data.append([R(f'<b>{md(r[0])}</b>', sz, 'DV', INK)] + [R(md(x), sz, 'DV', INK) for x in r[1:]])
        tb = Table(data, colWidths=[first] + [rest] * (len(cols) - 1))
        tb.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LINEBELOW', (0, 0), (-1, 0), 0.8, S),
                                ('LINEBELOW', (0, 1), (-1, -2), 0.4, RULE), ('LEFTPADDING', (0, 0), (-1, -1), 3),
                                ('RIGHTPADDING', (0, 0), (-1, -1), 3), ('TOPPADDING', (0, 0), (-1, -1), 3.5),
                                ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5)]))
        inner = []
        if a.get('same'):
            inner.append(R('<font name="PopM" size="7" color="#6E6A60">SHARED&nbsp;&nbsp;</font>' + md(a['same']), sz, color=INK, space=4))
        inner.append(tb)
        fl.append(Box('side by side', inner, T, INK, pad=9))
    elif t == 'ladder':
        steps = a['steps']; inner = []
        for i, s_ in enumerate(steps, 1):
            inner.append(R(f'<font name="PopB" color="#{S.hexval()[2:]}">{i}</font>&nbsp;&nbsp;&nbsp;' + md(s_), size, color=INK, space=2))
        fl.append(Box('step by step', inner, T, INK))
    elif t == 'ifthen':
        sz = size - 0.8
        data = [[R(md(r[0]), sz), R('<font name="DVB">→</font>', sz, align=TA_CENTER), R(md(r[1]), sz)] for r in a['rows']]
        cw = W - 2 * M - 22
        tb = Table(data, colWidths=[cw * 0.45, 14, cw * 0.55 - 14])
        tb.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LINEBELOW', (0, 0), (-1, -2), 0.4, RULE),
                                ('LEFTPADDING', (0, 0), (-1, -1), 2), ('RIGHTPADDING', (0, 0), (-1, -1), 2),
                                ('TOPPADDING', (0, 0), (-1, -1), 4), ('BOTTOMPADDING', (0, 0), (-1, -1), 4)]))
        fl.append(Box('if → then', [R('<font name="PopM" size="7" color="#6E6A60">IF&nbsp;&nbsp;…&nbsp;&nbsp;THEN</font>', 7), tb], T, INK, pad=9))
    elif t == 'map':
        fl.append(Box('where on the path', [Chain(a['stations'], S, T, size - 0.8)], T, INK, pad=9))
    return fl

class Chain(Flowable):
    """stations drawn top to bottom, joined by arrows"""
    def __init__(self, stations, strong, tint, size):
        super().__init__(); self.st, self.S, self.T, self.size = stations, strong, tint, size
    def wrap(self, aw, ah):
        self.w = aw; self.items = []
        for s in self.st:
            nm = R(f'<b>{md(s["name"])}</b>', self.size, 'DV', INK)
            ft = R(md(s.get('features', '')), self.size - 0.8, 'DV', INK)
            nw = aw * 0.32
            hn = nm.wrap(nw - 10, 1000)[1]; hf = ft.wrap(aw - nw - 8, 1000)[1]
            self.items.append((nm, ft, max(hn, hf) + 10, nw))
        self.h = sum(i[2] for i in self.items) + 10 * (len(self.items) - 1)
        return aw, self.h
    def draw(self):
        c = self.canv; y = self.h
        for k, (nm, ft, h, nw) in enumerate(self.items):
            y -= h
            c.setFillColor(white); c.setStrokeColor(self.S); c.setLineWidth(1)
            c.roundRect(0, y, nw, h, 6, fill=1, stroke=1)
            nm.drawOn(c, 5, y + h - 5 - nm.wrap(nw - 10, 1000)[1])
            ft.drawOn(c, nw + 8, y + h - 5 - ft.wrap(self.w - nw - 8, 1000)[1])
            if k < len(self.items) - 1:
                c.setStrokeColor(self.S); c.setLineWidth(1.2)
                c.line(nw / 2, y, nw / 2, y - 10)
                c.setFillColor(self.S); p = c.beginPath(); p.moveTo(nw / 2 - 3, y - 6); p.lineTo(nw / 2 + 3, y - 6); p.lineTo(nw / 2, y - 10); p.close(); c.drawPath(p, fill=1, stroke=0)
                y -= 10

def frame(c, sec, code, right):
    S, Mid, T = shade(sec['code'])
    c.setFillColor(PAPER); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(S); c.rect(0, 0, 6, H, fill=1, stroke=0)
    c.setFillColor(INK); c.setFont('PopB', 8); c.drawString(M, H - 38, spaced(code))
    c.setFillColor(SUB); c.setFont('Pop', 7.4); c.drawRightString(W - M, H - 38, right)
    c.setStrokeColor(RULE); c.setLineWidth(0.6); c.line(M, H - 47, W - M, H - 47)

def footer(c, deckname, idx, tot, note):
    c.setFillColor(SUB); c.setFont('Pop', 6.8)
    c.drawString(M, 22, deckname); c.drawRightString(W - M, 22, f'{idx:02d} / {tot}   ·   {note}' if note else f'{idx:02d} / {tot}')

def chips(c, y, items):
    x = M
    for txt, fill, ink in items:
        x += label(c, x, y, txt, fill, ink) + 5

def q_page(c, card, sec, i, tot, deckname):
    S, Mid, T = shade(sec['code'])
    frame(c, sec, card['id'], sec['title'])
    ch = [(card.get('verb', ''), T, INK)]
    if card.get('plus'): ch.append(('+ plus · skip if behind', HexColor('#EFEAE0'), SUB))
    if card['type'] == 'foundation': ch = [('foundation · read first', Mid, INK)]
    if card.get('count'): ch.append((f"{card['count']} to recall", Mid, INK))
    chips(c, H - 74, ch)
    c.setFillColor(T); c.setFont('PopB', 92); c.drawString(M - 4, H - 190, 'Q')
    flows = [P(card['title'], 17, 'Pop', INK, 1.3, space=10)]
    if card.get('anchor'):
        flows.append(Box('the way to hold it' if str(sec['code'])[0] in 'CKGBSV' else 'the anchor', [P(card['anchor'], 10.6, 'DV', INK, 1.4)], T, INK, pad=9))
        flows.append(Spacer(1, 10))
    qlines = [l for l in str(card.get('q') or '').split('\n') if l.strip()]
    for ln in qlines:
        m = re.match(r'^\s*([a-h])[\.\)]?\s+(.*)$', ln)
        if m:
            flows.append(R(f'<font name="PopB" color="#{S.hexval()[2:]}">{m.group(1)}</font>&nbsp;&nbsp;&nbsp;' + md(m.group(2)), 12, 'Pop', INK, 1.35, space=6))
        else:
            flows.append(P(ln, 12.5, 'Pop', INK, 1.35, space=6))
    kif = KeepInFrame(W - 2 * M, H - 230 - 60, flows, mode='shrink')
    w, h = kif.wrapOn(c, W - 2 * M, H - 290)
    kif.drawOn(c, M, H - 215 - h)
    footer(c, deckname, i, tot, 'swipe for answer')
    c.showPage()

def _extras(card, size):
    fl = []
    if card.get('why'):
        fl += [Spacer(1, 8), Box('why it works', [P(card['why'], size - 0.4, 'DV', WHY_INK)], WHY_BG, WHY_INK)]
    trs = card.get('trap')
    for tr in (trs if isinstance(trs, list) else [trs]):
        if tr and tr.get('text'):
            fl += [Spacer(1, 8), Box('\u26a0 exam trap', [P(tr['text'], size - 0.4, 'DV', TRAP_INK)], TRAP_BG, TRAP_INK, bar=TRAP_BAR, foot=tr.get('from'))]
    return fl

def _hook(c, hook_h):
    c.setStrokeColor(HOOK); c.setDash(3, 2); c.setLineWidth(0.8)
    c.roundRect(M, 34, W - 2 * M, hook_h, 8, fill=0, stroke=1); c.setDash()
    c.setFillColor(HOOK); c.setFont('PopM', 6.4); c.drawString(M + 10, 34 + hook_h - 14, spaced('ot hook') + '   \u00b7   write your own')

def _place(c, flows, top, bottom):
    kif = KeepInFrame(W - 2 * M, top - bottom, flows, mode='shrink')
    w, h = kif.wrapOn(c, W - 2 * M, top - bottom)
    kif.drawOn(c, M, top - h)

def _h(flows):
    return sum(f.wrap(W - 2 * M, 10000)[1] for f in flows)

MIN_ONE_PAGE = 8.8   # below this the answer runs onto a second page instead of shrinking

def a_page(c, card, sec, i, tot, deckname):
    S, Mid, T = shade(sec['code'])
    hook_h = 62
    top = H - 84; bottom = 34 + hook_h + 10
    sizes = [11.2, 10.6, 10, 9.4, 8.8, 8.2, 7.6]
    two = str(sec['code'])[0] in 'CKGBSV'
    best = None
    for size in sizes:
        flows = [P(card['title'], 13.5, 'PopB', INK, 1.25, space=8)] + answer_flows(card, sec, size) + _extras(card, size)
        best = flows
        if _h(flows) <= top - bottom: break
        if two and size <= MIN_ONE_PAGE: best = None; break
    if best is not None:
        frame(c, sec, card['id'], sec['title'])
        chips(c, H - 74, [('answer', S, white)] + ([(card.get('verb', ''), T, INK)] if card.get('verb') else []))
        _place(c, best, top, bottom); _hook(c, hook_h); footer(c, deckname, i, tot, ''); c.showPage()
        return
    # two pages: the answer alone (no hook), then why + trap + hook
    for size in sizes:
        flows = [P(card['title'], 13.5, 'PopB', INK, 1.25, space=8)] + answer_flows(card, sec, size)
        if _h(flows) <= H - 84 - 44: break
    frame(c, sec, card['id'], sec['title'])
    chips(c, H - 74, [('answer \u00b7 1 of 2', S, white)] + ([(card.get('verb', ''), T, INK)] if card.get('verb') else []))
    _place(c, flows, H - 84, 44); footer(c, deckname, i, tot, 'swipe for the rest'); c.showPage()
    frame(c, sec, card['id'], sec['title'])
    chips(c, H - 74, [('answer \u00b7 2 of 2', S, white)])
    size = max(size, 10)
    ex = [P(card['title'], 13.5, 'PopB', INK, 1.25, space=0)] + _extras(card, size)
    _place(c, ex, H - 84, bottom); _hook(c, hook_h); footer(c, deckname, i, tot, ''); c.showPage()

def divider(c, sec):
    S, Mid, T = shade(sec['code'])
    c.setFillColor(Mid); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(S); c.circle(W + 20, H - 40, 150, fill=1, stroke=0)
    c.setFillColor(T); c.circle(-30, 60, 120, fill=1, stroke=0)
    c.setFillColor(INK); c.setFont('PopB', 8.5); c.drawString(M, H - 110, spaced('section ' + sec['code'][1:]) + '   ·   ' + spaced(SUBJ.get(sec['code'][0], 'neuro') + ' ' + KIND.get(sec['code'][0], 'high yield')))
    flows = [P(sec['title'], 28, 'PopB', INK, 1.12, space=12), P(sec.get('facts_line', ''), 9.2, 'PopM', INK, 1.35, space=12),
             P(sec.get('why_here', ''), 10.6, 'Pop', INK, 1.45, space=12)]
    if sec.get('foundation'):
        flows += [Box('the foundation', [P(sec['foundation'], 10.2, 'DV', INK, 1.42)], T, INK, pad=9), Spacer(1, 12)]
    for k, b in enumerate(sec.get('inside', []), 1):
        flows.append(R(f'<font name="PopB">{k}</font>&nbsp;&nbsp;&nbsp;{md(b)}', 10.4, 'Pop', INK, 1.35, space=5))
    kif = KeepInFrame(W - 2 * M, H - 170, flows, mode='shrink'); w, h = kif.wrapOn(c, W - 2 * M, H - 230)
    kif.drawOn(c, M, H - 130 - h)
    c.setFont('Pop', 7); c.drawString(M, 26, 'Cards marked "+ plus" can be skipped when running behind.  The dashed box on each answer is yours.')
    c.showPage()

def cover(c, deck):
    S, Mid, T = shade(deck.get('cover_code', 'N0'))
    c.setFillColor(S); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(Mid); c.circle(W - 10, H - 160, 120, fill=1, stroke=0)
    c.setFillColor(white); c.setFont('PopM', 7.5); c.drawString(M, H - 70, spaced(('revision  ·  ' if str(deck.get('cover_code', 'N0'))[0] in 'RCKTXGBESVW' else 'hy rapid-fire  ·  ') + SUBJ.get(str(deck.get('cover_code', 'N0'))[0], 'neuro')))
    flows = [P(deck['title'], 26, 'PopB', white, 1.15, space=10), P(deck.get('lead', ''), 10.2, 'Pop', white, 1.45, space=16)]
    for k, s in enumerate(deck.get('sections', []), 1):
        flows.append(R(f'<font name="PopB">{k}</font>&nbsp;&nbsp;&nbsp;<b>{md(s[0])}</b><br/><font size="8">{md(s[1])}</font>', 10.6, 'Pop', white, 1.3, space=8))
    how = deck.get('how', [])
    k2 = h2 = None
    if how:
        bx = [R('<font name="PopM" size="7">' + 'HOW TO USE THIS DECK' + '</font>', 7, color=white, space=4)] + [P(x, 8.4, 'DV', white, 1.35, space=2) for x in how]
        k2 = KeepInFrame(W - 2 * M - 24, 120, bx, mode='shrink'); w2, h2 = k2.wrapOn(c, W - 2 * M - 24, 120)
    avail = (H - 95) - (40 + (h2 + 22 + 14 if h2 else 0))   # keep the list clear of the how-to box
    kif = KeepInFrame(W - 2 * M, avail, flows, mode='shrink'); w, h = kif.wrapOn(c, W - 2 * M, avail)
    kif.drawOn(c, M, H - 95 - h)
    if how:
        c.setStrokeColor(white); c.setLineWidth(0.7); c.roundRect(M, 40, W - 2 * M, h2 + 22, 10, fill=0, stroke=1)
        k2.drawOn(c, M + 12, 40 + 11)
    c.showPage()

def main(src, out):
    d = json.load(open(src))
    c = canvas.Canvas(out, pagesize=(W, H)); c.setTitle(d['deck']['title'])
    cover(c, d['deck'])
    for sec in d['sections']:
        divider(c, sec['section'])
        cards = [cd for b in sec['blocks'] for cd in b['cards']]
        n = len(cards)
        S = sec['section']; short = f"{d['deck'].get('short', 'HY Neuro')} · Section {S['code'][1:]} · {S.get('short', S['title'])}"
        for i, cd in enumerate(cards, 1):
            q_page(c, cd, S, i, n, short)
            a_page(c, cd, S, i, n, short)
    if d.get('cut'):
        cut_pages(c, d['deck'], d['cut'])
    c.save()

def cut_pages(c, deck, groups):
    """groups = [[section code, section title, [lines]]]: one readable line each, with its answer."""
    S, Mid, T = shade(deck.get('cover_code', 'N0'))
    items = []
    for code, title, lines in groups:
        if not lines: continue
        items.append(('h', f'Section {code[1:]} · {title}', code))
        items += [('l', x, code) for x in lines]
    page = 0; k = 0
    while k < len(items):
        page += 1
        c.setFillColor(PAPER); c.rect(0, 0, W, H, fill=1, stroke=0)
        c.setFillColor(S); c.rect(0, H - 14, W, 14, fill=1, stroke=0)
        c.setFillColor(INK); c.setFont('PopB', 8.5); c.drawString(M, H - 44, spaced('cut list') + '   ·   ' + spaced('read once'))
        y = H - 62
        if page == 1:
            intro = P('Single-ask facts that did not earn a card. One line each, with its answer: read them once, the night before.', 9.4, 'Pop', SUB, 1.4)
            w, h = intro.wrap(W - 2 * M, 200); intro.drawOn(c, M, y - h); y -= h + 10
        while k < len(items):
            kind, txt, code = items[k]
            if kind == 'h':
                Sx, Mx, Tx = shade(code)
                f = R(f'<font name="PopB" color="#{Sx.hexval()[2:]}">{md(txt)}</font>', 10.2, 'Pop', INK, 1.3)
            else:
                f = P('•  ' + txt, 9.2, 'DV', INK, 1.38)
            w, h = f.wrap(W - 2 * M, 400)
            if y - h < 44 or (kind == 'h' and y - h < 110): break
            f.drawOn(c, M, y - h); y -= h + (7 if kind == 'h' else 5); k += 1
        c.setFillColor(SUB); c.setFont('Pop', 6.8); c.drawString(M, 22, deck.get('short', '') + ' · Cut list'); c.drawRightString(W - M, 22, f'page {page}')
        c.showPage()

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
