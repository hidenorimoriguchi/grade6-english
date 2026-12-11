import sys,io,qrcode
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.lib.pagesizes import letter
base=sys.argv[1].rstrip('/')+'/'
c=canvas.Canvas('qr-codes.pdf',pagesize=letter)
for i in range(3):
 for j,t in enumerate(['','A','B']):
  url=base+'?level='+str(i+1)+('&test='+t if t else '')
  im=qrcode.make(url); b=io.BytesIO();im.save(b,format='PNG');b.seek(0)
  x=45+j*180;y=560-i*235;c.drawImage(ImageReader(b),x,y,150,150);c.setFont('Helvetica-Bold',12);c.drawString(x,y-15,f'Level {i+1} '+('Test '+t if t else 'Learning'))
c.save()
