"""Build one self-contained HTML page (tree + map + timeline + stories + documents) from a family.json file.

  python build.py path/to/family.json                 -> family.html next to the json (full, for the family itself)
  python build.py path/to/family.json --share         -> family-share.html: living people keep only their name
  python build.py path/to/family.json --out page.html

The page makes no network requests. Images named in sources[].file and people[].photo are embedded
(paths are relative to the json file). Pillow is optional: with it, large images are shrunk.
The script stops with a list of problems if the data breaks a rule (see references/data-format.md).
"""
import base64, io, json, mimetypes, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
GRADES = {"proven", "family", "probable", "possible", "open"}
ROLES = {"born", "lived", "worked", "married", "passed", "died", "buried"}
PRECISION = {"address", "neighbourhood", "site", "city", "country"}


def check(d):
    """Return (errors, warnings). Errors stop the build."""
    err, warn = [], []
    people = {p.get("id"): p for p in d.get("people", [])}
    sources = {s.get("id") for s in d.get("sources", [])}
    if len(people) != len(d.get("people", [])): err.append("two people share an id, or a person has no id")
    if d.get("root") not in people: err.append(f"root '{d.get('root')}' is not a person id")
    for p in d.get("people", []):
        if not p.get("name"): err.append(f"{p.get('id')}: no name")
        if "living" not in p: warn.append(f"{p.get('id')} {p.get('name')}: 'living' not set (true/false). Treated as living in --share")
    def refs(where, grade, srcs, need=True):
        if grade not in GRADES: err.append(f"{where}: grade '{grade}' is not one of {sorted(GRADES)}")
        for s in srcs or []:
            if s not in sources: err.append(f"{where}: source '{s}' does not exist")
        if grade == "proven" and len(srcs or []) < 1: err.append(f"{where}: 'proven' with no source")
        if grade == "proven" and len(srcs or []) == 1: warn.append(f"{where}: 'proven' on a single source. Two independent sources are the rule; else use 'probable'")
        if need and grade in ("probable", "possible") and not srcs: warn.append(f"{where}: no source listed")
    nparents = {}
    for i, l in enumerate(d.get("links", [])):
        w = f"link {i}"
        if l.get("type") == "parent":
            for k in ("parent", "child"):
                if l.get(k) not in people: err.append(f"{w}: {k} '{l.get(k)}' is not a person id")
            nparents[l.get("child")] = nparents.get(l.get("child"), 0) + 1
        elif l.get("type") == "spouse":
            for k in ("a", "b"):
                if l.get(k) not in people: err.append(f"{w}: {k} '{l.get(k)}' is not a person id")
        else: err.append(f"{w}: type must be 'parent' or 'spouse'")
        refs(w, l.get("grade"), l.get("sources"))
    for c, n in nparents.items():
        if n > 2: err.append(f"{c}: {n} parents")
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
        im = Image.open(path).convert("RGB"); im.thumbnail((width, width * 2))
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=82)
        return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    except ImportError:
        mime = mimetypes.guess_type(path.name)[0] or "image/jpeg"
        return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def share(d):
    """Living (or not marked) people keep their name and place in the tree, nothing else."""
    living = {p["id"] for p in d["people"] if p.get("living", True)}
    for p in d["people"]:
        if p["id"] in living:
            for k in ("born", "died", "about", "photo", "aka", "sources"): p.pop(k, None)
            p["living"] = True
    for pl in d.get("places", []):
        pl["people"] = [e for e in pl.get("people", []) if e.get("person") not in living]
    for k in ("stories", "timeline", "questions"):
        d[k] = [s for s in d.get(k, []) if not (set(s.get("people", [])) & living)]
    for s in d.get("sources", []):
        if set(s.get("people", [])) & living: s.pop("file", None); s.pop("quote", None)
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
    for s in d.get("sources", []):
        if s.get("file"): s["img"] = image(src.parent / s["file"])
        s.pop("file", None)
    for p in d.get("people", []):
        if p.get("photo"): p["img"] = image(src.parent / p["photo"], 400)
        p.pop("photo", None)
    lang = d.get("lang", "he")
    html = (HERE.parent / "assets" / "template.html").read_text(encoding="utf-8")
    geo = (HERE.parent / "assets" / "world.json").read_text(encoding="utf-8")
    data = json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    title = d.get("title", "Family tree").replace("<", "").replace("&", "and")
    html = (html.replace("{{TITLE}}", title).replace("{{LANG}}", lang).replace("{{DIR}}", "ltr" if lang == "en" else "rtl")
            .replace("/*GEO*/null", geo.replace("</", "<\\/")).replace("/*DATA*/null", data))
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else src.with_name(src.stem + ("-share" if is_share else "") + ".html")
    out.write_text(html, encoding="utf-8")
    n = len(d.get("people", []))
    print(f"OK: {out} ({out.stat().st_size // 1024} KB), {n} people, {len(d.get('places', []))} places, {len(d.get('sources', []))} sources" + (", share copy" if is_share else ""))


if __name__ == "__main__":
    main()
