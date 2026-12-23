"""Writes data/listening.json and data/reading.json for IELTS 11 | MOCK TEST 14.

Listening: Part 1 Recent Actual Test 7, Test 3 (hot air balloon trip); Part 2 Actual Test Vol 7 Test 9 (Richlands
station); Part 3 Recent Actual Test 7, Test 1 (volcanoes); Part 4 Actual Test 24 (meteorology).
Reading: William Gilbert and Magnetism; Leaf-cutting Ants and Fungus; The New Zealand writer Margaret Mahy.
The passage text and the reading questions are in _generator/passages_src.json and are used word for word.

Run:  python -X utf8 -I _generator/make_data.py
The answer key is NOT here: it lives on the portal's server (apps-script/src/mockBank.ts).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Passage text, questions and options only: no answers in this file.
SRC = json.loads((ROOT / "_generator" / "passages_src.json").read_text(encoding="utf8"))


def group(kind, a, b, instr, **more):
    head = "Questions %d and %d" % (a, b) if kind == "multi" and b == a + 1 else "Questions %d–%d" % (a, b)
    return dict(type=kind, **{"from": a, "to": b}, head=head, instr=instr, **more)


def items(start, texts):
    return [{"n": start + i, "t": t} for i, t in enumerate(texts)]


def lines(*pairs):
    return [{"k": k, "t": t} for k, t in pairs]


def mcq_item(n, q, *opts):
    return {"n": n, "q": q, "options": dict(zip("ABCD", opts))}


# ---------------------------------------------------------------- Listening
p1 = [group("notes", 1, 10,
            ["Complete the notes below.", "Write **ONE WORD AND/OR A NUMBER** for each answer."],
            lines=lines(
                ("title", "Enquiries on Hot Air Balloon Trip"),
                ("p", "The lowest price: £ [[1]] per person"),
                ("p", "Each participant will be given a free [[2]] at the end of the flight."),
                ("p", "The exact date can only be booked [[3]]."),
                ("p", "The balloon can fly a maximum height of [[4]] metres."),
                ("p", "There are no flights at [[5]]."),
                ("p", "The best time of year to go is in [[6]]."),
                ("p", "Flights may be cancelled because of bad weather, e.g. [[7]]."),
                ("p", "It is advised to wear a jacket and a [[8]]."),
                ("p", "There is no [[9]] restriction for adults."),
                ("p", "Participants must be able to [[10]] throughout the flight."),
            ))]

p2 = [
    group("box", 11, 15, ["Which change is proposed for each of the following problem areas?",
                          "Choose **FIVE** answers from the box and write the correct letter, **A–G**, next to questions 11–15."],
          boxTitle="Proposed changes",
          options={"A": "improve the road surface", "B": "add flowering plants", "C": "provide more bus stops",
                   "D": "plant native trees", "E": "create new grassy areas", "F": "build a noise barrier",
                   "G": "install traffic lights"},
          items=items(11, ["Shared access paths", "Highway", "Housing estate", "Local roads", "Picnic area"])),
    group("select", 16, 20, ["Label the plan below.",
                             "Write the correct letter, **A–H**, next to the questions 16–20."],
          img="img/plan-richlands-station.png", imgAlt="Plan of Richlands station with places marked A to H",
          letters=list("ABCDEFGH"),
          items=items(16, ["Park 'n' ride car park", "Bus interchange", "Bicycle lockers", "Showers", "Lift"])),
]

p3 = [
    group("box", 21, 25, ["What did the students say about each of the following volcanoes for their presentation?",
                          "Choose **FIVE** answers from the box and write the correct letter, **A–G**, next to Questions 21–25."],
          boxTitle="Comment",
          options={"A": "need more photos to support", "B": "repeat other people's studies",
                   "C": "inaccurate information", "D": "need first-hand material", "E": "need more details",
                   "F": "no need to talk about it", "G": "check again"},
          items=items(21, ["shield volcanoes", "stratovolcanoes", "rhyolite caldera complexes",
                           "monogenetic fields", "cinder cones"])),
    group("mcq", 26, 30, ["Choose the correct letter, **A**, **B** or **C**."], items=[
        mcq_item(26, "In Erica's view, what is wrong with Ian's last presentation?", "He did not read loud enough.",
                 "He did not understand the main reason.", "He did not provide enough evidence."),
        mcq_item(27, "What materials do the students agree to add to their presentation?", "a complete documentary",
                 "photographs included in the handouts", "Internet video clips"),
        mcq_item(28, "By using extinct and dormant volcanoes, the students try to",
                 "distinguish between scientific and popular terms.",
                 "distinguish between two different types of volcanoes.",
                 "distinguish whether an eruption is about to happen."),
        mcq_item(29, "What did the professor say about Erica's last presentation?",
                 "She carried out an in-depth discussion with other students.", "She did not provide sufficient data.",
                 "She did not fully develop a personal point."),
        mcq_item(30, "The students both agree that volcanoes", "haven't caused disastrous outcomes.",
                 "cannot help to reshape the landscape.", "are not fully recognised for their values."),
    ]),
]

p4 = [group("notes", 31, 40, ["Write **ONE WORD ONLY** in each gap."],
            lines=lines(
                ("title", "Meteorology"),
                ("b", "Elements which produce weather:"),
                ("sb", "[[31]]"),
                ("sb", "troposphere"),
                ("sb", "water vapour"),
                ("sb", "[[32]]"),
                ("b", "Different types of cloud formation:"),
                ("sb", "cumulus is a low cloud layer with white color and [[33]] shape"),
                ("sb", "stratus is a grey cloud with [[34]] appearance"),
                ("sb", "[[35]] is considered as ground clouds"),
                ("sb", "Cirrus is a high cloud layer with wispy, [[36]] shape"),
                ("sb", "cumulonimbus is the highest cloud layer, connected to the troposphere to [[37]] hailstones, "
                       "heavy rain, tornadoes, etc."),
                ("b", "Old assumption: large dust particles —> bigger [[38]] —> more rain"),
                ("b", "New research: more dust ------> less rain (because water too dispersed to form [[39]]"),
                ("b", "Conclusion: loss of topsoil in nearby areas —> progressive [[40]] of deserts"),
            ))]

listening = {"parts": [{"n": n, "title": "Part %d" % n, "audio": "audio/part%d.mp3" % n, "groups": g}
                       for n, g in enumerate((p1, p2, p3, p4), 1)]}


# ---------------------------------------------------------------- Reading
def md(runs):
    """Source runs to text, with **bold** kept."""
    out = ""
    for r in runs:
        if "gap" in r:
            out += "[[%d]]" % r["gap"]
        elif r.get("b") and r["t"].strip():
            out += "**%s**" % r["t"]
        else:
            out += r["t"]
    return out.replace("\t", " ")


def plain(runs):
    return "".join(r["t"] for r in runs)


def convert(g):
    a, b = g["numbers"][0], g["numbers"][-1]
    instr = [md(p["runs"]) for p in g["intro"]]
    kind = g["type"]
    if kind == "headings":
        return group("box", a, b, instr, boxTitle="List of Headings",
                     options={o["key"]: plain(o["runs"]) for o in g["options"]["list"]},
                     items=[{"n": q["n"], "t": plain(q["stem"])} for q in g["questions"]])
    if kind in ("tfng", "ynng"):
        legend = [[plain(p["runs"][:1]), plain(p["runs"][1:]).strip()] for p in g["intro"]
                  if plain(p["runs"][:1]) in g["choices"]]
        head = [md(p["runs"]) for p in g["intro"] if plain(p["runs"][:1]) not in g["choices"]]
        return group("tfng", a, b, head, legend=legend, labels=g["choices"],
                     items=[{"n": q["n"], "t": plain(q["stem"])} for q in g["questions"]])
    if kind == "multi":
        return group("multi", a, b, instr, prompt=plain(g["stem"]),
                     options={o["key"]: plain(o["runs"]) for o in g["options"]})
    if kind == "match" and g.get("options"):
        return group("box", a, b, instr, options={o["key"]: plain(o["runs"]) for o in g["options"]["list"]},
                     items=[{"n": q["n"], "t": plain(q["stem"])} for q in g["questions"]])
    if kind == "match":
        return group("select", a, b, instr, letters=g["letters"],
                     items=[{"n": q["n"], "t": plain(q["stem"])} for q in g["questions"]])
    if kind == "mcq":
        return group("mcq", a, b, instr, items=[
            {"n": q["n"], "q": plain(q["stem"]), "options": {o["key"]: plain(o["runs"]) for o in q["options"]}}
            for q in g["questions"]])
    if kind == "bank":
        opts = {o["key"]: plain(o["runs"]) for o in g["options"]["list"]}
        text = []
        for p in g["content"]:
            heading = all(r.get("b") for r in p["runs"])
            text.append("## " + plain(p["runs"]) if heading else md(p["runs"]))
        return group("summary", a, b, instr, options=opts, letters=list(opts), text="\n".join(text))
    raise SystemExit("unknown source group " + kind)


def passage(n):
    p = SRC[n - 1]
    paras = [{"l": q.get("letter") or "", "t": plain(q["runs"])} for q in p["body"]]
    return {"n": n, "title": plain(p["title"]), "sub": "", "paras": paras,
            "groups": [convert(g) for g in p["groups"]]}


reading = {"passages": [passage(1), passage(2), passage(3)]}


def numbers(groups):
    out = []
    for g in groups:
        out += list(range(g["from"], g["to"] + 1))
    return out


assert numbers([g for p in listening["parts"] for g in p["groups"]]) == list(range(1, 41))
assert numbers([g for p in reading["passages"] for g in p["groups"]]) == list(range(1, 41))

for name, data in (("listening", listening), ("reading", reading)):
    (ROOT / "data" / (name + ".json")).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf8")
    print(name, "ok")
