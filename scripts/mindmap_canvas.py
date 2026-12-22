#!/usr/bin/env python3
"""Build a subject Mind Map canvas (CANVAS mode) from lecture notes + atomic concept notes.

Layout: left-to-right mind map, split across both sides of the root.
    root (MOC) -> topic hubs -> lecture cards -> concept cards
Every card is a short `text` node (title, small tag line, short description) — never a
`file` embed, because embedding whole notes (with Mermaid diagrams) is what made the old
Exam Map canvases lag.

Usage:
    python3 mindmap_canvas.py --folder "MMU/Algo Note" --subject ALGO \
        [--spec SPEC.json] [--all] [--no-zones] [--out PATH]

SPEC.json (default: "{folder}/Canvas/{SUBJECT} - Mind Map.json", used if it exists)
    {
      "topics": [["Topic title", ["01", "02"]], ...],   # labels = text after "Lec " in the filename
      "desc":   {"<note name or topic title>": "short description", ...}
    }
    Keep it next to the canvas so re-runs keep the topics and hand-written descriptions.
    Missing descriptions fall back to the note's first sentence (lectures: the TLDR).
--all        include lectures with exam_weight: low (skipped by default)

Run from the vault root. Prints node / edge counts, any overlap or unresolved link, cards with no
hand-written description, and concept notes left off the map.
"""
import argparse, collections, glob, hashlib, json, os, re

p = argparse.ArgumentParser()
p.add_argument("--folder", required=True)
p.add_argument("--subject", required=True)
p.add_argument("--spec")
p.add_argument("--out")
p.add_argument("--all", action="store_true")
p.add_argument("--no-zones", action="store_true")
a = p.parse_args()

SUBJ = a.subject
OUT = a.out or os.path.join(a.folder, "Canvas", f"{SUBJ} - Mind Map.canvas")
SPEC_PATH = a.spec or os.path.join(a.folder, "Canvas", f"{SUBJ} - Mind Map.json")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


SPEC = json.loads(read(SPEC_PATH)) if os.path.exists(SPEC_PATH) else {}
DESC = SPEC.get("desc", {})


def fm(text):
    return text.split("---", 2)[1] if text.startswith("---") else ""


def field(front, key):
    m = re.search(rf"^{key}:\s*\"?(.+?)\"?\s*$", front, re.M)
    return m.group(1) if m else None


def kebab(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def make_ids(prefix, names):
    """One id per name. Names that kebab to nothing (Chinese) or to the same text
    (K-Means / K-Means++) get a short hash, so no two cards share an id."""
    groups = collections.defaultdict(list)
    for n in names:
        groups[kebab(n)].append(n)
    ids = {}
    for k, group in groups.items():
        # the name closest to its kebab form keeps the plain id
        group.sort(key=lambda n: (re.sub(r"\s+", "-", n.lower()) != k, n))
        for i, n in enumerate(group):
            h = hashlib.md5(n.encode("utf-8")).hexdigest()[:6]
            ids[n] = f"{prefix}-{k}" if k and i == 0 else f"{prefix}-{k}-{h}" if k else f"{prefix}-{h}"
    return ids


def unlink(s):
    return re.sub(r"\[\[(?:[^\]|]+\|)?([^\]]+)\]\]", r"\1", s)


def first_sentence(s, limit=120):
    s = re.sub(r"\*\*|__", "", unlink(s)).strip()
    m = re.match(r"(.+?[.!?。])(\s|$)", s)
    s = m.group(1) if m else s
    return s if len(s) <= limit else s[: limit - 1].rstrip() + "…"


def label_of(name):
    m = re.search(r"Lec (\S+) —", name)
    return m.group(1) if m else name


def sort_key(label):
    m = re.match(r"(\d+)(\D*)", label)
    return (int(m.group(1)), m.group(2)) if m else (999, label)


# ---- collect notes
lectures, skipped_low, off_map = {}, set(), []
lecture_paths = glob.glob(os.path.join(a.folder, "*.md")) + glob.glob(os.path.join(a.folder, "Lectures", "*.md"))
for path in lecture_paths:
    t = read(path)
    front = fm(t)
    if field(front, "type") != "lecture-notes" or field(front, "subject") != SUBJ:
        continue
    name = os.path.basename(path)[:-3]
    if not a.all and field(front, "exam_weight") == "low":
        skipped_low.add(name)
        continue
    lectures[name] = {"path": path, "text": t, "concepts": []}

for path in glob.glob(os.path.join(a.folder, "Concepts", "*.md")):
    t = read(path)
    front = fm(t)
    if field(front, "type") != "concept":
        continue
    parent = re.search(r"^parent:\s*\"?\[\[([^\]|]+)", front, re.M)
    if parent and parent.group(1) in lectures:
        lectures[parent.group(1)]["concepts"].append((os.path.basename(path)[:-3], t))
    elif not (parent and parent.group(1) in skipped_low):
        off_map.append(os.path.basename(path)[:-3])

if not lectures:
    raise SystemExit(f"No lecture notes with subject: {SUBJ} found in {a.folder}")

ordered = sorted(lectures, key=lambda n: sort_key(label_of(n)))
if SPEC.get("topics"):
    TOPICS = SPEC["topics"]
else:  # no topic layer requested: one hub per lecture would be noise, so use a single hub
    TOPICS = [[SUBJ, [label_of(n) for n in ordered]]]
by_label = {label_of(n): n for n in ordered}
if len(by_label) < len(ordered):
    raise SystemExit(f"Two lectures share a number: {[n for n in ordered if by_label[label_of(n)] != n]} — rename one")
missing = [l for _, ls in TOPICS for l in ls if l not in by_label]
if missing:
    raise SystemExit(f"Topic labels with no matching lecture: {missing}")
unplaced = [n for n in ordered if label_of(n) not in {l for _, ls in TOPICS for l in ls}]
if unplaced:
    print(f"warning: lectures not in any topic (left out): {unplaced}")


TOPIC_IDS = make_ids("topic", [t for t, _ in TOPICS])
LEC_IDS = make_ids("lec", ordered)
CONCEPT_IDS = make_ids("atomic", [c for l in lectures.values() for c, _ in l["concepts"]])


# ---- card text
def concept_card(name, t):
    front = fm(t)
    lvl = field(front, "level")
    star = " ⭐" if "exam-likely" in front else ""
    m = re.search(r"^# .+\n+(.+)", t.split("---", 2)[2], re.M)
    summary = DESC.get(name) or (first_sentence(m.group(1)) if m else "")
    tag = f"#level/{lvl}" if lvl else ""
    return f"**[[{name}]]**\n{tag}{star}\n\n{summary}".strip()


def lecture_card(name):
    t = lectures[name]["text"]
    m = re.search(r"> \[!note\] 5-second TLDR\n> (.+)", t)
    topic = name.partition(" — ")[2] or name
    summary = DESC.get(name) or (first_sentence(m.group(1), 150) if m else "")
    n = len(lectures[name]["concepts"])
    return f"### [[{name}|{topic}]]\n`Lec {label_of(name)}` · {n} concepts\n\n{summary}"


def est_h(text, w):
    per_line = int(w / 13)
    lines = sum(max(1, -(-len(l) // per_line)) if l else 0.6 for l in text.split("\n"))
    return int(lines * 26 + 50)


# ---- layout
X = {"root": 0, "topic": 400, "lec": 780, "concept": 1220}
W = {"root": 300, "topic": 280, "lec": 340, "concept": 340}
GAP_C, GAP_L, GAP_T = 24, 60, 120
nodes, edges = [], []
side = "right"


def xpos(kind):
    return X[kind] if side == "right" else W["root"] - X[kind] - W[kind]


def add(id_, kind, text, y, h, color=None):
    n = {"id": id_, "type": "text", "text": text, "x": xpos(kind), "y": int(y), "width": W[kind], "height": h}
    if color:
        n["color"] = color
    nodes.append(n)
    return n


def edge(f, t, s=None):
    s = s or side
    fs, ts = ("right", "left") if s == "right" else ("left", "right")
    edges.append({"id": f"e-{f}-{t}", "fromNode": f, "fromSide": fs, "toNode": t, "toSide": ts})


def weight(labels):
    return sum(max(1, len(lectures[by_label[l]]["concepts"])) for l in labels)


total, acc, cut = sum(weight(ls) for _, ls in TOPICS), 0, len(TOPICS)
for i, (_, ls) in enumerate(TOPICS):
    if len(TOPICS) > 1 and acc + weight(ls) / 2 > total / 2:
        cut = max(1, i)
        break
    acc += weight(ls)

ys, hubs = {"right": 0, "left": 0}, []
for ti, (title, labels) in enumerate(TOPICS):
    side = "right" if ti < cut else "left"
    y = ys[side]
    t_start, lec_nodes = y, []
    for label in labels:
        name = by_label[label]
        lid = LEC_IDS[name]
        l_start, c_nodes = y, []
        for cname, ct in sorted(lectures[name]["concepts"]):
            txt = concept_card(cname, ct)
            h = est_h(txt, W["concept"])
            c_nodes.append(add(CONCEPT_IDS[cname], "concept", txt, y, h))
            y += h + GAP_C
        l_end = y - GAP_C if c_nodes else y
        txt = lecture_card(name)
        h = est_h(txt, W["lec"])
        ly = (l_start + l_end) / 2 - h / 2 if c_nodes else y
        lec_nodes.append(add(lid, "lec", txt, ly, h, "5"))
        for c in c_nodes:
            edge(lid, c["id"])
        y = max(l_end, ly + h) + GAP_L
    tid = TOPIC_IDS[title]
    ttxt = f"## {title}\n{DESC.get(title, '')}".strip()
    h = est_h(ttxt, W["topic"]) + 10
    hubs.append((add(tid, "topic", ttxt, (t_start + y - GAP_L) / 2 - h / 2, h, "6"), side))
    for l in lec_nodes:
        edge(tid, l["id"])
    ys[side] = y + GAP_T

for sd in ("right", "left"):  # centre each side vertically on the root
    span = ys[sd] - GAP_T
    for n in nodes:
        if (n["x"] >= W["root"]) == (sd == "right"):
            n["y"] = int(n["y"] - span / 2)

side = "right"
moc = os.path.join(a.folder, f"{SUBJ} - MOC.md")
root_link = f"[[{SUBJ} - MOC|{SUBJ}]]" if os.path.exists(moc) else SUBJ
add("moc", "root", f"# {root_link}\nMind Map\n⭐ = exam-likely", -80, 160, "1")
for hub, sd in hubs:
    edge("moc", hub["id"], sd)

if not a.no_zones:
    zy = max(n["y"] + n["height"] for n in nodes) + 160
    for i, (zid, txt, col) in enumerate([
        ("zone-notes", "📝 Notes — write here as you revise", "3"),
        ("zone-confident", "✅ Confident — concepts I've nailed", "4"),
        ("zone-weak", "⚠️ Weak — review these", "1"),
    ]):
        nodes.append({"id": zid, "type": "text", "text": txt, "x": i * 560 - 690, "y": int(zy), "width": 520, "height": 320, "color": col})

# ---- checks
overlaps = [(m["id"], n["id"]) for i, m in enumerate(nodes) for n in nodes[i + 1:]
            if m["x"] < n["x"] + n["width"] and n["x"] < m["x"] + m["width"]
            and m["y"] < n["y"] + n["height"] and n["y"] < m["y"] + m["height"]]
names = {os.path.basename(f)[:-3] for f in glob.glob("**/*.md", recursive=True)}
unresolved = sorted({l for n in nodes for l in re.findall(r"\[\[([^|\]]+)", n["text"]) if l not in names})

placed = [by_label[l] for _, ls in TOPICS for l in ls]
cards = placed + [c for n in placed for c, _ in lectures[n]["concepts"]]
if SPEC.get("topics"):
    cards += [t for t, _ in TOPICS]
no_desc = [c for c in cards if not DESC.get(c, "").strip()]

os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump({"nodes": nodes, "edges": edges}, f, ensure_ascii=False, indent="\t")
print(f"wrote {OUT}: {len(nodes)} nodes, {len(edges)} edges, {os.path.getsize(OUT)} bytes")
print(f"overlaps: {overlaps or 'none'}; unresolved links: {unresolved or 'none'}")
print(f"cards without a hand-written description: {len(no_desc)}{' ' + str(no_desc) if no_desc else ''}")
print(f"concepts left off the map (parent is not a lecture note): {off_map or 'none'}")
