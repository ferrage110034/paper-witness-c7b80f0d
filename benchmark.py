import json
from pptlib.witness import inspect_claim

quote = 'Mean dose was 12 mg.'
pages = {'1':'Methods', '2':quote, '3':'Dose was 13 mg.'}
rows = []
for name, page, claim, expected in [('control',2,'12 mg',False),('wrong page',1,'12 mg',True),('unit',2,'12 kg',True),('value elsewhere',2,'13 mg',True),('Chinese',2,'平均剂量为12 mg',False)]:
    c = dict(claim=claim, source=dict(page=page, quote=quote))
    rows.append(dict(test=name, expected_alert=expected, baseline_alert=quote not in ' '.join(pages.values()), witness_alert=bool(inspect_claim(c,pages)['alerts'])))
print(json.dumps(rows, indent=2))
assert all(r['expected_alert']==r['witness_alert'] for r in rows)
