import json, re, sys

# Parseur du listing contentrewards.com/discover.
# Entree : le JSON persiste par get_page_text sur /discover (ou un .txt du meme contenu).
#   python parse_cr.py <chemin>
# Voir clipping/whop-campagnes.md pour la lecture des resultats.
if len(sys.argv) < 2:
    sys.exit("usage: python parse_cr.py <listing.json|listing.txt>")
p = sys.argv[1]
raw = open(p, encoding="utf-8").read()
try:
    data = json.loads(raw)
    txt = data[0]["text"] if isinstance(data, list) else data["text"]
except (json.JSONDecodeError, KeyError, TypeError):
    txt = raw

# normalise les espaces insecables utilises comme separateur de milliers
t = txt.replace("\u202f", " ").replace("\u00a0", " ")
lines = [l.rstrip() for l in t.split("\n")]

def num(s):
    return float(s.replace(" ", "").replace(",", "."))

def views(s):
    s = s.strip().replace(" ", "")
    m = re.match(r"^([\d.,]+)([KM]?)$", s)
    if not m: return None
    v = float(m.group(1).replace(",", "."))
    return v * {"": 1, "K": 1e3, "M": 1e6}[m.group(2)]

camps = []
for i, l in enumerate(lines):
    if l.strip() != "Join Campaign":
        continue
    # budget sur la ligne suivante : $X/$Y
    m = re.match(r"^\$([\d ]+)/\$([\d ]+)$", lines[i+1].strip()) if i+1 < len(lines) else None
    if not m:
        continue
    spent, total = num(m.group(1)), num(m.group(2))
    part = views(lines[i+2]) if i+2 < len(lines) else None
    mcpm = re.match(r"^\$([\d.,]+)/1K$", lines[i+3].strip()) if i+3 < len(lines) else None
    cpm = num(mcpm.group(1)) if mcpm else None

    # remonter pour le titre : derniere ligne non vide avant le bloc description
    title, brand, cat, age = None, None, None, None
    j = i - 1
    buf = []
    while j > 0 and len(buf) < 14:
        s = lines[j].strip()
        if s: buf.append((j, s))
        j -= 1
    # heuristique : titre = derniere ligne "longue" avant Join Campaign
    for idx, s in buf:
        if len(s) > 12 and not s.startswith("$") and s != "Join Campaign":
            title = s
            break
    camps.append(dict(title=title, spent=spent, total=total,
                      free=(1 - spent/total) if total else None,
                      part=part, cpm=cpm))

seen, uniq = set(), []
for c in camps:
    k = (c["title"], c["total"])
    if k in seen: continue
    seen.add(k); uniq.append(c)

def asc(s):
    return (s or "?").encode("ascii", "ignore").decode()

print(f"campagnes parsees : {len(uniq)}\n")

# ratio marge / concurrence : $ restants par participant
for c in uniq:
    c["reste"] = c["total"] - c["spent"]
    c["ratio"] = c["reste"] / c["part"] if c["part"] else 0

print("=== TOP 25 par $ restants x CPM (marge absolue) ===")
print(f"{'reste$':>9} {'%lib':>5} {'/100K':>7} {'part':>6} {'$/part':>7}  titre")
for c in sorted(uniq, key=lambda x: -x["reste"])[:25]:
    per100 = f"${c['cpm']*100:.0f}" if c["cpm"] else "?"
    print(f"{c['reste']:>9,.0f} {c['free']*100:>4.0f}% {per100:>7} {c['part']:>6.0f} {c['ratio']:>7.0f}  {asc(c['title'])[:56]}")

print("\n=== TOP 20 par CPM (taux brut) ===")
for c in sorted(uniq, key=lambda x: -(x["cpm"] or 0))[:20]:
    per100 = f"${c['cpm']*100:.0f}" if c["cpm"] else "?"
    print(f"{c['reste']:>9,.0f} {c['free']*100:>4.0f}% {per100:>7} {c['part']:>6.0f} {c['ratio']:>7.0f}  {asc(c['title'])[:56]}")

print("\n=== TOP 20 par $ restants / participant (moins de concurrence) ===")
for c in sorted(uniq, key=lambda x: -x["ratio"])[:20]:
    per100 = f"${c['cpm']*100:.0f}" if c["cpm"] else "?"
    print(f"{c['reste']:>9,.0f} {c['free']*100:>4.0f}% {per100:>7} {c['part']:>6.0f} {c['ratio']:>7.0f}  {asc(c['title'])[:56]}")

# marches non anglophones
print("\n=== marches non-US / non-anglophones reperes ===")
kw = ["french", "France", "Francais", "spanish", "Spanish", "Spain", "german", "Germany",
      "italian", "Italy", "brazil", "Brazil", "portug", "LATAM", "Latin", "europe", "Europe",
      "UK ", "India", "arab", "Arab", "japan", "Japan", "korea", "Korea"]
for c in uniq:
    t = c["title"] or ""
    if any(k in t for k in kw):
        per100 = f"${c['cpm']*100:.0f}" if c["cpm"] else "?"
        print(f"{c['reste']:>9,.0f} {c['free']*100:>4.0f}% {per100:>7} {c['part']:>6.0f}  {asc(t)[:70]}")

tot_reste = sum(c["reste"] for c in uniq)
print(f"\nbudget total encore ouvert sur les {len(uniq)} campagnes : ${tot_reste:,.0f}")
print(f"campagnes a plus de 80% libres : {sum(1 for c in uniq if c['free'] and c['free']>0.8)}")
