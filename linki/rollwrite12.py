import json,sys,time; sys.path.insert(0,'.')
from ca import *
b=json.load(open('roll12_rithum_before.json'));U=json.load(open('urls12.json'))
SKIP=set();ONLY=set(sys.argv[1:]);log=json.load(open('roll12_rithum_change_log.json')) if __import__('os').path.exists('roll12_rithum_change_log.json') else []
for m,v in b.items():
    if m not in ONLY: continue
    nk=0;nd=0;errs=[]
    for k in v['kids']:
        s=k['Sku']
        if s not in U or s in SKIP: continue
        st,cur=call(f"Products({k['ID']})/Images")
        old=[i['Url'] for i in (cur or {}).get('value',[]) if i['PlacementName']=='ITEMIMAGEURL1']
        if old and old[0]==U[s]: continue
        st,_=call(f"Images(ProductID={k['ID']},PlacementName='ITEMIMAGEURL1')",'PUT',{'Url':U[s]})
        log.append({'model':m,'sku':s,'id':k['ID'],'action':'PUT ITEMIMAGEURL1','old':old[0] if old else None,'new':U[s],'status':st})
        if st in (200,204): nk+=1
        else: errs.append((s,st))
    pid=v['parent']['ID']
    st,cur=call(f"Products({pid})/Images")
    for i in cur['value']:
        h=head(i['Url'])
        if h==404:
            st,_=call(f"Images(ProductID={pid},PlacementName='{i['PlacementName']}')",'DELETE')
            log.append({'model':m,'sku':'parent','id':pid,'action':'DELETE '+i['PlacementName'],'old':i['Url'],'status':st})
            if st in (200,204): nd+=1
            else: errs.append((i['PlacementName'],st))
    print(m,'children set',nk,'parent dead links removed',nd,'errors',errs,flush=True)
    json.dump(log,open('roll12_rithum_change_log.json','w'),indent=1)
