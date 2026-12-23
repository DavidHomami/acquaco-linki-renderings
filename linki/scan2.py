import json,sys,re,urllib.parse,concurrent.futures as cf; sys.path.insert(0,'.')
from ca import *
f=urllib.parse.quote("Brand eq 'Linki' and ProfileID eq 12013267")
p=f'Products?$filter={f}&$select=ID,Sku,IsParent,ParentProductID&$expand=Images'
out=[]
while p:
    st,d=call(p); out+=d['value']; nl=d.get('@odata.nextLink')
    p=re.sub(r'[&?]access_token=[^&]*','',nl.split('/v1/',1)[1]) if nl else None
    if len(out)%2000==0: print(len(out),flush=True)
json.dump(out,open('all_products.json','w'))
urls={i['Url'] for x in out for i in x.get('Images',[])}
print('products',len(out),'urls',len(urls),flush=True)
with cf.ThreadPoolExecutor(24) as ex: hs=dict(zip(urls,ex.map(head,urls)))
json.dump(hs,open('all_heads.json','w'))
from collections import Counter; print(Counter(hs.values()))
