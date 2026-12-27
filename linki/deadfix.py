# Remove placements whose image URL returns 404 (checked twice) on the 85 dead-URL1 SKUs.
import json,os,sys,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); os.chdir(os.path.dirname(os.path.abspath(__file__)))
from ca import call,head
SKIP_MODELS={'DEC302','DEC357','DEC404'}; SKIP_SKUS={'MRB356GDL.400'}  # held models + protected denial
D=json.load(open('dead_url1_unapproved.json')); P=json.load(open('all_products.json'))
bysku={p['Sku']:p for p in P if not p['IsParent']}
log=[]
for m,skus in D.items():
    if m in SKIP_MODELS: log.append((m,'SKIPPED_MODEL')); continue
    for s in skus:
        if s in SKIP_SKUS: log.append((s,'SKIPPED_PROTECTED')); continue
        k=bysku.get(s)
        if not k: log.append((s,'NOT_FOUND')); continue
        _,d=call(f"Products({k['ID']})/Images"); rem=[]
        for i in d['value']:
            if head(i['Url'])==404:
                time.sleep(2)
                if head(i['Url'])==404:
                    call(f"Images(ProductID={k['ID']},PlacementName='{i['PlacementName']}')",'DELETE'); rem.append(i['PlacementName'])
        left=len(d['value'])-len(rem)
        log.append((s,'REMOVED',rem,'left',left))
json.dump(log,open('restore_logs/deadfix.json','w'),indent=0)
from collections import Counter
print(Counter(x[1] for x in log), 'placements removed',sum(len(x[2]) for x in log if x[1]=='REMOVED'),'skus_left_with_0',[x[0] for x in log if x[1]=='REMOVED' and x[4]==0])
