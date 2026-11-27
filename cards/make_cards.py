from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont("B", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
GREEN = (0.0, 0.56, 0.33)
W, H = A4                       # 21 x 29.7 cm
CW, CH = 10*cm, 15*cm           # card size
X0 = (W - 2*CW) / 2             # 0.5 cm side margins
Y0 = (H - CH) / 2
SLOTS = [X0, X0 + CW]           # left, right

def card(c, x, y, n):
    c.setFillColorRGB(*GREEN)
    c.rect(x, y, CW, CH, stroke=0, fill=1)
    c.setFillColorRGB(1, 1, 1)
    # big T (drawn as shapes for exact proportions)
    bar_w, bar_h = 7.4*cm, 1.5*cm
    stem_w, stem_h = 1.5*cm, 9.0*cm
    top = y + CH - 2.3*cm
    bx = x + (CW - bar_w) / 2 - 0.4*cm
    c.rect(bx, top - bar_h, bar_w, bar_h, stroke=0, fill=1)
    sx = bx + (bar_w - stem_w) / 2
    c.rect(sx, top - bar_h - stem_h, stem_w, stem_h + 0.01, stroke=0, fill=1)
    # number at the bottom-right of the stem
    c.setFont("B", 80)
    c.drawString(sx + stem_w + 0.5*cm, top - bar_h - stem_h + 0.1*cm, str(n))

def crop_marks(c):
    c.setStrokeColorRGB(0.4, 0.4, 0.4); c.setLineWidth(0.4)
    L = 0.4*cm
    for x in (X0, X0+CW, X0+2*CW):
        for y in (Y0, Y0+CH):
            c.line(x, y - L if y == Y0 else y + 0.1*cm, x, y - 0.1*cm if y == Y0 else y + L)
    for y in (Y0, Y0+CH):
        c.line(X0 - L, y, X0 - 0.1*cm, y); c.line(X0+2*CW + 0.1*cm, y, X0+2*CW + L, y)

def page(c, nums):
    for slot, n in zip(SLOTS, nums):
        if n: card(c, slot, Y0, n)
    crop_marks(c); c.showPage()

c = canvas.Canvas("T-cards-A4-duplex.pdf", pagesize=A4)
c.setTitle("بطاقات T - 10x15 سم - وجهين")
# front / back pairs. Back is mirrored left-right so it lines up when printing
# double-sided with "flip on long edge".
page(c, [1, 2]); page(c, [2, 1])
page(c, [3, None]); page(c, [None, 3])
c.save()
