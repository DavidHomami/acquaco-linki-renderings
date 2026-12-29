# usage: python3 restore.py MODEL SKU [SKU...]  (approved=yes skus whose Drive file is in linki/MODEL/SKU.jpg)
import json,sys,os,subprocess,hashlib,time,urllib.parse
sys.path.insert(0,os.path.dirname(__file__)); os.chdir(os.path.dirname(os.path.abspath(__file__)))
from ca import call,head
import ledger
M=sys.argv[1]; SK=sys.argv[2:]
B='https://acquaco-linki-final-images-2026.s3.us-west-2.amazonaws.com/'
PS=json.load(open('../aws/post4.json'))
P=json.load(open('all_products.json')); byid={p['ID']:p for p in P}
par=[p for p in P if p['IsParent'] and p['Sku']==M][0]
kids={p['Sku']:p for p in P if not p['IsParent'] and p.get('ParentProductID')==par['ID']}
log=[]
def up(sku):
    f=f'{M}/{sku}.jpg'; key=f'final/{M}/{sku}.jpg'; u=B+key
    if not os.path.exists(f): return 'NO_FILE'
    sha=hashlib.sha256(open(f,'rb').read()).hexdigest()
    c=head(u)
    if c==200:
        d=subprocess.run(['curl','-s',u],capture_output=True).stdout
        return 'EXISTS_SAME' if hashlib.sha256(d).hexdigest()==sha else 'EXISTS_DIFFERENT'
    a=['curl','-s','-o','/dev/null','-w','%{http_code}']
    for k,v in PS['fields'].items(): a+=['--form-string',f"{k}={key if k=='key' else v}"]
    a+=['-F',f'file=@{f};type=image/jpeg',B]
    r=subprocess.run(a,capture_output=True,text=True).stdout
    if r!='204': return 'UPLOAD_'+r
    d=subprocess.run(['curl','-s',u],capture_output=True).stdout
    return 'OK' if hashlib.sha256(d).hexdigest()==sha else 'HASH_MISMATCH'
def dead_cleanup(pid,keep_url):
    n=0
    _,d=call(f'Products({pid})/Images')
    for i in d['value']:
        if i['Url']==keep_url: continue
        if head(i['Url'])==404:
            call(f"Images(ProductID={pid},PlacementName='{i['PlacementName']}')",'DELETE'); n+=1
    return n
for s in SK:
    k=kids.get(s)
    if not k: log.append((s,'NOT_A_CHILD_IN_RITHUM')); continue
    st=up(s)
    if st not in('OK','EXISTS_SAME'): log.append((s,st)); continue
    url=B+f'final/{M}/{s}.jpg'
    _,d=call(f"Products({k['ID']})/Images"); cur={i['PlacementName']:i['Url'] for i in d['value']}
    u1=cur.get('ITEMIMAGEURL1')
    if u1==url: res='ALREADY'
    elif not os.environ.get('FORCE') and u1 and head(u1)==200 and 'acquaco-linki-final-images-2026' not in u1: res='URL1_ALIVE_LEFT'  # don't replace a working legacy image
    else:
        call(f"Images(ProductID={k['ID']},PlacementName='ITEMIMAGEURL1')",'PUT',{'Url':url})
        _,d=call(f"Products({k['ID']})/Images"); res='SET' if any(i['PlacementName']=='ITEMIMAGEURL1' and i['Url']==url for i in d['value']) else 'READBACK_FAIL'
    dl=dead_cleanup(k['ID'],url) if res in('SET','ALREADY') and not os.environ.get('NO_CLEANUP') else 0
    log.append((s,st,res,{'old':u1,'dead_removed':dl}))
pd=0 if os.environ.get('NO_CLEANUP') else dead_cleanup(par['ID'],None)
log.append((M,'PARENT_DEAD_REMOVED',pd))
missing=[s for s in kids if s not in SK]
log.append((M,'KIDS_NOT_IN_APPROVED',missing))
os.makedirs('restore_logs',exist_ok=True); json.dump(log,open(f'restore_logs/{M}.json','w'),indent=0)
from collections import Counter
c=Counter((x[1],x[2]) if len(x)>3 else x[1] for x in log[:-2])
ledger.add(M,str(len(SK)),'RESTORE_AWS',f'{dict(c)}; parent 404 placements removed {pd}; not approved/absent {missing}')
print(M,dict(c),'parent_dead_removed',pd,'unhandled',missing)
