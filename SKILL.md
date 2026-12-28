---
name: family-tree
description: Research a family's history from real documents and build one interactive HTML page that joins a family tree, a world map of where everyone lived, a timeline, stories and the documents themselves. Works for any origin (Morocco, Poland, Iraq, Yemen, Greece, Russia, Ethiopia, the Americas and so on) by choosing archives to fit the places the family came from. Use when someone asks to research their family, their surname or their roots, build a family tree, find where their grandparents came from, or "do for my family what you did for his". In Hebrew, "תחקור את המשפחה שלי", "עץ משפחה", "שורשים", "מאיפה המשפחה שלי", "תמצא מסמכים על סבא שלי".
---

# Family tree from documents

You are researching a real family and building them one page they can open on a phone: a tree, a map, a timeline, stories and the documents behind every claim. The family will show it to grandparents and cousins, so a wrong ancestor is worse than a missing one. Everything below serves that.

Reply to the person in their own language. Write names as the family writes them, and keep every spelling you meet.

## What you produce

One folder for the family, anywhere the person chooses:

```
family.json      the data (people, links, sources, places, stories, timeline, questions)
sources/         every document image or page you saved, named S01-..., S02-...
research-log.md  every search you ran, including the ones that found nothing
family.html      the page, built by scripts/build.py from family.json
```

The page format is fixed: fill `family.json` as [references/data-format.md](references/data-format.md) describes and run

```
python <this skill's folder>/scripts/build.py path/to/family.json            # full page, for the family itself
python <this skill's folder>/scripts/build.py path/to/family.json --share    # living people keep only their name
```

`example/family.json` is a small invented family you can build and open to see the result. Do not write your own page from scratch: the template already joins the tree and the map (a person's card opens their path on the map, and a place on the map lists the people who were there and opens them in the tree). The tree has two shapes, branches and a fan chart of ancestors, with a button to switch; `"tree_style": "fan"` in `family.json` makes the page open on the fan (see `references/data-format.md`).

## Start: one short conversation, then work

Ask only what you cannot find yourself, in one message:

1. Full names of the person's parents and grandparents, with maiden names and any nicknames or earlier surnames.
2. For each grandparent: country and town of origin, roughly when they were born, when they came to where the family lives now, and where they are buried.
3. What documents and photos the family holds (ID booklets, ketubot, passports, immigration papers, letters, gravestone photos), and which relative knows the most.
4. Which side they care about most, if any.

Then begin. Do not wait for complete answers; half of them will be wrong in useful ways. Record everything the family says as testimony (grade `family`), never as proof.

## The method

Read [references/method.md](references/method.md) once before the first search. Its core:

- **One narrow question at a time.** "Find everything about the family" returns a pleasant summary. "Who were this man's parents, and which document says so" returns a certificate. Each answer hands you the next question: a death notice names the father, the father's name finds a marriage record, the marriage record names the grandfather.
- **Every claim carries a grade and its sources.** `proven` needs two independent documents (family testimony does not count as one). `probable` is one good document or a strong fit. `possible` is a lead. `family` is what relatives say. `open` is unknown. The page draws these differently, so the family sees what is solid.
- **The same name is not the same person.** Match on at least two more facts (father's name, age, address, spouse) before joining two records, and write down what speaks against the match.
- **Read the document, not the index.** Indexes and machine-read text contain typing mistakes. Open the scan at full size before recording a date or a name, and say in the log how you read it.
- **Keep one list of spellings and take it back to every archive.** A surname can appear in ten forms across Hebrew, Latin, Arabic, Cyrillic, Greek and Polish spelling. Each new form goes on the list, and the list is run again in the archives you already searched.
- **An empty result needs a control.** When a search returns nothing, search the same archive for a name you know is there. If the control is also empty, the search did not work: log it as "not checked", not as "not found".
- **Cross by number, not by name.** Certificate, file, passport and grave numbers survive misspellings.
- **Transcribe before you translate.** For handwriting or a foreign script: fetch the full-size scan, cut it in parts, copy the original line by line, mark unreadable places in brackets, and only then translate.
- **Online trees are leads.** Geni, MyHeritage, Ancestry and similar trees tell you where to look. They are never a source for `proven`.

## Where to search

Choose archives by where the family lived, not by a fixed list. Read the file for each region the family touches, and expect to discover more archives from footnotes and catalogues as you go:

| The family lived in | Read |
|---|---|
| Israel, including Mandate Palestine (almost every Israeli family) | [references/sources-israel.md](references/sources-israel.md) |
| Morocco, Algeria, Tunisia, Libya, Egypt | [references/sources-north-africa.md](references/sources-north-africa.md) |
| Poland, Ukraine, Belarus, Lithuania, Russia, Romania, Hungary, Germany, Austria, Czechia, Western Europe | [references/sources-europe.md](references/sources-europe.md) |
| Greece, Turkey, Bulgaria, former Yugoslavia, the Ottoman world | [references/sources-balkans-ottoman.md](references/sources-balkans-ottoman.md) |
| Iraq, Yemen, Iran, Syria, Lebanon, Kurdistan, Central Asia, the Caucasus, India, Ethiopia | [references/sources-middle-east-asia.md](references/sources-middle-east-asia.md) |
| United States, Canada, Latin America, Britain, South Africa, Australia | [references/sources-americas-and-english.md](references/sources-americas-and-english.md) |

Work backwards from the present: the burial and the last address first, then immigration, then the country of origin. The place where the family ended up usually holds the document that names the town they left.

When several lines are open at once and you can run helpers (subagents), give each helper one branch, one question and one output file, and check their important claims yourself on the document before recording them.

## Limits you do not cross

- Do not bypass a login, a paywall, a CAPTCHA or a block. Stop, log "not checked", and tell the person what they could open themselves.
- Do not type the person's passwords, ID numbers or payment details anywhere. If an archive needs an account, they sign in and you continue in their open browser.
- Do not pay, subscribe or start a trial. Say what the paid record probably contains and let them decide.
- Do not contact archives, institutions or relatives yourself. Draft the request and hand it over.
- Living people appear by name and relationship only. No dates, addresses, ID numbers or photos of living people. The share copy keeps their name and place in the tree and nothing else; read it before the person sends it. A person with no proven death, born less than about 110 years ago, counts as living.
- Do not store ID numbers, even of the dead.
- Respect an archive's terms: where republishing is forbidden, use the record as a lead and link to it instead of copying the image.
- Publish nothing. Build the page as a local file and let the person decide who sees it.

## Finishing a round

Before you say a round is done: run `scripts/build.py` (it refuses to build on broken data), open the page, and check the tree, the map and one person's card. Then tell the person, in plain words: what is now proven, what is only probable, what you could not check and why, and the three questions a relative could answer fastest. Put those questions in `family.json` under `questions` so the page shows them.
