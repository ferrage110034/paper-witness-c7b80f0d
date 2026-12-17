"""Join final slide order to exact source spans; never infer entailment."""
import re
import unicodedata
from pptx import Presentation


def norm(text):
    return ' '.join(unicodedata.normalize('NFKC', str(text)).replace('−', '-').split())


VALUE = re.compile(r'(?<![A-Za-z0-9.])(?:[<>≤≥=]\s*)?[+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?(?:\s*(?:percentage points?|个百分点|%|mg/dL|mg/kg|mmol/L|μg|mg|kg|mL|ms|mm|cm|°C|Hz|kPa|秒|分钟|小时|天))?')


def values(text):
    return {v.replace(' ', '').lstrip('=') for v in VALUE.findall(norm(text))}


def inspect_claim(claim, pages):
    refs = claim.get('source') or []
    spans, alerts, support = [], [], set()
    for ref in refs if isinstance(refs, list) else [refs]:
        if not isinstance(ref, dict):
            alerts.append('unstructured reference')
            continue
        page = str(ref.get('page'))
        quote = norm(ref.get('quote') or '')
        text = pages.get(page, '')
        start = text.find(quote) if quote else -1
        if start < 0:
            alerts.append('check page/quote: ' + page)
            continue
        spans.append(dict(page=page, quote=quote, start=start, end=start+len(quote),
                          context=text[max(0,start-65):start+len(quote)+65]))
        support.update(values(quote))
    statement = claim.get('claim', '')
    if not spans:
        alerts.append('no located text')
    for v in sorted(values(statement) - support):
        alerts.append('check value/unit: ' + v)
    return dict(statement=statement, spans=spans, alerts=alerts)


def review(path, evidence, paper):
    pages = {str(p['page']): norm(p['text']) for p in (paper or {}).get('pages', [])}
    records = {r['slide_number']: r for r in evidence.get('slides', [])}
    rows = []
    for n, slide in enumerate(Presentation(str(path)).slides, 1):
        rec = records.get(n, {})
        claims = [inspect_claim(c, pages) for c in rec.get('claims', [])]
        notes = slide.notes_slide.notes_text_frame if slide.has_notes_slide else None
        title = slide.shapes.title
        visible = [s.text for s in slide.shapes if s.has_text_frame]
        alerts = [a for c in claims for a in c['alerts']]
        if not claims:
            alerts.append('missing claims')
        if not notes or not notes.text.strip():
            alerts.append('missing notes')
        if rec.get('title') and norm(rec['title']) not in norm(' '.join(visible)):
            alerts.append('title/order mismatch')
        rows.append(dict(slide=n, role=rec.get('role'), title=title.text if title is not None else rec.get('title'),
                         claims=claims, notes=notes.text if notes else '', alerts=alerts))
    return dict(offsets='zero-based, exclusive end in NFKC whitespace-normalized page',
                scope='Lexical checks only. Review figures, attribution, polarity and inference manually.',
                review_pages=[r['slide'] for r in rows if r['alerts']], slides=rows)
