#!/usr/bin/env python3
"""Run a real deterministic example on synthetic rows, no network, no actual leads."""
from pathlib import Path
import json,csv
d=Path(__file__).resolve().parent
rows=[("A01",True,False),("A02",False,True),("A03",True,True),("A04",False,False),("A05",True,False),("A06",False,True),("A07",True,True),("A08",False,True),("A09",True,False),("A10",False,False),("A11",True,True),("A12",False,True)]
records=[dict(id=i,hiring=h,contact=c,synthetic=True) for i,h,c in rows]
with (d/'example.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=records[0].keys());w.writeheader();w.writerows(records)
read=list(csv.DictReader((d/'example.csv').open()))
stage1=[r for r in read if r['hiring']=='True']
stage2=[r for r in stage1 if r['contact']=='True']
assert len(read)==12 and len(stage1)==6 and len(stage2)==3
report=dict(synthetic=True,input_count=len(read),hiring_count=len(stage1),matched_count=len(stage2),criteria=["hiring","contact"],matched_ids=[r['id'] for r in stage2],records=records,verified=all(r['hiring']=='True' and r['contact']=='True' for r in stage2))
(d/'example-result.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps({k:v for k,v in report.items() if k!='records'},ensure_ascii=False))

