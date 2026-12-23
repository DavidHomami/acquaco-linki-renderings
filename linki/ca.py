import os,json,base64,urllib.request,urllib.parse
def token():
    a,s,r=[os.environ[k] for k in ['RITHUM_APPLICATION_ID','RITHUM_SHARED_SECRET','RITHUM_REFRESH_TOKEN']]
    req=urllib.request.Request('https://api.channeladvisor.com/oauth2/token',data=urllib.parse.urlencode({'grant_type':'refresh_token','refresh_token':r}).encode(),headers={'Authorization':'Basic '+base64.b64encode(f'{a}:{s}'.encode()).decode(),'Content-Type':'application/x-www-form-urlencoded'})
    return json.load(urllib.request.urlopen(req,timeout=30))['access_token']
TOK=token()
def call(path,method='GET',body=None):
    u='https://api.channeladvisor.com/v1/'+path+('&' if '?' in path else '?')+'access_token='+TOK
    r=urllib.request.Request(u,method=method,data=json.dumps(body).encode() if body is not None else None,headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(r,timeout=60) as resp:
        t=resp.read(); return resp.status,(json.loads(t) if t else None)
def family(parent_sku):
    f=urllib.parse.quote(f"Sku eq '{parent_sku}' and ProfileID eq 12013267")
    _,d=call(f"Products?$filter={f}&$select=ID,Sku,IsParent")
    par=[p for p in d['value'] if p['IsParent']]
    if not par: return None,[]
    pid=par[0]['ID']
    _,k=call(f"Products?$filter={urllib.parse.quote('ParentProductID eq %d'%pid)}&$select=ID,Sku&$expand=Images")
    _,pi=call(f"Products({pid})/Images")
    return {'ID':pid,'Images':pi['value']},k['value']
def head(u):
    try: return urllib.request.urlopen(urllib.request.Request(u,method='HEAD'),timeout=20).status
    except urllib.error.HTTPError as e: return e.code
    except Exception: return 'ERR'
