# stage.py M1 M2 ... : staged-upload input for every SKU jpg in those folders that matches a variant
import json,sys,os;from lib import *
P=json.load(open('products.json'));out=[];skip=[]
for m in sys.argv[1:]:
    for f in sorted(os.listdir(m)):
        if not f.endswith('.jpg'):continue
        s=f[:-4]
        if s in P[m]['variants'] and s not in P[m]['linked']:out.append({'filename':f,'mimeType':'image/jpeg','resource':'IMAGE','httpMethod':'POST'})
        else:skip.append(f)
    missing=[s for s in P[m]['variants'] if not os.path.exists(f'{m}/{s}.jpg')]
    if missing:print('MISSING',m,missing,file=sys.stderr)
print('skip',skip,file=sys.stderr);print(json.dumps(out))
