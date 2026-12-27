# פרומפט להדבקה

מעתיקים את הקטע שמתחת לקו, ממלאים מה שיודעים (אפשר להשאיר ריק), ומדביקים לסוכן (Claude Code, Codex או דומה) שפתוח בתיקייה ריקה.

---

תוריד את https://github.com/viturishalev12/family-tree-skill לתיקייה בשם family-tree-skill (עם git clone, ואם אין git אז כקובץ ZIP), תקרא את SKILL.md ואת references/method.md, ותעבוד לפיהם.

המטרה: לחקור את המשפחה שלי ממסמכים אמיתיים, ולבנות לי קובץ אחד עם עץ משפחה ומפה מחוברים, ציר זמן, סיפורים ומסמכים. את הדף בונים רק עם scripts/build.py מתוך family.json, לא כותבים דף חדש.

מה שאני יודע על המשפחה:

- אני: [שם מלא]
- אבא: [שם מלא]. אמא: [שם מלא, כולל שם נעורים]
- סבא וסבתא מצד אבא: [שמות, שם נעורים, מאיזו ארץ ועיר, מתי בערך נולדו, מתי עלו, איפה קבורים]
- סבא וסבתא מצד אמא: [אותו דבר]
- כינויים, שמות קודמים או שמות משפחה שהוחלפו: [...]
- מסמכים ותמונות שיש בבית: [תעודות זהות ישנות, כתובה, דרכון, תעודת עולה, מכתבים, תמונות של מצבות]
- מי במשפחה יודע הכי הרבה: [סבתא, דוד...]
- הצד שהכי מעניין אותי: [...]

איך לעבוד:

1. תשאל אותי רק מה שחסר לך כדי להתחיל, בהודעה אחת, ואז תתחיל לחפש. אל תחכה שאדע הכול.
2. תבחר ארכיונים לפי המקומות שהמשפחה חיה בהם (הקבצים references/sources-*.md), ותתחיל מהקברים ומהעלייה לארץ אחורה.
3. לכל טענה: מסמך, ציטוט קצר ממנו, ודרגת ודאות. שם זהה אינו הוכחה, ועץ מהאינטרנט הוא רמז בלבד.
4. תשמור כל מסמך שמצאת בתיקייה sources, ותנהל יומן חיפושים שכולל גם את מה שלא נמצא ואת מה שלא הצלחת לבדוק.
5. אל תעקוף כניסה לחשבון, תשלום או בדיקת רובוט, אל תשלם, ואל תפנה לאף אחד בשמי. אם צריך חשבון, אני אכנס בעצמי.
6. על אנשים חיים רק שם וקשר משפחתי.
7. בסוף כל סבב תבנה את הדף, תפתח אותו ותבדוק שהעץ והמפה עובדים, ותגיד לי בפשטות: מה מוכח, מה רק סביר, מה לא הצלחת לבדוק, ושלוש שאלות שכדאי לי לשאול את המשפחה.

תענה לי בעברית.

---

## In English

Download https://github.com/viturishalev12/family-tree-skill into a folder named family-tree-skill (git clone, or the ZIP if git is missing), read SKILL.md and references/method.md, and follow them.

Goal: research my family from real documents and build one file with a joined family tree and map, a timeline, stories and documents. Build the page only with scripts/build.py from family.json, and set "lang": "en".

What I know: my full name; my parents (with my mother's maiden name); each grandparent's name, country and town of origin, rough birth year, year of immigration and burial place; earlier surnames and nicknames; documents and photos we hold; which relative knows most.

Ask me only what you need to start, in one message, then begin. Every claim needs a document, a short quote and a certainty grade. Do not bypass logins, paywalls or CAPTCHAs, do not pay, and do not contact anyone for me. Living people by name only. After each round, build the page, check it, and tell me what is proven, what is only probable, what you could not check, and three questions to ask my relatives.
