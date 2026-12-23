import sys,urllib.parse; sys.path.insert(0,'/tmp/claude-0/s/610824672542/scratchpad/linki')
from ca import *
for s in sys.argv[1:]:
    f=urllib.parse.quote("Sku eq '%s'"%s)
    _,d=call("Products?$filter="+f+"&$select=ID,Sku,ProfileID,ParentProductID,IsParent")
    for p in d['value']:
        pp=p['ParentProductID']
        par=call("Products(%s)?$select=ID,Sku,ProfileID"%pp)[1] if pp else None
        print(s,p,'parent:',par)
