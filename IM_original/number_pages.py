# Añade el número de página abajo a la derecha (sin numerar la portada).
import io, sys
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
src, out = sys.argv[1], sys.argv[2]
r = PdfReader(src); w = PdfWriter()
for i, page in enumerate(r.pages, 1):
    if i > 1:
        W, H = float(page.mediabox.width), float(page.mediabox.height)
        buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(W, H))
        c.setFont("Helvetica", 7.5); c.setFillGray(0.45)
        c.drawRightString(W - 6 * mm, 4 * mm, str(i)); c.save()
        buf.seek(0); page.merge_page(PdfReader(buf).pages[0])
    w.add_page(page)
w.write(out)
