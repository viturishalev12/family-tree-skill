"""Build one self-contained HTML page (tree + map + timeline + stories + documents) from a family.json file.

  python build.py path/to/family.json                 -> family.html next to the json (full, for the family itself)
  python build.py path/to/family.json --share         -> family-share.html: living people keep only their name
  python build.py path/to/family.json --out page.html

The page makes no network requests. Images named in sources[].file and people[].photo are embedded
(paths are relative to the json file; a source may also list several pages in "files"). Pillow is optional: with it, large images are shrunk.
The script stops with a list of problems if the data breaks a rule (see references/data-format.md).
"""
import base64, datetime, io, json, mimetypes, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
GRADES = {"proven", "family", "probable", "possible", "open"}
ROLES = {"born", "lived", "worked", "married", "passed", "died", "buried"}
PRECISION = {"address", "neighbourhood", "site", "city", "country"}
RTL = {"he", "ar", "fa", "yi", "ur"}


def year(t):
    m = re.search(r"\d{4}", str(t or "")); return int(m[0]) if m else 0


def check(d):
    """Return (errors, warnings). Errors stop the build."""
    err, warn = [], []
    people = {p.get("id"): p for p in d.get("people", [])}
    sources = {s.get("id") for s in d.get("sources", [])}
    seen = set()
    for p in d.get("people", []):
        if not p.get("id"): err.append(f"a person has no id: {p.get('name')}")
        elif p["id"] in seen: err.append(f"two people share the id '{p['id']}'")
        seen.add(p.get("id"))
    name = lambda i: f"{i} ({people[i].get('name')})" if i in people else f"'{i}'"
    now = datetime.date.today().year
    if d.get("root") not in people: err.append(f"root '{d.get('root')}' is not a person id")
    if d.get("tree_style", "branches") not in ("branches", "fan"): err.append(f"tree_style '{d.get('tree_style')}' must be 'branches' or 'fan'")
    for p in d.get("people", []):
        if not p.get("name"): err.append(f"{p.get('id')}: no name")
        if "living" not in p: warn.append(f"{p.get('id')} {p.get('name')}: 'living' not set (true/false). Treated as living in --share")
        elif p["living"] is False and not p.get("died") and (not year(p.get("born")) or now - year(p.get("born")) < 110):
            warn.append(f"{p.get('id')} {p.get('name')}: marked not living, but no death is recorded and the birth is unknown or under 110 years ago. Check before sharing")
    def refs(where, grade, srcs, need=True):
        if grade not in GRADES: err.append(f"{where}: grade '{grade}' is not one of {sorted(GRADES)}")
        for s in srcs or []:
            if s not in sources: err.append(f"{where}: source '{s}' does not exist")
        docs = [s for s in srcs or [] if not str(s).startswith("F")]
        if grade == "proven" and not docs: err.append(f"{where}: 'proven' with no document (testimony ids, F..., do not count)")
        if grade == "proven" and len(docs) == 1: warn.append(f"{where}: 'proven' on a single document. Two independent documents are the rule; else use 'probable'")
        if need and grade in ("probable", "possible") and not srcs: warn.append(f"{where}: no source listed")
    nparents = {}
    for i, l in enumerate(d.get("links", [])):
        if l.get("type") == "parent":
            w = f"link {i + 1}, parent {name(l.get('parent'))} of {name(l.get('child'))}"
            for k in ("parent", "child"):
                if l.get(k) not in people: err.append(f"{w}: {k} '{l.get(k)}' is not a person id")
            nparents[l.get("child")] = nparents.get(l.get("child"), 0) + 1
        elif l.get("type") == "spouse":
            w = f"link {i + 1}, spouses {name(l.get('a'))} and {name(l.get('b'))}"
            for k in ("a", "b"):
                if l.get(k) not in people: err.append(f"{w}: {k} '{l.get(k)}' is not a person id")
        else: w = f"link {i + 1}"; err.append(f"{w}: type must be 'parent' or 'spouse'")
        refs(w, l.get("grade"), l.get("sources"))
    for c, n in nparents.items():
        if n > 2: err.append(f"{name(c)}: {n} parents listed, at most 2")
    for pl in d.get("places", []):
        w = f"place {pl.get('id')}"
        if not isinstance(pl.get("lat"), (int, float)) or not isinstance(pl.get("lon"), (int, float)): err.append(f"{w}: lat/lon missing"); continue
        if not (-90 <= pl["lat"] <= 90 and -180 <= pl["lon"] <= 180): err.append(f"{w}: lat/lon out of range (lat first, then lon?)")
        if pl.get("precision", "city") not in PRECISION: err.append(f"{w}: precision must be one of {sorted(PRECISION)}")
        for e in pl.get("people", []):
            if e.get("person") not in people: err.append(f"{w}: person '{e.get('person')}' does not exist")
            if e.get("role") not in ROLES: err.append(f"{w}: role '{e.get('role')}' is not one of {sorted(ROLES)}")
            refs(f"{w} / {e.get('person')}", e.get("grade"), e.get("sources"))
    for k in ("stories", "timeline"):
        for i, s in enumerate(d.get(k, [])):
            if s.get("grade"): refs(f"{k} {i}", s.get("grade"), s.get("sources"), need=False)
            for p in s.get("people", []):
                if p not in people: err.append(f"{k} {i}: person '{p}' does not exist")
    return err, warn


def image(path, width=1400):
    """Data URI of an image file; shrunk when Pillow is installed."""
    if not path.exists():
        print("  missing image:", path); return None
    try:
        from PIL import Image
        im = Image.open(path).convert("RGB"); im.thumbnail((width, 1800))
        buf = io.BytesIO(); im.save(buf, "WEBP", quality=74)
        return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()
    except ImportError:
        mime = mimetypes.guess_type(path.name)[0] or "image/jpeg"
        return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def share(d):
    """Living (or not marked) people keep their name and place in the tree, nothing else."""
    living = {p["id"] for p in d["people"] if p.get("living", True)}
    names = [p["name"] for p in d["people"] if p["id"] in living and len(p.get("name", "")) > 3]
    for p in d["people"]:
        if p["id"] in living:
            for k in ("born", "died", "years", "about", "kin", "photo", "aka", "sources"): p.pop(k, None)
            p["living"] = True
    for l in d.get("links", []):
        if {l.get("a"), l.get("b")} & living: l.pop("year", None)
    for pl in d.get("places", []):
        pl["people"] = [e for e in pl.get("people", []) if e.get("person") not in living]
    def about_living(s):   # listed in "people", or named in any of the texts
        text = " ".join(str(v) for v in s.values() if isinstance(v, str))
        return bool(set(s.get("people", [])) & living) or any(n in text for n in names)
    for k in ("stories", "timeline", "questions"):
        d[k] = [s for s in d.get(k, []) if not about_living(s)]
    for s in d.get("sources", []):
        if about_living(s):
            for k in ("file", "files", "quote", "url"): s.pop(k, None)
    return d


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args: sys.exit(__doc__)
    src = Path(args[0]).resolve()
    d = json.loads(src.read_text(encoding="utf-8"))
    err, warn = check(d)
    for w in warn: print("warning:", w)
    if err:
        for e in err: print("ERROR:", e)
        sys.exit(f"{len(err)} problem(s). Nothing was built.")
    is_share = "--share" in sys.argv
    if is_share: d = share(d)
    missing = 0
    for s in d.get("sources", []):
        imgs = [image(src.parent / f) for f in [s.get("file"), *s.get("files", [])] if f]
        missing += imgs.count(None)
        s["imgs"] = [i for i in imgs if i]
        if not s["imgs"]: del s["imgs"]
        s.pop("file", None); s.pop("files", None)
    for p in d.get("people", []):
        if p.get("photo"):
            p["img"] = image(src.parent / p["photo"], 400)
            if not p["img"]: missing += 1; del p["img"]
        p.pop("photo", None)
    lang = d.get("lang", "he")
    html = (HERE.parent / "assets" / "template.html").read_text(encoding="utf-8")
    geo = (HERE.parent / "assets" / "world.json").read_text(encoding="utf-8")
    data = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    title = d.get("title", "Family tree").replace("<", "").replace("&", "and")
    html = (html.replace("{{TITLE}}", title).replace("{{LANG}}", lang).replace("{{DIR}}", "rtl" if lang in RTL else "ltr")
            .replace("/*GEO*/null", geo.replace("</", "<\\/")).replace("/*DATA*/null", data))
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else src.with_name(src.stem + ("-share" if is_share else "") + ".html")
    out.write_text(html, encoding="utf-8")
    n = len(d.get("people", []))
    print(f"OK: {out} ({out.stat().st_size // 1024} KB), {n} people, {len(d.get('places', []))} places, {len(d.get('sources', []))} sources" + (", share copy" if is_share else "")
          + (f". {missing} image file(s) were not found and are missing from the page" if missing else ""))


if __name__ == "__main__":
    main()
