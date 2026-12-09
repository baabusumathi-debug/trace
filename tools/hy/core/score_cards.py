#!/usr/bin/env python3
"""score_cards.py <deck_all.json> <library.json> <attempts.json> <real_extra.json> <out_scores.json>
Rank existing HY cards by the questions that land on them (TF-IDF match), weighted:
real NEET item 6 · each GT/mock paper appearance 1 · topic-module appearance 0.3 · Naven lost or guessed it +1.5.
No card text is changed; this only decides which cards go into the core cut."""
import json, re, sys, collections
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
D = json.load(open(sys.argv[1])); L = json.load(open(sys.argv[2])); A = json.load(open(sys.argv[3]))['rows']
extra = json.load(open(sys.argv[4]))
K = lambda s: re.sub(r'\W+', '', s.lower())[:160]
naven = collections.defaultdict(list)
for r in A:
    if r['naven']: naven[K(r['stem'])].append(r['naven'])
cards = [(s['section']['code'], c) for s in D['sections'] for b in s['blocks'] for c in b['cards']]
def ctext(c):
    a = c['a'] if isinstance(c['a'], str) else json.dumps(c['a'], ensure_ascii=False)
    return ' '.join([c['title'], c['title'], c.get('q', ''), a, c.get('click', '') or '', json.dumps(c.get('trap'), ensure_ascii=False)])
def keytext(q):
    opts = q.get('options') or []; k = (q.get('key') or '').strip()
    ans = ''
    if len(k) == 1 and opts:
        i = 'ABCD'.find(k.upper())
        if 0 <= i < len(opts): ans = opts[i]
    return q['stem'] + ' ' + ans + ' ' + ans
items = []
for q in L:
    gm = sum(1 for p in q['papers'] if re.search(r'Grand_Test|GT_|Mock|AIM', p, re.I) and 'Recall' not in p)
    mod = sum(1 for p in q['papers'] if not re.search(r'Grand_Test|GT_|Mock|AIM|Recall', p, re.I))
    w = gm + 0.3 * mod + (6 if 'real_neet_recall' in q['kinds'] else 0)
    nv = naven.get(K(q['stem']), [])
    if any(x in ('w', 'wg', 'b', 'rg') for x in nv): w += 1.5
    items.append(dict(text=keytext(q), w=w, real='real_neet_recall' in q['kinds'], label=q['stem'][:90]))
for t in extra:
    items.append(dict(text=t, w=6, real=True, label=t[:90]))
vec = TfidfVectorizer(stop_words='english', ngram_range=(1, 2), min_df=1, sublinear_tf=True)
X = vec.fit_transform([ctext(c) for _, c in cards] + [i['text'] for i in items])
C, Q = X[:len(cards)], X[len(cards):]
S = cosine_similarity(Q, C)
score = collections.Counter(); real = collections.Counter(); nq = collections.Counter(); ex = collections.defaultdict(list)
for i, it in enumerate(items):
    j = S[i].argmax(); s = S[i, j]
    if s < (0.08 if it['real'] else 0.16): continue   # not about anything in this deck (real NEET items get a looser bar)
    cid = cards[j][1]['id']; score[cid] += it['w'] * min(1.0, s / 0.3); nq[cid] += 1
    if it['real']: real[cid] += 1
    if len(ex[cid]) < 3: ex[cid].append(it['label'])
out = [dict(id=c['id'], sec=sec, title=c['title'], type=c['type'], plus=c.get('plus'), score=round(score[c['id']], 2),
            real=real[c['id']], questions=nq[c['id']], examples=ex[c['id']]) for sec, c in cards]
json.dump(out, open(sys.argv[5], 'w'), ensure_ascii=False, indent=1)
for o in sorted(out, key=lambda o: -o['score'])[:12]: print(o['id'], o['score'], o['real'], o['questions'], o['title'][:60])
print('cards with no question:', sum(1 for o in out if o['questions'] == 0), 'of', len(out))
