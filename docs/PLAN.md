# תוכנית מימוש
## מטלה 02 — שרשרת תרגום רב-סוכנים (Level 4)

---

## 1. גישת המימוש

### עיקרון מרכזי
**פשוט, קריא, ניתן להרחבה** — הפרויקט צריך להיות מובן למרצה ולסטודנטים, לא רק לעבוד.

### מנגנון ה-Skills
כל סוכן טוען `SKILL.md` בזמן אתחול ומשתמש בתבנית הפרומפט שמוגדרת בו.
זה מממש ישירות את מושג ה-Skill מהרצאה 05:
- **אותה מחלקה** (`TranslatorAgent`)
- **מיומנויות שונות** (en-to-fr, fr-to-he, he-to-en)
- **התנהגות שונה** לפי ה-Skill שנטען

### ארכיטקטורת Level 4
`TranslationOrchestrator` הוא הנקודה המרכזית.
הוא יוצר את כל הסוכנים, מנהל את זרימת הנתונים, ומפיק את הדוח הסופי.
הסוכנים אינם מכירים זה את זה — רק האורקסטרטור יודע את סדר הביצוע.

---

## 2. שלבי פיתוח

### שלב 1 — תשתית (Structure)
- יצירת מבנה ספריות: `src/`, `skills/`, `docs/`
- קובצי תצורה: `requirements.txt`, `.gitignore`, `.env.example`
- אתחול מחלקות `__init__.py`

### שלב 2 — Skills
- כתיבת 4 קבצי `SKILL.md`:
  - `en-to-fr-translator`
  - `fr-to-he-translator`
  - `he-to-en-translator`
  - `semantic-comparator`
- כל Skill כולל: שם, מטרה, קלט/פלט, חוקי התנהגות, תבנית פרומפט, דוגמה

### שלב 3 — Utilities
- `src/utils/translation.py` — שכבת תרגום (live + demo)
- `src/utils/similarity.py` — embedding + cosine similarity

### שלב 4 — Agents
- `src/agents/base_agent.py` — מחלקת בסיס עם טעינת Skill
- `src/agents/translator_agent.py` — סוכן תרגום רב-שימושי
- `src/agents/comparison_agent.py` — סוכן השוואה סמנטית

### שלב 5 — Orchestrator
- `src/orchestrator.py` — האורקסטרטור המרכזי
- ניהול שרשרת 4 שלבים
- הרכבת דוח תוצאות

### שלב 6 — CLI
- `main.py` — ממשק שורת פקודה
- תמיכה ב: `--demo`, `--output`, `--list-agents`, `--no-color`

### שלב 7 — תיעוד
- `docs/PRD.md` — דרישות מוצר (עברית)
- `docs/PLAN.md` — תוכנית מימוש (עברית)
- `docs/TODO.md` — רשימת משימות (עברית)
- `README.md` — דוח הגשה מלא (עברית)

---

## 3. ארכיטקטורת המערכת

```
main.py  (CLI entry point)
    │
    ▼
TranslationOrchestrator          ← Level 4: מנצח-על
    │
    ├── TranslatorAgent ──────── SKILL: en-to-fr-translator
    │       │
    │       └── translation.py ── GoogleTranslator / demo
    │
    ├── TranslatorAgent ──────── SKILL: fr-to-he-translator
    │       │
    │       └── translation.py ── GoogleTranslator / demo
    │
    ├── TranslatorAgent ──────── SKILL: he-to-en-translator
    │       │
    │       └── translation.py ── GoogleTranslator / demo
    │
    └── ComparisonAgent ─────── SKILL: semantic-comparator
            │
            └── similarity.py ── SentenceTransformer + cosine similarity
```

### זרימת נתונים
```
קלט משתמש: "One for all and all for one"
    ↓
[Step 1] TranslatorAgent (en→fr)  →  "Un pour tous, tous pour un"
    ↓
[Step 2] TranslatorAgent (fr→he)  →  "אחד בשביל כולם, כולם בשביל אחד"
    ↓
[Step 3] TranslatorAgent (he→en)  →  "One for everyone, everyone for one"
    ↓
[Step 4] ComparisonAgent          →  similarity: 0.91 | distance: 0.09
    ↓
דוח סופי מודפס בטרמינל + שמירה אופציונלית ל-JSON
```

---

## 4. תוכנית בדיקות

### בדיקת smoke (מהירה)
```bash
python main.py "One for all and all for one" --demo
```
ציפייה: ריצה מלאה ללא שגיאות, ציון similarity בתחום [0, 1].

### בדיקת live mode
```bash
python main.py "The early bird catches the worm"
```
ציפייה: תרגומים שונים מה-demo, ציון similarity סביר.

### בדיקת --list-agents
```bash
python main.py --list-agents
```
ציפייה: טבלת 4 סוכנים עם שמות Skills נכונים.

### בדיקת --output
```bash
python main.py "Hello world" --demo --output test_result.json
```
ציפייה: קובץ JSON נוצר עם כל השדות הנדרשים.

### בדיקת plain text
```bash
python main.py "Hello world" --demo --no-color
```
ציפייה: פלט ניקי ללא escape codes של צבע.

---

## 5. תוכנית תיעוד

| מסמך | שפה | תוכן |
|------|-----|-------|
| `README.md` | עברית | דוח הגשה מלא — 21 סעיפים |
| `docs/PRD.md` | עברית | דרישות מוצר מפורטות |
| `docs/PLAN.md` | עברית | תוכנית מימוש (המסמך הזה) |
| `docs/TODO.md` | עברית | רשימת משימות עם checkboxes |
| `skills/*/SKILL.md` | אנגלית | הגדרת Skill לכל סוכן |
| `.env.example` | אנגלית | תצורה אופציונלית |
| `docstrings` | אנגלית | תיעוד קוד פנימי |

---

## 6. תוכנית הגשה ל-GitHub

### שלבי ההגשה
1. `git init` בתיקיית הפרויקט
2. בדיקה שאין קבצי `.env` מאושרים (secrets)
3. `git add .` ו-`git commit -m "feat: Assignment 02 - Translation Chain Level 4"`
4. יצירת repository ב-GitHub (public / shared)
5. `git push origin main`
6. שיתוף ה-repository עם `rmisegal@gmail.com`
7. הגשת קישור ב-Moodle עם קובץ PDF

### קובץ ה-PDF
שם הקובץ: `XXXXXXXX-ex02.pdf` (כאשר XXXXXXXX הוא קוד הקבוצה)
תוכן: מילוי שדות תבנית Word בלבד — ללא טקסט נוסף.

---

## 7. סיכונים והפחתתם

| סיכון | הסתברות | השפעה | הפחתה |
|-------|---------|-------|-------|
| Google Translate rate limit | בינונית | גבוהה | מצב demo כ-fallback מוכן |
| חוסר בתמיכת fr→he ב-Google | נמוכה | גבוהה | deep-translator מאחד מספר backends |
| זמן הורדת מודל embedding איטי | גבוהה | נמוכה | מצב demo מדלג על המודל לגמרי |
| תלויות לא תואמות | נמוכה | בינונית | גרסאות פינות ב-requirements.txt |
| SKILL.md לא נמצא | נמוכה | בינונית | FileNotFoundError עם הודעה ברורה |
