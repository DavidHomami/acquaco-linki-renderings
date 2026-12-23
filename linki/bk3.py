import sys,json; sys.path.insert(0,'/tmp/claude-0/s/610824672542/scratchpad/linki')
from ca import *
b=json.load(open('roll_rithum_before.json'))
for m,pid in [('DEC020',9471850),('DEC101',9471851),('DEC061',9471849)]:
    im=call("Products(%d)/Images"%pid)[1]['value']
    kids=call("Products?$filter=ParentProductID%%20eq%%20%d&$expand=Images&$select=ID,Sku"%pid)[1]['value']
    b[m]={'parent':{'ID':pid,'Images':im},'kids':kids}
    print(m,len(im),[ (i['PlacementName'],head(i['Url'])) for i in im][:14], len(kids), sorted(k['Sku'] for k in kids))
json.dump(b,open('roll_rithum_before.json','w'),indent=1)
print(list(b.keys())[:3], type(b[list(b.keys())[0]]))
