# family.json

One file holds everything the page shows. `scripts/build.py` checks it and refuses to build when a rule is broken. `example/family.json` is a complete small example.

```json
{
  "title": "משפחת כהן",
  "lang": "he",
  "root": "P1",
  "people": [], "links": [], "sources": [], "places": [],
  "stories": [], "timeline": [], "questions": []
}
```

- `lang`: `"he"` gives a right-to-left Hebrew page, `"en"` a left-to-right English one. Write all text fields in that language.
- `root`: the person the tree opens on, normally the person who asked. The reader can re-centre the tree on anyone.

## Grades

Every link, place entry, story and timeline event has a `grade`:

| grade | meaning | drawn as |
|---|---|---|
| `proven` | two independent documents agree | solid |
| `family` | relatives say so, no document yet | dashed |
| `probable` | one good document, or a strong fit of several facts | dashed |
| `possible` | a lead only | dotted |
| `open` | unknown or disputed | dotted |

`proven` with fewer than two sources prints a warning; with none it is an error.

## people

```json
{"id": "P4", "name": "יוסף כהן", "sex": "m", "born": "1921", "died": "1998",
 "living": false, "branch": "כהן", "aka": "נקרא גם ז'וזף", "about": "…", "photo": "sources/P4.jpg"}
```

- `id`: `P` and a number. Never reuse an id.
- `sex`: `"m"` or `"f"`. It only decides who is drawn on which side.
- `born`, `died`: free text, so "1921", "בערך 1890" and "1932/33" are all fine. The first four-digit year is used for ordering.
- `living`: always set it. `true` hides dates, text and photo in the share copy. When unsure, `true`.
- `branch`: the surname of the line this person belongs to; shown as a label.
- `about`: two to five plain sentences. Only what a source or the family supports.
- `photo`: optional image path, relative to family.json.

## links

```json
{"type": "parent", "parent": "P4", "child": "P2", "grade": "proven", "sources": ["S1", "S2"]}
{"type": "spouse", "a": "P4", "b": "P5", "grade": "probable", "sources": ["S2"], "year": "1950"}
```

A child has at most two parents. Siblings are not linked directly: they share a parent.

## sources

```json
{"id": "S2", "kind": "תעודת נישואין", "title": "תעודת נישואין, רבנות חיפה, 1950",
 "url": "https://…", "file": "sources/S02-marriage-1950.jpg",
 "quote": "החתן יוסף בן אברהם", "people": ["P4", "P5"]}
```

- `title` says what the document is, where and when, in words a relative understands.
- `url`: the page of the document itself, not a search results page.
- `file`: a saved image, embedded into the page. Save it only where the archive allows copying.
- `quote`: the few words that carry the claim, in the original language, with a translation after a slash if needed.
- `people`: who the document is about. The document then appears on their cards.

Family testimony is a source too: `{"id": "F1", "kind": "עדות", "title": "במשפחה סיפרו, שיחה מיום 3.1.2026"}`. Do not name living relatives in it.

## places

```json
{"id": "marrakesh", "name": "מרקש, המלאח", "name_local": "مراكش",
 "lat": 31.6205, "lon": -7.9826, "country": "מרוקו", "precision": "neighbourhood",
 "about": "הרובע היהודי של מרקש.",
 "people": [{"person": "P6", "role": "born", "year": "1918", "grade": "probable", "sources": ["S3"], "note": ""}]}
```

- `lat`, `lon`: decimal degrees, latitude first. West and south are negative.
- `precision`: `address`, `neighbourhood`, `site` (a cemetery, a camp, a port), `city` or `country`. Use `country` when only the country is known; the page then draws a wide dotted ring instead of pretending to know the town.
- `role`: `born`, `lived`, `worked`, `married`, `passed` (a transit camp or port on the way), `died`, `buried`.
- `year` orders a person's stops, so fill it whenever a document gives it.

The map draws each person's path from their stops in order of time, and migration lines between places when several people made the same move. You do not list routes yourself.

## stories, timeline, questions

```json
{"title": "החייט מלודז'", "year": "1947", "grade": "probable", "text": "…", "people": ["P4"], "sources": ["S2"]}
{"year": "1955", "text": "המשפחה עולה ממרסיי לחיפה", "people": ["P6"], "grade": "probable", "sources": ["S3"]}
{"q": "מה היה שם הנעורים של חיה?", "why": "בלי שם נעורים אי אפשר להמשיך בענף שלה", "ask": "מי שמחזיק את התעודות של סבא", "people": ["P9"]}
```

- A story is something a document tells, written in four to eight plain sentences, with the document attached. Say what is known and what is not; do not fill gaps with likely detail.
- Timeline events are one line each.
- A question is one a relative could answer. `ask` describes who by role ("the eldest aunt"), not by a living person's name.
