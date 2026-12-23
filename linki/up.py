# usage: up.py MODEL MARKER "Product title"   (MARKER = unique id from the stagedUploadsCreate result)
import json,re,sys,subprocess,concurrent.futures as cf
model,marker,title=sys.argv[1:4]
L=open('/root/.claude/projects/-home-user/2a139cbd-0445-5ae3-b756-e3d7cba427e2.jsonl').read().splitlines()
T=None
for l in reversed(L):
    if marker not in l or 'stagedTargets' not in l:continue
    o=json.loads(l);c=o.get('message',{}).get('content')
    if not isinstance(c,list):continue
    for x in c:
        if x.get('type')=='tool_result':
            t=x['content'];t=t if isinstance(t,str) else ''.join(y.get('text','') for y in t)
            if t.startswith('{"data"'):T=json.loads(t)['data']['stagedUploadsCreate']['stagedTargets'];break
    if T:break
fin=json.load(open(f'{model}/finishes.json'))
def up(t):
    fn=t['resourceUrl'].rsplit('/',1)[1];cmd=['curl','-s','-o','/dev/null','-w','%{http_code}',t['url']]
    for p in t['parameters']:cmd+=['--form-string',f"{p['name']}={p['value']}"]
    cmd+=['-F',f'file=@{model}/{fn}'];return fn,subprocess.run(cmd,capture_output=True,text=True).stdout
with cf.ThreadPoolExecutor(8) as ex:r=list(ex.map(up,T))
bad=[x for x in r if x[1]!='201'];print('uploaded',len(r),'bad',bad,file=sys.stderr)
print(json.dumps([{'originalSource':t['resourceUrl'],'mediaContentType':'IMAGE','alt':f"{title} - {fin[t['resourceUrl'].rsplit('/',1)[1][:-4]]}"} for t in T]))
