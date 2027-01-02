#!/usr/bin/env python3
"""Assemble a local self-contained lecture. Python 3.9+, standard library only."""
import argparse
import base64
import html
import json
import re
from functools import lru_cache
from pathlib import Path

KIT = Path(__file__).resolve().parent
ROOT = KIT.parent


def data_url(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


@lru_cache(None)
def guide(lab):
    return (ROOT / f"labs/lab{int(lab)}.md").read_text(encoding="utf-8")


@lru_cache(None)
def lab_blocks(lab):
    md = guide(lab)
    # The gif links are stable identifiers for the text blocks following them.
    blocks = dict(re.findall(rf"images/lab{lab}-([\w-]+)\.gif\)\s+```text\n(.*?)\n```", md, re.S))
    # Exercises have a numbered solution instead of a recording.
    practice = md.partition("## โจทย์ฝึก\n")[2].split("\n## ", 1)[0]
    for entry in re.split(r"(?m)(?=^\*\*ข้อ \d+\*\*)", practice):
        question = re.match(r"\*\*ข้อ (\d+)\*\*", entry)
        result = re.search(r"```text\n(.*?)\n```", entry, re.S)
        if question and result:
            blocks["p" + question[1]] = result[1]
    return blocks


def directory_prompt(spec, first_command):
    """Read the cd preceding this command in the corresponding guide step."""
    lab, block = spec.split(":")[0].split("/")
    before = guide(lab).split(f"images/lab{int(lab)}-{block}.gif)", 1)[0]
    lines = re.findall(r"```bash\n(.*?)\n```", before, re.S)[-1].splitlines()
    pos = lines.index(first_command[2:])
    require(pos > 0 and lines[pos-1].startswith("cd "), f"No matching cd for {spec}")
    return "$ " + lines[pos-1]


def transcript(spec, keep=None):
    key, _, select = spec.partition(":")
    lab, block = key.split("/")
    raw = lab_blocks(int(lab))[block]
    records = re.split(r"\n(?=\$ )", raw)
    if not all(s.startswith("$ ") for s in records):
        raise ValueError(f"Expected $ prompts in {spec}")
    if select:
        indices = [int(n) - 1 for n in select.split(",")]
        if min(indices) < 0 or indices != sorted(set(indices)):
            raise ValueError(spec)
        records = [records[n] for n in indices]
    raw = "\n".join(records)
    if keep is None:
        return raw
    lines = raw.split("\n")
    if not keep or keep != sorted(set(keep)) or keep[0] != 1:
        raise ValueError(f"keep must contain ascending line numbers starting with 1 in {spec}")
    return "\n".join(lines[n-1] for n in keep)


def require(test, message):
    if not test:
        raise ValueError(message)


def fields(obj, *keys):
    for key in keys:
        require(obj.get(key), f"Missing {key}")


def sources(item, images):
    """Resolve assets at build time. No Markdown, HTML or network needed at runtime."""
    if "image" in item:
        name = item["image"]
        fields(item, "alt")
        require(name == Path(name).name, "Use a filename from img/")
        mime = {".jpg": "image/jpeg", ".png": "image/png"}[Path(name).suffix]
        if name not in images:
            images[name] = data_url(ROOT / "img" / name, mime)
    if "run" in item:
        require("snippet" not in item, "Choose run or snippet")
        item["text"] = transcript(item["run"], item.get("keep"))
        if item.get("cd"):
            prompt = directory_prompt(item["run"], item["text"].splitlines()[0])
            item["text"] = prompt + "\n" + item["text"]
        for term in item.get("focus", []):
            require(term and term in item["text"], f"Missing focus {term}")
    if "snippet" in item:
        # Some setup commands (e.g. Docker and LAB 7 step 3ก) have no recorded output.
        lab, lang, selection = item["snippet"].split("/")
        require(lang in ("powershell", "bash"), "Expected powershell or bash")
        md = guide(lab)
        blocks = re.findall(rf"```{lang}\n(.*?)\n```", md, re.S)
        indices = [int(n) for n in selection.split(",")]
        require(0 < min(indices) and indices == sorted(set(indices)), "Invalid snippet indices")
        item["code"] = "\n".join(blocks[n-1] for n in indices)
    for obj in item.get("gallery", []):
        fields(obj, "image")
        sources(obj, images)
    for label, url in item.get("links", []):
        require(label and re.fullmatch(r"https?://[^\s]+", url), f"Invalid link {url}")


def check_nodes(nodes):
    require(1 <= len(nodes) <= 6, "Use 1–6 commits")
    for node in nodes:
        fields(node, "message")
        if "hash" in node:
            require(re.fullmatch(r"[a-f0-9]{7,40}", node["hash"]), "Invalid commit hash")


def tokens(panel, state):
    value = panel["states"][state]
    if isinstance(value, list):
        require(2 <= len(value) <= 4, "Expected [file, label, number?, title?]")
        return []
    fields(value, "file", "stat")
    if "theme" in value:
        require(value["theme"] in ("work", "git", "dvc"), "Invalid state theme")
    items = value.get("items", [])
    require(len(items) <= 3 and len(set(items)) == len(items), "Use up to three distinct objects")
    for key in items:
        require(re.fullmatch(r"(ticket|bag):[A-Za-z0-9!?-]{1,3}", key), f"Invalid object {key}")
    return items


def check_walk(page):
    panels = page["panels"]
    count = len(panels)
    require(2 <= count <= 4, "A walk needs 2–4 panels")
    for panel in panels:
        fields(panel, "states", "symbol", "label")
        require(panel["theme"] in ("work", "git", "dvc"), "Invalid panel theme")
        for state in panel["states"]:
            require(re.fullmatch(r"[a-zA-Z0-9_-]+", state), f"Invalid state {state}")
            tokens(panel, state)
    if "nodes" in page:
        check_nodes(page["nodes"])
    previous = None
    for step in page["steps"]:
        if step.get("as") == "story":
            previous = None
            continue
        fields(step, "phase", "title", "note", "run")
        require(len(step["io"]) == len(step["locations"]) == count, "Missing location or io")
        require(not set(step["io"]) - {"card","cache","check","r","w","rw","blocked","move","-"},
                f"Unknown io in {step['title']}")
        if "nodes" in page:
            require(1 <= step["head"] <= len(page["nodes"]), "Invalid HEAD")
        current = [tokens(panel, state) for panel, state in zip(panels, step["locations"])]
        for src, dst, key in step.get("moves", []):
            require(1 <= src <= count and 1 <= dst <= count and src != dst, "Invalid move")
            require(previous and key in previous[src-1] and key in current[dst-1],
                    f"{key} needs a previous source and a current destination")
            require(step["io"][src-1] in ("r","rw","card","cache","move","check")
                    and step["io"][dst-1] in ("w","rw"), "Move must read then write")
        previous = current


def check_files(page):
    files = page["files"]
    require(len(files) == 2, "Compare two files")
    for f in files:
        fields(f, "title", "author", "run")
        lines = f["text"].split("\n")
        require(not any(s.startswith("$ ") for s in lines[1:]), "Select one file listing")
        f["lines"] = lines[1:]
    for step in page["steps"]:
        fields(step, "matches", "note")
        for a, b, term in step["matches"]:
            require(a != b and term, "Select two different lines")
            for side, line in (a, b):
                require(side in (1, 2) and line >= 1 and term in files[side-1]["lines"][line-1],
                        f"Missing match {term} at {side}.{line}")


def check_pipeline(step):
    fields(step, "status", "note", "title")
    count = len(step["status"])
    require(1 <= count <= 3 and set(step["status"]) <= {"run","skip","cached","fail","wait"},
            "Use one state per stage in pipeline order")
    edges = {"prepare.py", "raw.csv", "train.csv", "test.csv"}
    if count >= 2:
        edges.update(("train.py", "model.joblib"))
        if step.get("params", True):
            edges.add("k")
    if count == 3:
        edges.update(("evaluate.py", "metrics.json"))
    require(set(step.get("cause", [])) <= edges, "Unknown pipeline edge")


def check_story(step):
    if "pairs" in step:
        fields(step, "title", "pairs")
        for symbol, label, note in step["pairs"]:
            require(symbol and label and note, "Expected an icon, a label and a description")
        return
    fields(step, "note")
    if "bars" in step:
        fields(step, "caption", "unit")
        require(len(step["bars"]) >= 2 and all(v > 0 for _, v in step["bars"]), "Invalid bars")


def compile_page(page, images):
    kind = page["type"]
    fields(page, "title")
    beats = []
    intro = page.pop("intro", None)
    if intro:
        fields(intro, "title", "subtitle")
        sources(intro, images)
        beats.append(dict(kind="divider", **intro))
    lead = page.pop("lead", None)
    if lead:
        check_story(lead)
        sources(lead, images)
        beats.append(dict(kind="story", **lead))
    sources(page, images)
    for item in page.get("steps", []) + page.get("files", []):
        sources(item, images)
    if kind in ("story", "resources", "walk", "pipeline", "files", "lab"):
        fields(page, "steps")
        if kind == "story" and "gallery" in page:
            replies = [s for s in page["steps"] if "shown" in s]
            require([s["shown"] for s in replies] == list(range(1, len(page["gallery"]) + 1)),
                    "Reveal one reply per illustration, in order")
            for item in page["gallery"] + replies:
                fields(item, "title")
        if kind == "walk":
            check_walk(page)
        if kind == "files":
            check_files(page)
        for step in page.pop("steps"):
            if kind == "story" or (kind in ("pipeline", "walk") and step.get("as") == "story"):
                check_story(step)
                beats.append(dict(kind="story", **step))
                continue
            if kind == "resources":
                fields(step, "title")
                require(bool(step.get("run")) != bool(step.get("links")), "Supply run or links")
            if kind == "pipeline":
                check_pipeline(step)
            if kind == "lab":
                fields(page, "lab")
                fields(step, "title", "step", "role")
                require(bool(step.get("run")) != bool(step.get("snippet")), "Use one run or snippet")
                require((step.get("run") or step["snippet"]).split("/")[0] == str(page["lab"]),
                        "Wrong lab for this step")
                if "question" in step:
                    fields(step, "run", "answer", "solutionHint")
                    guess = dict(step, kind=kind, asking=True)
                    if "beforeHead" in step:
                        guess["head"] = step.pop("beforeHead")
                        require(1 <= guess["head"] <= len(step.get("nodes") or page["nodes"]),
                                "Invalid HEAD before running")
                    guess["text"] = "\n".join(s for s in step["text"].split("\n") if s.startswith("$ "))
                    beats.append(guess)
                    step.update(hint=step.pop("solutionHint"), reveal=True)
                else:
                    fields(step, "note")
            beats.append(dict(kind=kind, **step))
    elif kind == "commits":
        if "tracks" in page:
            require(len(page["tracks"]) == 2, "Expected two tracks")
            for track in page["tracks"]:
                check_nodes(track["nodes"])
                fields(track, "title")
                require(1 <= track["head"] <= len(track["nodes"]), "Invalid track HEAD")
            beats.append(dict(kind=kind, hint=page["hint"]))
        else:
            check_nodes(page["nodes"])
            for n, node in enumerate(page["nodes"], 1):
                beats.append(dict(kind=kind, count=n, head=n, hint=node["hint"], note=node.get("note")))
    elif kind == "predict":
        if "reference" in page:
            ticket = transcript(page["reference"])
            md5 = re.search(r"md5: ([0-9a-f]{32})", ticket)[1]
            page.update(hash=md5, stub=["บัตรรับฝาก", "md5", md5],
                        solutionNotes=[[md5[:2], "ชื่อโฟลเดอร์"], [md5[2:8]+"…", "ชื่อไฟล์"]])
        beats.extend([dict(kind=kind, hint=page["hint"]), dict(kind=kind, hint=page["solutionHint"], reveal=True)])
    elif kind == "quiz":
        fields(page, "items")
        beats.append(dict(kind=kind, shown=0, hint=page["hint"]))
        for n, item in enumerate(page["items"], 1):
            fields(item, "question", "answer", "hint")
            beats.append(dict(kind=kind, shown=n, hint=item["hint"]))
    else:
        if kind == "compare":
            require(2 <= len(page["options"]) <= 3, "Compare two or three options")
            for option in page["options"]:
                fields(option, "title", "points")
                sources(option, images)
        elif kind == "history":
            fields(page, "events", "links", "note")
        elif kind in ("commands", "decision", "labmap"):
            fields(page, "rows")
        elif kind in ("cover", "figure"):
            fields(page, "image", "subtitle" if kind == "cover" else "captions")
        elif kind == "divider":
            fields(page, "subtitle")
        else:
            raise ValueError(f"Unknown component {kind}")
        beats.append(dict(kind=kind, hint=page["hint"]))
    require(beats and all(b["hint"].strip() for b in beats), "Missing hint")
    page["beats"] = beats


def sections(page, deck, previous):
    if page["type"] == "cover":
        return "cover", None
    if page["type"] == "labmap":
        page["part"] = "lab"
    if "part" in page:
        require(page["part"] in ("lab", "theory") and "topic" not in page and "lab" not in page,
                "Use part, topic or lab")
        scope = (page["part"], None)
    else:
        require(("topic" in page) != ("lab" in page), "Choose topic or lab")
        lab = "lab" in page
        scope = ("lab", page["lab"]) if lab else ("theory", page["topic"])
        start = deck["firstLab"] if lab else 1
        require(start <= scope[1] < start + len(deck["labs" if lab else "theory"]), "Unknown section")
        if scope != previous:
            require(page["beats"][0]["kind"] == "divider", "New topics and LABs need a divider or intro")
    if previous and previous[0] == "lab":
        require(scope[0] == "lab", "Theory must precede LAB")
    return scope


def resolve_links(deck):
    targets = {}
    for n, page in enumerate(deck["pages"], 1):
        if "id" in page:
            require(page["id"] not in targets, "Duplicate page id")
            targets[page["id"]] = (n, page)
    for page in deck["pages"]:
        if page["type"] != "labmap":
            continue
        require(len(page["rows"]) == len(deck["labs"]), "Supply one link per LAB")
        page["targets"] = []
        for row in page["rows"]:
            key, beat = row[0], row[1] if len(row) > 1 else 1
            require(key in targets, f"Unknown page id {key}")
            n, dest = targets[key]
            require("lab" not in dest and dest.get("part") != "lab" and 1 <= beat <= len(dest["beats"]),
                    f"Expected a theory beat in {key}")
            page["targets"].append([n, beat, dest["title"]])


def build(week):
    folder = ROOT / week
    deck = json.loads((folder / "deck.json").read_text(encoding="utf-8"))
    deck.update(week=deck.get("week", "05–06" if week == "samples" else week[-2:]), images={}, pages=[])
    previous = None
    for src in sorted((folder / "pages").glob("*.json")):
        try:
            page = json.loads(src.read_text(encoding="utf-8"))
            compile_page(page, deck["images"])
            previous = sections(page, deck, previous)
            deck["pages"].append(page)
        except Exception as exc:
            raise ValueError(f"{src.name}: {exc}") from exc
    if not deck["pages"]:
        raise SystemExit(f"No page files in {folder}/pages")
    resolve_links(deck)
    fonts = ""
    for name, weight, file in [("Mitr",500,"Face-500"),("Mitr",700,"Face-700"),("Space Mono",700,"Code-600")]:
        url = data_url(ROOT / f"fonts/{file}.ttf", "font/ttf")
        fonts += f'@font-face{{font-family:"{name}";font-weight:{weight};src:url("{url}") format("truetype")}}\n'
    licenses = "\n".join(f.read_text(encoding="utf-8") for f in sorted((ROOT / "fonts").glob("*OFL.txt")))
    parts = {
        "title": html.escape(f'Week {deck["week"]} · {deck["title"]}'),
        "css": fonts + "\n".join((KIT / file).read_text(encoding="utf-8") for file in ("deck.css", "lessons.css")),
        "data": json.dumps(deck, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c"),
        "js": (KIT / "deck.js").read_text(encoding="utf-8"),
        "licenses": html.escape(licenses),
    }
    template = (KIT / "deck.html").read_text(encoding="utf-8")
    result = re.sub(r"@@(\w+)@@", lambda m: parts[m[1]], template)
    out = folder / "index.html" if week == "samples" else ROOT / f"{week.capitalize()}_DVC_Slides.html"
    out.write_text(result, encoding="utf-8")
    print(f'{out.name} · {len(deck["pages"])} pages · {sum(len(p["beats"]) for p in deck["pages"])} beats')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("week", choices=["week05", "week06", "samples"])
    build(parser.parse_args().week)
