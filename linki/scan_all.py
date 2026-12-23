import json,sys,urllib.parse,concurrent.futures as cf,time; sys.path.insert(0,'.')
from ca import *
def allpages(path):
    out=[]; st,d=call(path)
    while True:
        out+=d['value']; nl=d.get('@odata.nextLink')
        if not nl: break
        import re; p=re.sub(r'[&?]access_token=[^&]*','',nl.split('/v1/',1)[1])
        st,d=call(p)
    return out
f=urllib.parse.quote("Brand eq 'Linki' and IsParent eq true and ProfileID eq 12013267")
par=allpages(f"Products?$filter={f}&$select=ID,Sku")
print('parents',len(par),flush=True)
def fam(p):
    for a in range(3):
        try:
            _,k=call(f"Products?$filter={urllib.parse.quote('ParentProductID eq %d'%p['ID'])}&$select=ID,Sku&$expand=Images")
            _,pi=call(f"Products({p['ID']})/Images")
            return {'parent':{'ID':p['ID'],'Sku':p['Sku'],'Images':pi['value']},'kids':k['value']}
        except Exception as e: time.sleep(3); err=str(e)
    return {'parent':{'ID':p['ID'],'Sku':p['Sku']},'error':err}
with cf.ThreadPoolExecutor(6) as ex: fams=list(ex.map(fam,par))
json.dump(fams,open('all_families.json','w'))
urls=set()
for F in fams:
    for i in F['parent'].get('Images',[]): urls.add(i['Url'])
    for k in F.get('kids',[]):
        for i in k.get('Images',[]): urls.add(i['Url'])
print('urls',len(urls),flush=True)
with cf.ThreadPoolExecutor(16) as ex: hs=dict(zip(urls,ex.map(head,urls)))
json.dump(hs,open('all_heads.json','w'))
from collections import Counter; print(Counter(hs.values()))
