"""OCR a labeled image and return blur boxes (% units) for each text line (made by Claude).  python3 tools/p4ocrblur.py img"""
import subprocess,sys,csv,io
from PIL import Image
def boxes(path,pad=6):
    im=Image.open(path); W,H=im.size
    out=subprocess.run(['tesseract',path,'-','--psm','11','tsv'],capture_output=True,text=True).stdout
    rows=[r for r in csv.DictReader(io.StringIO(out),delimiter='\t') if r.get('text','').strip() and float(r['conf'])>40 and len(r['text'].strip())>1]
    lines={}
    for r in rows:
        k=(r['block_num'],r['par_num'],r['line_num']); x,y,w,h=map(int,(r['left'],r['top'],r['width'],r['height']))
        a=lines.setdefault(k,[x,y,x+w,y+h]); a[0]=min(a[0],x);a[1]=min(a[1],y);a[2]=max(a[2],x+w);a[3]=max(a[3],y+h)
    res=[]
    for x0,y0,x1,y1 in lines.values():
        x0-=pad;y0-=pad;x1+=pad;y1+=pad
        res.append((round(x0/W*100,2),round(y0/H*100,2),round((x1-x0)/W*100,2),round((y1-y0)/H*100,2)))
    return res
if __name__=='__main__': print(boxes(sys.argv[1]))
