import json,sys,urllib.parse; sys.path.insert(0,'.')
from ca import *
M=['ARW405','ARW132','ARW131','ARW130','ARW122','ARW120','ARW102','ARW112','ARW101','ARW121','ARW111','ARW110']
out={}
for m in M:
    f=urllib.parse.quote("Sku eq '%sS'"%m)
    k=call("Products?$filter="+f+"&$select=ID,Sku,ParentProductID,ProfileID")[1]['value']
    k=[x for x in k if x['ProfileID']==12013267]
    if not k: print(m,'NO CHILD S');continue
    pid=k[0]['ParentProductID']
    par=call("Products(%d)?$select=ID,Sku"%pid)[1]
    im=call("Products(%d)/Images"%pid)[1]['value']
    kids=call("Products?$filter=ParentProductID%%20eq%%20%d&$expand=Images&$select=ID,Sku"%pid)[1]['value']
    out[m]={'parent':{'ID':pid,'Sku':par['Sku'],'Images':im},'kids':kids}
    st=[head(i['Url']) for i in im]
    k1={x['Sku']:[i['Url'].rsplit('/',1)[-1][:40] for i in x['Images'] if i['PlacementName']=='ITEMIMAGEURL1'] for x in kids}
    print(m,par['Sku'],'parent imgs',len(im),'404s',st.count(404),'kids',len(kids),'sample',list(k1.items())[:2],flush=True)
json.dump(out,open('roll12_rithum_before.json','w'),indent=1)
