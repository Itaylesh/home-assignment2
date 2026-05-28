# רשימת משימות — מטלה 02
## שרשרת תרגום רב-סוכנים עם השוואה סמנטית

---

## 1. הקמת פרויקט

- [x] יצירת תיקיית `home-assignment2/`
- [x] הגדרת מבנה ספריות: `src/`, `skills/`, `docs/`
- [x] כתיבת `requirements.txt` עם גרסאות מפורשות
- [x] כתיבת `.gitignore` (Python, venv, .env, .DS_Store)
- [x] כתיבת `.env.example` (ללא סודות)
- [x] יצירת קבצי `__init__.py` בכל ספריית `src/`

---

## 2. סוכני תרגום

- [x] מחלקת בסיס `BaseAgent` עם טעינת SKILL.md
- [x] מחלקה `TranslatorAgent` (סוכן תרגום רב-שימושי)
- [x] מחלקה `ComparisonAgent` (סוכן השוואה סמנטית)
- [x] `translation.py` — מנוע תרגום: live (Google Translate) + demo (offline)
- [x] `similarity.py` — embedding + cosine similarity + פרשנות

---

## 3. מיומנויות (Skills)

- [x] `skills/en-to-fr-translator/SKILL.md` — תרגום אנגלית → צרפתית
- [x] `skills/fr-to-he-translator/SKILL.md` — תרגום צרפתית → עברית
- [x] `skills/he-to-en-translator/SKILL.md` — תרגום עברית → אנגלית
- [x] `skills/semantic-comparator/SKILL.md` — השוואה סמנטית (וקטורים)
- [x] כל Skill כולל: שם, מטרה, קלט/פלט, חוקים, תבנית פרומפט, דוגמה

---

## 4. אורקסטרטור (Level 4)

- [x] `src/orchestrator.py` — `TranslationOrchestrator`
- [x] אתחול כל 4 הסוכנים בעת יצירת האורקסטרטור
- [x] הרצת שרשרת: שלב 1 → 2 → 3 → 4 ללא התערבות ידנית
- [x] הרכבת `ChainResult` עם כל השלבים והציונים
- [x] שמירת תוצאה כ-JSON

---

## 5. כלי ההשוואה הסמנטית

- [x] שימוש ב-`sentence-transformers` (all-MiniLM-L6-v2)
- [x] חישוב cosine similarity בין שני וקטורים
- [x] חישוב distance = 1 - similarity
- [x] פרשנות: High / Partial / Significant Change
- [x] תמיכה במצב demo (ללא הורדת מודל)

---

## 6. ממשק שורת פקודה (CLI)

- [x] `main.py` — entry point
- [x] קבלת משפט כארגומנט עמדה
- [x] דגל `--demo` — מצב offline
- [x] דגל `--output FILE` — שמירה ל-JSON
- [x] דגל `--list-agents` — הצגת כל הסוכנים וה-Skills
- [x] דגל `--no-color` — plain text (ללא rich)
- [x] פלט מעוצב עם `rich` (טבלה, פאנל, צבעים)

---

## 7. תיעוד

- [x] `docs/PRD.md` — דרישות מוצר (עברית)
- [x] `docs/PLAN.md` — תוכנית מימוש (עברית)
- [x] `docs/TODO.md` — רשימת משימות (עברית, הקובץ הזה)
- [ ] `README.md` — דוח הגשה מלא (עברית, 21 סעיפים)

---

## 8. הגשה סופית

- [ ] הרצה מלאה ב-demo mode — ללא שגיאות
- [ ] הרצה מלאה ב-live mode — ללא שגיאות
- [ ] בדיקה ש-.env לא מועלה ל-git
- [ ] `git init` + `git add .` + `git commit`
- [ ] יצירת repository ב-GitHub (public)
- [ ] שיתוף ה-repository עם `rmisegal@gmail.com`
- [ ] מילוי תבנית Word ושמירה כ-PDF: `XXXXXXXX-ex02.pdf`
- [ ] הגשת קישור GitHub ב-Moodle
- [ ] כל חבר קבוצה מגיש ב-Moodle בנפרד
