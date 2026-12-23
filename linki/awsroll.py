import json,sys,os; sys.path.insert(0,'.')
from ca import *
ids={}
for f in ['roll_rithum_before.json','roll12_rithum_before.json']:
    for m,v in json.load(open(f)).items():
        for k in v['kids']: ids[k['Sku']]=k['ID']
cur_exp={**json.load(open('roll_urls.json')),**json.load(open('urls12.json'))}
man=json.load(open('aws_manifest.json'))
B='https://acquaco-linki-final-images-2026.s3.us-west-2.amazonaws.com/'
ONLY=set(sys.argv[1:])
LOG='aws_rithum_change_log.json'; log=json.load(open(LOG)) if os.path.exists(LOG) else []
res={}
for m in man:
    if ONLY and m['model'] not in ONLY: continue
    s=m['sku']; new=B+m['key']
    if s not in ids: res[s]='NO_ID'; continue
    st,c=call(f"Products({ids[s]})/Images")
    old=[i['Url'] for i in c['value'] if i['PlacementName']=='ITEMIMAGEURL1']
    old=old[0] if old else None
    if old==new: res[s]='ALREADY'; continue
    if old!=cur_exp[s]: res[s]='UNEXPECTED_CURRENT:'+str(old); continue
    st,_=call(f"Images(ProductID={ids[s]},PlacementName='ITEMIMAGEURL1')",'PUT',{'Url':new})
    log.append({'model':m['model'],'sku':s,'id':ids[s],'action':'PUT ITEMIMAGEURL1','old':old,'new':new,'status':st})
    st2,c2=call(f"Products({ids[s]})/Images")
    rb=[i['Url'] for i in c2['value'] if i['PlacementName']=='ITEMIMAGEURL1']
    res[s]='OK' if rb==[new] else f'READBACK_BAD:{st}:{rb}'
json.dump(log,open(LOG,'w'),indent=1)
from collections import Counter; print(Counter(v.split(':')[0] for v in res.values())); print({k:v for k,v in res.items() if v not in('OK','ALREADY')})
