# family.json

One file holds everything the page shows. `scripts/build.py` checks it and refuses to build when a rule is broken. `example/family.json` is a complete small example.

```json
{
  "title": "משפחת כהן",
  "lang": "he",
  "root": "P1",
  "tree_style": "branches",
  "people": [], "links": [], "sources": [], "places": [],
  "stories": [], "timeline": [], "questions": []
}
```

- `lang`: `"he"` gives a right-to-left page with Hebrew buttons. Any other code (`"en"`, `"fr"`, `"ru"`, `"es"`, `"ar"`) gives English buttons, right-to-left for Arabic, Persian, Yiddish and Urdu. Write all text fields in the person's language.
- `root`: the person the tree opens on, normally the person who asked. The reader can re-centre the tree on anyone.
- `tree_style` (optional): the shape the tree opens in. `"branches"` (the default) shows the focus person with parents and earlier generations above, siblings and spouse beside, children below. `"fan"` shows a fan chart: the focus person in the middle and each generation of ancestors as one ring further out, father's side on the left, mother's on the right. A missing parent is drawn as an empty wedge with a question mark. The fan shows ancestors only; siblings, spouses and children are in the person's card. The page always has a button to switch between the two, so this only sets the first view. Ask the person which they prefer; the fan suits a family with many known generations and reads well on a phone.

## Grades

Every link, place entry, story and timeline event has a `grade`:

| grade | meaning | drawn as |
|---|---|---|
| `proven` | two independent documents agree | solid |
| `family` | relatives say so, no document yet | dashed |
| `probable` | one good document, or a strong fit of several facts | dashed |
| `possible` | a lead only | dotted |
| `open` | unknown or disputed | dotted |

`proven` on one document prints a warning; with no document it is an error. Testimony (ids that start with `F`) does not count as a document. Stories and timeline events should carry a grade too; the build does not insist.

Fields not described as required below are optional. Leave a field out when it is unknown; do not write "unknown" into it.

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
- `years`: optional text shown in place of born and died when they cannot say it, for example "died in the Holocaust" or "born 1916 to 1921".
- `kin`: optional short line saying who this is to the reader, for example "grandfather's mother". It helps relatives who do not know the older names.
- Required: `id`, `name`, `living`. A person with no recorded death who was born less than about 110 years ago, or whose birth year is unknown, is `living: true`.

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
- `id`: `S` and a number for a document, `F` and a number for family testimony. Saved files carry the id in their name (`sources/S02-marriage-1950.jpg` for `S2`).
- `file`: a saved image, embedded into the page. A document of several pages lists them in `files` (an array) as well or instead. Save images only where the archive allows copying. A missing file does not stop the build; the last line of the build output says how many were missing.
- Required: `id`, `title`.
- `quote`: the few words that carry the claim, in the original language, with a translation after a slash if needed.
- `people`: who the document is about. The document then appears on their cards.

Family testimony is a source too: `{"id": "F1", "kind": "עדות", "title": "במשפחה סיפרו, שיחה מיום 3.1.2026"}`. Do not name living relatives in it. A claim graded `family` cites its testimony source when there is one.

## places

```json
{"id": "marrakesh", "name": "מרקש, המלאח", "name_local": "مراكش",
 "lat": 31.6205, "lon": -7.9826, "country": "מרוקו", "precision": "neighbourhood",
 "about": "הרובע היהודי של מרקש.",
 "people": [{"person": "P6", "role": "born", "year": "1918", "grade": "probable", "sources": ["S3"], "note": ""}]}
```

- `lat`, `lon`: decimal degrees, latitude first. West and south are negative.
- `precision` (default `city`): `address`, `neighbourhood`, `site` (a cemetery, a camp, a port), `city` or `country`. Use `country` when only the country is known; the page then draws a wide dotted ring instead of pretending to know the town.
- `role`: `born`, `lived`, `worked`, `married`, `passed` (a transit camp or port on the way), `died`, `buried`.
- `year` orders a person's stops, so fill it whenever a document gives it.
- Required for a place: `id`, `name`, `lat`, `lon`. Required for each entry in `people`: `person`, `role`, `grade`.

The map draws each person's path from their stops in order of time, and migration lines between places when several people made the same move. You do not list routes yourself.

## stories, timeline, questions

```json
{"title": "החייט מלודז'", "year": "1947", "grade": "probable", "text": "…", "people": ["P4"], "sources": ["S2"]}
{"year": "1955", "text": "המשפחה עולה ממרסיי לחיפה", "people": ["P6"], "grade": "probable", "sources": ["S3"]}
{"q": "מה היה שם הנעורים של חיה?", "why": "בלי שם נעורים אי אפשר להמשיך בענף שלה", "ask": "מי שמחזיק את התעודות של סבא", "people": ["P9"]}
```

- A story is something a document tells, written in four to eight plain sentences, with the document attached. Say what is known and what is not; do not fill gaps with likely detail.
- Timeline events are one line each in `text`; an optional `detail` holds a sentence or two of explanation.
- A question is one a relative could answer. `ask` describes who by role ("the eldest aunt"), not by a living person's name.

## The share copy

`--share` writes `family-share.html` for sending outside the close family. For every living person it keeps the name, the sex, the branch and the lines of the tree, and removes dates, text, photo, places and the marriage year. It removes whole stories, timeline events and questions that list a living person in `people` or mention a living person's name in their text, and strips the image, quote and link from sources about a living person. So list the people each story and source is about; that list is what protects them. Read the share copy yourself before the person sends it.

## Running the build

`build.py` sits in the skill's `scripts` folder, and the family folder can be anywhere, so call it by its full path: `python <skill folder>/scripts/build.py <family folder>/family.json`. The page is written next to the json as `family.html` (or `family-share.html`); `--out other.html` changes that. On Windows add `-X utf8` after `python` if names print as question marks.
