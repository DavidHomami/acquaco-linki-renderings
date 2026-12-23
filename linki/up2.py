# up2.py MARKER : upload all staged targets; write MODEL/media.json per model
import json,sys,subprocess,concurrent.futures as cf;from lib import *
T=(json.load(open(sys.argv[1]))['data'] if sys.argv[1].endswith('.txt') else result(sys.argv[1],'stagedTargets'))['stagedUploadsCreate']['stagedTargets'];P=json.load(open('products.json'))
def up(t):
    fn=t['resourceUrl'].rsplit('/',1)[1];cmd=['curl','-s','-o','/dev/null','-w','%{http_code}',t['url']]
    for p in t['parameters']:cmd+=['--form-string',f"{p['name']}={p['value']}"]
    cmd+=['-F',f'file=@{model(fn)}/{fn}'];return fn,subprocess.run(cmd,capture_output=True,text=True).stdout
with cf.ThreadPoolExecutor(12) as ex:r=list(ex.map(up,T))
bad=[x for x in r if x[1]!='201'];print('uploaded',len(r),'bad',bad)
M={}
for t in T:
    fn=t['resourceUrl'].rsplit('/',1)[1];s=fn[:-4];m=model(s)
    if (fn,'201') in r:M.setdefault(m,[]).append({'originalSource':t['resourceUrl'],'mediaContentType':'IMAGE','alt':f"{P[m]['title']} - {SUF[s[len(m):]]}"})
for m,v in M.items():json.dump({'p':{'id':P[m]['id']},'m':v},open(f'{m}/media.json','w'));print(m,len(v))
