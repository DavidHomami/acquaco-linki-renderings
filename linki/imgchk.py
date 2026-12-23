import json,os,io,urllib.request,concurrent.futures as cf
from PIL import Image
U=json.load(open('roll_urls.json'))
M=['DEC020','LOP340','LOP335','LOP334','DEC335','DEC003','DEC334','DEC002','DEC336','DEC015','DEC013','DEC113','DEC001','DEC106','DEC108','DEC102','DEC101','DEC061','ARW355','ARW356']
def sig(im): return list(im.convert('RGB').resize((48,48)).getdata())
def d(a,b): return sum(abs(x-y) for p,q in zip(a,b) for x,y in zip(p,q))/(48*48*3)
def chk(s):
    m=next(x for x in M if s.startswith(x))
    r=Image.open(io.BytesIO(urllib.request.urlopen(U[s],timeout=60).read()))
    l=Image.open(f'{m}/{s}.jpg')
    return s,r.size,round(d(sig(r),sig(l)),2)
with cf.ThreadPoolExecutor(16) as ex: R=list(ex.map(chk,U))
R.sort(key=lambda r:-r[2]); print(R[:6]); print('max diff',R[0][2],'sizes',set(r[1] for r in R))
# cross-check: LOP335 old plain file vs new
for s in ['LOP335L','LOP335PGL']:
    old=Image.open(io.BytesIO(urllib.request.urlopen('https://cdn.shopify.com/s/files/1/0069/0575/7761/files/'+s+'.jpg').read()))
    print(s,'old-plain vs local diff',round(d(sig(old),sig(Image.open('LOP335/'+s+'.jpg'))),2))
