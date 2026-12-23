import json,sys; sys.path.insert(0,'.')
from ca import *
from ledger import add
b=json.load(open('roll_rithum_before.json'));U=json.load(open('roll_urls.json'));P=json.load(open('products.json'))
ok=bad=0
for m,v in b.items():
    for k in v['kids']:
        if k['Sku'] not in U or k['Sku'] in ('DEC015S','DEC108L'):continue
        im=call(f"Products({k['ID']})/Images")[1]['value']
        u=[i['Url'] for i in im if i['PlacementName']=='ITEMIMAGEURL1']
        if u and u[0]==U[k['Sku']]: ok+=1
        else: bad+=1;print('MISMATCH',k['Sku'],u)
    add(m,'ALL','RITHUM_CHILD_URLS_SET','Children ITEMIMAGEURL1 -> Shopify Files; 404 parent images removed; awaiting Rithum push')
print('readback ok',ok,'bad',bad)
print(' '.join(P[m]['handle'] for m in b))
