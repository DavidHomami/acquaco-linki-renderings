import json,sys,io,urllib.request,concurrent.futures as cf
from PIL import Image
M=sys.argv[1:];SUFS=['BKL','BKS','GDL','GDS','L','LGL','LGS','MKL','MKS','PGL','PGS','S']
U={}
try:U=json.load(open('urls12.json'))
except:pass
for m in M:
    for s in SUFS:U[m+s]=f'https://cdn.shopify.com/s/files/1/0069/0575/7761/files/{m}{s}.jpg'
json.dump(U,open('urls12.json','w'),indent=0)
def sig(im): return list(im.convert('RGB').resize((48,48)).getdata())
def d(a,b): return sum(abs(x-y) for p,q in zip(a,b) for x,y in zip(p,q))/(48*48*3)
def chk(s):
    m=s[:6];r=Image.open(io.BytesIO(urllib.request.urlopen(U[s],timeout=60).read()))
    return s,r.size,round(d(sig(r),sig(Image.open(f'{m}/{s}.jpg'))),2)
K=[k for k in U if k[:6] in M]
with cf.ThreadPoolExecutor(16) as ex:R=list(ex.map(chk,K))
R.sort(key=lambda r:-r[2]);print(len(R),'max diff',R[0],'sizes',set(r[1] for r in R))
