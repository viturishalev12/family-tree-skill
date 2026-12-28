# עץ משפחה ממסמכים · Family tree from documents

סקיל לסוכן AI (Claude Code, Codex ודומיהם) שחוקר את המשפחה שלכם ממסמכים אמיתיים, ובונה לכם **קובץ אחד** שנפתח בטלפון: עץ משפחה, מפת עולם של המקומות שבהם חיו, ציר זמן, סיפורים והמסמכים עצמם.

A skill for an AI coding agent (Claude Code, Codex and similar). It researches your family from real documents and builds **one HTML file**: a family tree joined to a world map, a timeline, stories and the documents. English instructions are at the bottom.

**[לראות דוגמה חיה (משפחה בדויה)](https://viturishalev12.github.io/family-tree-skill/)** · [Live example](https://viturishalev12.github.io/family-tree-skill/)

![העץ](docs/tree.jpg)
![המפה](docs/map.jpg)

## מה מקבלים

- **עץ**: לוחצים על אדם ורואים מי ההורים, בני הזוג, הילדים והאחים, ומה ידוע עליו. אפשר למרכז את העץ על כל אחד.
- **שתי צורות לעץ**: "ענפים", עם הורים, אחים, בני זוג וילדים, ו"מניפה", שבה האדם באמצע וכל דור של אבות ואמהות הוא טבעת נוספת. מחליפים ביניהן בכפתור.
- **מפה**: כל מקום שבו נולדו, גרו או נקברו. לחיצה על אדם בעץ מציגה את המסלול שלו על המפה, ולחיצה על מקום במפה מציגה מי היה שם.
- **דרגת ודאות לכל פרט**: מוכח במסמכים, לפי המשפחה, סביר או אפשרי בלבד. קו מלא, מקווקו או מנוקד.
- **מסמכים**: ליד כל טענה כתוב על איזה מסמך היא נשענת, ואפשר לפתוח אותו.
- **שאלות פתוחות**: מה עדיין לא ידוע, ואת מי במשפחה כדאי לשאול.

הסקיל מתאים את החיפוש למוצא: מרוקו, תוניסיה, לוב, פולין, רוסיה, עיראק, תימן, יוון, טורקיה, אתיופיה, ארצות הברית ועוד. לכל אזור יש רשימת ארכיונים משלו בתיקייה `references`.

## מה צריך

- סוכן AI שרץ על המחשב ויכול לקרוא קבצים, להריץ פקודות ולגלוש: Claude Code (גם באפליקציית Claude למחשב), Codex או דומה.
- Python 3 מותקן. אין צורך בשום ספרייה נוספת.
- כמה פרטים מהמשפחה: שמות ההורים, הסבים והסבתות, מאיפה באו ואיפה קבורים.

## איך מתחילים

**הדרך הקצרה.** פותחים את הסוכן בתיקייה ריקה ומדביקים:

```
תוריד את https://github.com/viturishalev12/family-tree-skill לתיקייה family-tree-skill, תקרא את SKILL.md ותעבוד לפיו.
אני רוצה לחקור את המשפחה שלי ולקבל עץ ומפה בקובץ אחד.
```

הסוכן ישאל כמה שאלות על המשפחה ויתחיל. נוסח מלא עם מקום למלא פרטים מראש נמצא בקובץ [PROMPT.md](PROMPT.md).

**התקנה קבועה ב-Claude Code.** פעם אחת:

```
git clone https://github.com/viturishalev12/family-tree-skill ~/.claude/skills/family-tree
```

ומאז מספיק לכתוב בכל שיחה: "תחקור את המשפחה שלי".

**בלי git.** לוחצים למעלה על Code ואז Download ZIP, פותחים את הקובץ, ואומרים לסוכן איפה התיקייה.

## כמה זמן זה לוקח

סבב ראשון של כשעה נותן בדרך כלל קברים, רשימות עלייה ומסמך או שניים מארץ המוצא. מחקר עמוק לוקח כמה ימים של סבבים, ורובו רץ בלי שתצטרכו לשבת לידו. אחרי כל סבב הסוכן אומר מה מוכח, מה רק סביר, ומה כדאי לשאול את סבא וסבתא.

## כמה כללים שהסקיל שומר עליהם

- לא עוקף כניסה לחשבון, תשלום או בדיקת "אני לא רובוט". במקומות כאלה הוא עוצר ואומר לכם מה אפשר לפתוח בעצמכם.
- לא משלם, לא נרשם ולא פונה לאף אחד בשמכם. הוא מנסח פנייה ואתם שולחים.
- אנשים חיים מופיעים בשם בלבד. בעותק לשיתוף (`--share`) אין עליהם תאריכים, טקסט או תמונות.
- שם זהה אינו הוכחה. עץ שמישהו העלה לאינטרנט הוא רמז בלבד.
- שום דבר לא מתפרסם. מקבלים קובץ על המחשב ומחליטים למי לשלוח.

## לנסות בלי לחקור

בתיקייה `example` יש משפחה בדויה. כדי לראות איך הדף נראה:

```
python scripts/build.py example/family.json
```

ולפתוח את `example/family.html` בדפדפן.

## מה יש בתיקייה

| קובץ | מה זה |
|---|---|
| `SKILL.md` | ההוראות לסוכן |
| `references/method.md` | שיטת המחקר: שאלה אחת בכל פעם, דרגות ודאות, חיפוש ביקורת, קריאת סריקות |
| `references/sources-*.md` | ארכיונים ומאגרים לפי אזור מוצא |
| `references/data-format.md` | מבנה הקובץ `family.json` |
| `scripts/build.py` | בונה את הדף ובודק שהנתונים תקינים |
| `assets/template.html`, `assets/world.json` | תבנית הדף ומפת העולם |
| `example/` | משפחה בדויה לדוגמה |

מפת העולם היא של Natural Earth (נחלת הכלל). הדף לא טוען שום דבר מהרשת, ולכן הוא עובד גם בלי אינטרנט ואפשר לשלוח אותו בוואטסאפ.

---

## English

**What it is.** Instructions, archive lists by region of origin, and a page template. Your agent asks a few questions about your family, searches archives that fit where the family lived, grades every claim (proven, family testimony, probable, possible), saves the documents, and builds one self-contained HTML file with a tree, a map, a timeline, stories and documents. The tree has two shapes, switched with a button: branches, and a fan chart of ancestors (`"tree_style": "fan"` opens on the fan). Set `"lang": "en"` in `family.json` for an English, left-to-right page.

**Start.** In an empty folder, tell your agent:

```
Download https://github.com/viturishalev12/family-tree-skill into a folder named family-tree-skill, read SKILL.md and follow it.
I want to research my family and get a tree and a map in one file.
```

Or install it once for Claude Code: `git clone https://github.com/viturishalev12/family-tree-skill ~/.claude/skills/family-tree`

**Needs.** An agent that can read files, run commands and browse; Python 3. No other dependencies.

**Rules it keeps.** No bypassing logins, paywalls or CAPTCHAs; no payments or sign-ups; no contacting anyone for you; living people by name only; nothing is published.

Licence: MIT. Map outlines: Natural Earth, public domain.
