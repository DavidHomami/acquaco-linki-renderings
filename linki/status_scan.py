import json,sys,urllib.parse,concurrent.futures as cf,time,re,collections; sys.path.insert(0,'.')
from ca import *
def allpages(path):
    out=[]; st,d=call(path)
    while True:
        out+=d['value']; nl=d.get('@odata.nextLink')
        if not nl: break
        p=re.sub(r'[&?]access_token=[^&]*','',nl.split('/v1/',1)[1]); st,d=call(p)
    return out
f=urllib.parse.quote("Brand eq 'Linki' and IsParent eq true and ProfileID eq 12013267")
par=allpages(f"Products?$filter={f}&$select=ID,Sku")
def fam(p):
    for a in range(4):
        try:
            _,k=call(f"Products?$filter={urllib.parse.quote('ParentProductID eq %d'%p['ID'])}&$select=ID,Sku&$expand=Images")
            return p['Sku'],[(x['Sku'],next((i['Url'] for i in x.get('Images',[]) if i.get('PlacementName')=='ITEMIMAGEURL1'),None)) for x in k['value']]
        except Exception as e: time.sleep(5)
    return p['Sku'],None
with cf.ThreadPoolExecutor(6) as ex: fams=list(ex.map(fam,par))
urls=set(u for _,ks in fams if ks for _,u in ks if u and 'acquaco-linki-final-images-2026' not in u)
with cf.ThreadPoolExecutor(16) as ex: hs=dict(zip(urls,ex.map(head,urls)))
C=collections.Counter(); M=collections.defaultdict(collections.Counter)
for ps,ks in fams:
    if ks is None: C['err_models']+=1; continue
    for s,u in ks:
        cat='none' if not u else 's3' if 'acquaco-linki-final-images-2026' in u else ('alive' if hs.get(u)==200 else 'dead')
        C[cat]+=1; M[ps][cat]+=1
json.dump({k:dict(v) for k,v in M.items()},open('status_models.json','w'))
mc=collections.Counter()
for ps,c in M.items():
    mc['all_s3' if set(c)=={'s3'} else 'has_dead' if c['dead'] else 'has_none' if c['none'] else 'mixed_ok']+=1
print('parents',len(par),'kids',dict(C),'models',dict(mc))
