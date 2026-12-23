import json,re
TR='/root/.claude/projects/-home-user/2a139cbd-0445-5ae3-b756-e3d7cba427e2.jsonl'
SUF={'S':'Satin Stainless','L':'Polished Stainless','BKS':'Satin Black PVD','BKL':'Polished Black PVD','GDS':'Satin Gold PVD','GDL':'Polished Gold PVD','LGS':'Satin Light Gold PVD','LGL':'Polished Light Gold PVD','MKS':'Satin Mocha PVD','MKL':'Polished Mocha PVD','PGS':'Satin Rose Gold PVD','PGL':'Polished Rose Gold PVD'}
def result(marker,must=''):
    for l in reversed(open(TR).read().splitlines()):
        if marker not in l or must not in l:continue
        o=json.loads(l);c=o.get('message',{}).get('content')
        if not isinstance(c,list):continue
        for x in c:
            if x.get('type')=='tool_result':
                t=x['content'];t=t if isinstance(t,str) else ''.join(y.get('text','') for y in t)
                if t.startswith('{"data"') and marker in t:return json.loads(t)['data']
def model(sku):return re.match(r'([A-Z]+\d+)',sku).group(1)
