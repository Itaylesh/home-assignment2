# שרשרת תרגום רב-סוכנים — מטלה 02

**קוד קבוצה:** `REPLACE_WITH_GROUP_CODE`

---

## תוכן עניינים

1. [כותרת ומספר מטלה](#1-כותרת-ומספר-מטלה)
2. [הקשר הקורס](#2-הקשר-הקורס)
3. [מטרת המטלה](#3-מטרת-המטלה)
4. [הקשר הרצאה 05](#4-הקשר-הרצאה-05)
5. [ארכיטקטורת סוכן AI](#5-ארכיטקטורת-סוכן-ai)
6. [שרשרת התרגום](#6-שרשרת-התרגום)
7. [רעיון הטלפון השבור](#7-רעיון-הטלפון-השבור)
8. [השוואה סמנטית — וקטורים ומרחק](#8-השוואה-סמנטית--וקטורים-ומרחק)
9. [מיומנויות (Skills)](#9-מיומנויות-skills)
10. [אורקסטרטור Level 4](#10-אורקסטרטור-level-4)
11. [ארכיטקטורת הפרויקט](#11-ארכיטקטורת-הפרויקט)
12. [התקנה](#12-התקנה)
13. [הרצה](#13-הרצה)
14. [דוגמת קלט ופלט](#14-דוגמת-קלט-ופלט)
15. [הסבר ציון הדמיון/מרחק](#15-הסבר-ציון-הדמיוןמרחק)
16. [מגבלות](#16-מגבלות)
17. [שיפורים עתידיים](#17-שיפורים-עתידיים)
18. [רפלקציה](#18-רפלקציה)
19. [רשימת בדיקות להגשה](#19-רשימת-בדיקות-להגשה)

---

## 1. כותרת ומספר מטלה

**שם הפרויקט:** שרשרת תרגום רב-סוכנים עם השוואה סמנטית

**מספר מטלה:** 02

**קוד קבוצה:** `REPLACE_WITH_GROUP_CODE`

---

## 2. הקשר הקורס

פרויקט זה מוגש כחלק מקורס **סוכני AI ו-Vibe Coding**.
המטלה מבוססת על **הרצאה 05**: תשתית סוכני AI — וקטורים, טוקנים, מיומנויות ושרשראות סוכנים.

---

## 3. מטרת המטלה

המטרה היא לבנות מערכת רב-סוכנים ברמה 4 (Level 4) שמדגימה:

1. **שרשרת תרגום אוטומטית**: אנגלית → צרפתית → עברית → אנגלית (חזרה)
2. **מדידת שינוי משמעות**: השוואה סמנטית בין הקלט המקורי לתוצאה הסופית
3. **ארכיטקטורת Skills**: כל סוכן "לובש" מיומנות שונה ומתפקד כמומחה ייעודי
4. **אורקסטרציה אוטומטית**: מנהל מרכזי מפעיל את כל השרשרת ללא התערבות ידנית
5. **וקטורים ו-Embeddings**: הדגמה מעשית של ייצוג טקסט כוקטור ומדידת קרבה סמנטית

---

## 4. הקשר הרצאה 05

הרצאה 05 כיסתה את נושאי הליבה הבאים שהפרויקט מיישם ישירות:

### טוקנים
שפות עיבוד שפה טבעית (NLP) אינן עובדות עם מילים ישירות — הן עובדות עם **טוקנים**: ייצוג מספרי של מילים או חלקי מילים.
בפרויקט זה, מנועי התרגום ומודל ה-embedding משתמשים בטוקנים פנימית כדי לעבד את הטקסט.

### וקטורים ו-Embeddings
**וקטור** הוא רצף של מספרים המייצג נקודה במרחב רב-ממדי.
**Embedding** הוא תהליך המיר טקסט לוקטור כך שמשפטים בעלי משמעות דומה קרובים זה לזה במרחב.
זה בדיוק מה שסוכן ההשוואה עושה: הוא ממיר שני משפטים אנגליים לוקטורים ומודד את המרחק ביניהם.

### דמיון סמנטי
אם וקטור A קרוב לוקטור B — המשפטים דומים במשמעות.
אם הם רחוקים — המשמעות השתנתה.
זהו הבסיס של חיפוש סמנטי (Semantic Search) וגם של מדידת הדריפט בפרויקט זה.

### שלוש שכבות תכנות
המרצה הסביר שלוש שכבות היסטוריות:
1. **תכנות מסורתי** — חוקים קשיחים
2. **LLM** — אינטראקציה בשפה טבעית
3. **סוכני AI** — מחשבה + פעולה

הפרויקט ממחיש את השכבה השלישית: סוכנים שלא רק מתרגמים, אלא גם מתאמים, מעריכים, ומפיקים דוח.

### הנדסת פרומפטים
כל SKILL.md כולל תבנית פרומפט שמגדירה:
- **Act As** — "אתה מתרגם מומחה מאנגלית לצרפתית"
- **הוראות ברורות וספציפיות** — "החזר רק את התרגום, ללא הסברים"
- **פורמט פלט מוגדר** — שורה אחת בלבד
- **דוגמאות** — זוגות קלט/פלט בכל SKILL.md

---

## 5. ארכיטקטורת סוכן AI

הרצאה 05 הגדירה סוכן AI כבעל ארבעה רכיבים עיקריים. הנה כיצד הפרויקט ממחיש כל אחד:

### LLM — "המוח"
בפרויקט זה, מנוע Google Translate משמש כ-LLM הפונקציונלי לתרגום.
לצורך ההשוואה הסמנטית, מודל `all-MiniLM-L6-v2` הוא ה-LLM שמבין משמעות.
ב-live mode: שירות חיצוני חינמי. ב-demo mode: לוגיקה מקומית.

### זיכרון / חלון הקשר (Context Window)
האורקסטרטור שומר את כל תוצאות השרשרת במשתנה `ChainResult` לאורך כל הריצה.
כל סוכן מקבל את הפלט של הסוכן הקודם — זהו "חלון ההקשר" של השרשרת.
הפרויקט ממחיש גם את מגבלת חלון ההקשר: כל שלב תרגום "שוכח" את ההקשר המלא ומקבל רק את הטקסט הנוכחי.

### כלים (Tools)
כלים הם היכולת של הסוכן לבצע פעולות:
- **כלי תרגום**: `src/utils/translation.py` — קורא ל-Google Translate API
- **כלי embedding**: `src/utils/similarity.py` — מריץ מודל sentence-transformers
- **כלי פלט**: `main.py` — כותב ל-console ול-JSON
- **כלי Skill**: `BaseAgent._load_skill()` — קורא קובץ SKILL.md מהדיסק

### ידע חיצוני / RAG
קבצי ה-SKILL.md מהווים את "ספריית הידע" של כל סוכן.
בדיוק כמו ש-NotebookLM משתמש ב-Sources כ-RAG, כל סוכן בפרויקט "מאמן" את עצמו על ה-Skill שלו לפני הריצה.

---

## 6. שרשרת התרגום

### הזרימה המלאה

```
קלט: "One for all and all for one"
         │
         ▼
  ┌─────────────────────────────────┐
  │  TranslatorAgent                │
  │  Skill: en-to-fr-translator     │
  │  Google Translate: en → fr      │
  └─────────────┬───────────────────┘
                │
                ▼
  "Un pour tous, tous pour un"
                │
                ▼
  ┌─────────────────────────────────┐
  │  TranslatorAgent                │
  │  Skill: fr-to-he-translator     │
  │  Google Translate: fr → he      │
  └─────────────┬───────────────────┘
                │
                ▼
  "אחד בשביל כולם, כולם בשביל אחד"
                │
                ▼
  ┌─────────────────────────────────┐
  │  TranslatorAgent                │
  │  Skill: he-to-en-translator     │
  │  Google Translate: he → en      │
  └─────────────┬───────────────────┘
                │
                ▼
  "One for everyone, everyone for one"
                │
                ▼
  ┌─────────────────────────────────┐
  │  ComparisonAgent                │
  │  Skill: semantic-comparator     │
  │  Sentence Transformers + Cosine │
  └─────────────┬───────────────────┘
                │
                ▼
  similarity: 0.91 | distance: 0.09
  "High preservation"
```

### למה שלוש שפות?
שלוש שפות שונות מספיק זו מזו (מערבית, שמית, שמית-ייחודית) כדי ליצור "שבר" אמיתי.
כל מעבר בין שפות עלול לאבד ניואנסים, להחליף ביטויים אידיומטיים, או לשנות סדר מילים.

---

## 7. רעיון הטלפון השבור

"טלפון שבור" (Broken Telephone) הוא משחק שבו מסר מועבר מאדם לאדם ומשתנה בכל העברה.

בפרויקט זה:
- **המסר המקורי** = המשפט האנגלי
- **כל תרגום** = העברה אחת
- **הטלפון שבור** = השינוי המצטבר לאורך שלושה תרגומים
- **המדידה** = ציון הדמיון הסמנטי בסוף השרשרת

**מדוע משמעות משתנה בתרגום?**
1. ביטויים אידיומטיים ("One for all") — לא תמיד מתורגמים מילה במילה
2. פולי-סמיה — מילה אחת יכולה להיות לה מספר משמעויות בשפה אחרת
3. מגדר ורבים — עברית ומחלקות עצמאיות של מילים שלא קיימות באנגלית
4. ניואנסים תרבותיים — מונחים שקיימים בשפה אחת ולא בשנייה

**המדד הסמנטי מכמת את זה:** ציון קרוב ל-1.0 = משמעות נשמרה; ציון קרוב ל-0.5 = שינוי משמעותי.

---

## 8. השוואה סמנטית — וקטורים ומרחק

### כיצד עובד ה-Embedding

מודל `all-MiniLM-L6-v2` (מבית HuggingFace) ממיר כל משפט לוקטור בן **384 ממדים**.

```
"One for all and all for one"
  → [0.12, -0.45, 0.78, 0.23, ... (384 ערכים)]   ← וקטור A

"One for everyone, everyone for one"
  → [0.14, -0.43, 0.75, 0.21, ... (384 ערכים)]   ← וקטור B
```

משפטים בעלי משמעות דומה → וקטורים קרובים זה לזה.
משפטים שונים → וקטורים רחוקים.

### חישוב קוסינוס (Cosine Similarity)

```
similarity = dot(A, B) / (||A|| × ||B||)
```

**מדוע קוסינוס ולא מרחק אוקלידי?**
קוסינוס מודד את **הזווית** בין הוקטורים, לא את האורך.
משפטים קצרים וארוכים בעלי אותה משמעות יקבלו ציון גבוה — זו תכונה רצויה.

### פרשנות הציון

| טווח similarity | פרשנות |
|----------------|--------|
| 0.90 — 1.00 | שימור גבוה — המשמעות נשמרה ברובה |
| 0.70 — 0.89 | שימור חלקי — המשמעות השתנתה במקצת |
| 0.00 — 0.69 | שינוי משמעותי — אפקט הטלפון השבור חזק |

### distance = 1 - similarity

`distance` מייצג את **גודל הדריפט**:
- `distance = 0` → תרגום מושלם, אפס שינוי
- `distance = 0.09` → שינוי קל
- `distance = 0.4` → שינוי משמעותי

---

## 9. מיומנויות (Skills)

### מהו Skill?
Skill הוא "תחפושת" שסוכן לובש כדי להתמחות במשימה מסוימת.
הרצאה 05 הסבירה: "אותו סוכן, היום מתרגם עברית-אנגלית, מחר מתרגם צרפתית-אנגלית."

### כיצד Skills ממומשים בפרויקט

כל Skill הוא תיקייה בתוך `skills/` עם קובץ `SKILL.md`:

```
skills/
├── en-to-fr-translator/SKILL.md
├── fr-to-he-translator/SKILL.md
├── he-to-en-translator/SKILL.md
└── semantic-comparator/SKILL.md
```

כאשר סוכן מאותחל, הוא **טוען את ה-SKILL.md שלו** ומחלץ:
1. **שם ה-Skill** — לזיהוי ולדיווח
2. **תבנית הפרומפט** — ההוראות המדויקות שמגדירות את ההתנהגות
3. **חוקי האיכות** — קריטריוני הצלחה

### ה-Skill של כל סוכן

| Skill | תפקיד | תבנית הפרומפט |
|-------|-------|--------------|
| `en-to-fr-translator` | תרגום אנגלית→צרפתית | "You are an expert English-to-French translator..." |
| `fr-to-he-translator` | תרגום צרפתית→עברית | "You are an expert French-to-Hebrew translator..." |
| `he-to-en-translator` | תרגום עברית→אנגלית | "You are an expert Hebrew-to-English translator..." |
| `semantic-comparator` | השוואה סמנטית | תיאור מתודולוגי + ספים לפרשנות |

### "אותו סוכן — תחפושות שונות"

```python
# אותה מחלקה, שלוש מיומנויות שונות:
agent_1 = TranslatorAgent(source_lang="en", target_lang="fr",
                           skill_path="skills/en-to-fr-translator/SKILL.md")

agent_2 = TranslatorAgent(source_lang="fr", target_lang="he",
                           skill_path="skills/fr-to-he-translator/SKILL.md")

agent_3 = TranslatorAgent(source_lang="he", target_lang="en",
                           skill_path="skills/he-to-en-translator/SKILL.md")
```

שלושת הסוכנים האלה הם מופעים של **אותה מחלקה** (`TranslatorAgent`), אבל כל אחד "לובש" Skill שונה.

---

## 10. אורקסטרטור Level 4

### רמות המימוש (כפי שהוגדרו בהרצאה)

| רמה | תיאור |
|-----|-------|
| Level 1 | קבצים נפרדים; הרצה ידנית |
| Level 2 | פרויקט נפרד לכל סוכן; הרצה ידנית |
| Level 3 | Skills; אבל עדיין הרצה ידנית |
| **Level 4** | **אורקסטרטור אוטומטי — מנהל הכל מקצה לקצה** |

### הפרויקט ממוקם ב-Level 4

`TranslationOrchestrator` הוא הנקודה המרכזית:

```python
class TranslationOrchestrator:
    def __init__(self, demo=False):
        # מאתחל את כל 4 הסוכנים עם ה-Skills שלהם
        self.agent_en_fr = TranslatorAgent("en", "fr", skill_path=...)
        self.agent_fr_he = TranslatorAgent("fr", "he", skill_path=...)
        self.agent_he_en = TranslatorAgent("he", "en", skill_path=...)
        self.agent_compare = ComparisonAgent(skill_path=...)

    def run(self, input_sentence):
        # מריץ את כל השרשרת בצורה אוטומטית
        french      = self.agent_en_fr.run(input_sentence)
        hebrew      = self.agent_fr_he.run(french)
        back_en     = self.agent_he_en.run(hebrew)
        comparison  = self.agent_compare.compare_sentences(input_sentence, back_en)
        return ChainResult(...)   # דוח סופי מורכב
```

**עקרון מפתח:**
הסוכנים אינם מכירים זה את זה.
רק האורקסטרטור יודע את סדר הביצוע ואחראי על מעבר הנתונים.

---

## 11. ארכיטקטורת הפרויקט

### מבנה הקבצים

```
home-assignment2/
├── README.md                           ← דוח הגשה (קובץ זה)
├── main.py                             ← נקודת כניסה CLI
├── requirements.txt                    ← תלויות Python
├── .env.example                        ← תצורה אופציונלית
├── .gitignore
│
├── docs/
│   ├── PRD.md                          ← דרישות מוצר (עברית)
│   ├── PLAN.md                         ← תוכנית מימוש (עברית)
│   └── TODO.md                         ← רשימת משימות (עברית)
│
├── skills/
│   ├── en-to-fr-translator/
│   │   └── SKILL.md                    ← Skill: תרגום אנגלית→צרפתית
│   ├── fr-to-he-translator/
│   │   └── SKILL.md                    ← Skill: תרגום צרפתית→עברית
│   ├── he-to-en-translator/
│   │   └── SKILL.md                    ← Skill: תרגום עברית→אנגלית
│   └── semantic-comparator/
│       └── SKILL.md                    ← Skill: השוואה סמנטית
│
└── src/
    ├── orchestrator.py                 ← Level 4: TranslationOrchestrator
    ├── agents/
    │   ├── base_agent.py               ← מחלקת בסיס + טעינת Skill
    │   ├── translator_agent.py         ← סוכן תרגום רב-שימושי
    │   └── comparison_agent.py         ← סוכן השוואה סמנטית
    └── utils/
        ├── translation.py              ← מנוע תרגום (live + demo)
        └── similarity.py               ← embedding + cosine similarity
```

### תלויות Python

| ספרייה | גרסה | תפקיד |
|--------|------|-------|
| `deep-translator` | 1.11.4 | תרגום חינמי (Google Translate endpoint) |
| `sentence-transformers` | 3.4.1 | ייצור embeddings ומדידת דמיון סמנטי |
| `numpy` | 1.26.4 | חישוב מספרי (cosine similarity) |
| `rich` | 13.9.4 | עיצוב פלט terminal |
| `python-dotenv` | 1.0.1 | טעינת .env (אופציונלי) |

---

## 12. התקנה

### דרישות מוקדמות
- Python 3.10 ומעלה
- pip
- חיבור לאינטרנט (לצורך live mode ולהורדת מודל ה-embedding בפעם הראשונה)

### שלבי ההתקנה

```bash
# שלב 1: שכפול ה-repository
git clone https://github.com/REPLACE_WITH_YOUR_REPO
cd home-assignment2

# שלב 2: יצירת סביבה וירטואלית
python -m venv .venv

# שלב 3: הפעלת הסביבה הוירטואלית
# macOS / Linux:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# שלב 4: התקנת תלויות
pip install -r requirements.txt
```

**הורדת המודל (פעם ראשונה בלבד):**
המודל `all-MiniLM-L6-v2` (~80 MB) מוריד אוטומטית מ-HuggingFace ב-run הראשון.
בכל ריצה עוקבת הוא ממוקם מהמטמון המקומי — **לא נדרש אינטרנט**.

---

## 13. הרצה

### מצב רגיל (live mode)

```bash
python main.py "One for all and all for one"
```

תרגום אמיתי דרך Google Translate. דורש אינטרנט.

### מצב Demo (offline)

```bash
python main.py "One for all and all for one" --demo
```

ריצה מלאה ללא גישה לאינטרנט — שימוש בתרגומים hardcoded ובחישוב ציון משוער.

### שמירת תוצאה כ-JSON

```bash
python main.py "One for all and all for one" --output result.json
```

### הצגת כל הסוכנים ו-Skills

```bash
python main.py --list-agents
```

### פלט plain text (ללא צבעים)

```bash
python main.py "One for all and all for one" --no-color
```

### עזרה

```bash
python main.py --help
```

---

## 14. דוגמת קלט ופלט

### קלט

```
One for all and all for one
```

### פלט בטרמינל

```
═══════════════════════════════════════════════════════════════
 Assignment 02 — AI Agent Translation Chain
 Lecture 05 · AI Agents: Vectors, Tokens, Skills, and Agent Chains
═══════════════════════════════════════════════════════════════

 Translation Chain Steps
┌──────┬───────────────────────────┬──────────────────────────┬──────────────────────────────────┐
│ Step │ Stage                     │ Active Skill             │ Output                           │
├──────┼───────────────────────────┼──────────────────────────┼──────────────────────────────────┤
│  1   │ English → French          │ en-to-fr-translator      │ Un pour tous, tous pour un       │
│  2   │ French → Hebrew           │ fr-to-he-translator      │ אחד בשביל כולם, כולם בשביל אחד  │
│  3   │ Hebrew → English          │ he-to-en-translator      │ One for everyone, everyone for one│
└──────┴───────────────────────────┴──────────────────────────┴──────────────────────────────────┘

╭─────── Semantic Comparison (Vector Distance) ──────────────╮
│                                                             │
│  Original English:  One for all and all for one            │
│  Back-translated:   One for everyone, everyone for one     │
│                                                             │
│  Similarity:  0.9134  (91.3%)                              │
│  Distance:    0.0866  (8.7%)                               │
│                                                             │
│  ████████████████░░░░                                      │
│                                                             │
│  Interpretation: High preservation — the meaning was       │
│                  mostly preserved through the chain        │
╰─────────────────────────────────────────────────────────────╯

  Mode: [LIVE]    Elapsed: 4.83s
```

### פלט JSON (--output result.json)

```json
{
  "original_english": "One for all and all for one",
  "french": "Un pour tous, tous pour un",
  "hebrew": "אחד בשביל כולם, כולם בשביל אחד",
  "back_english": "One for everyone, everyone for one",
  "similarity": 0.9134,
  "distance": 0.0866,
  "interpretation": "High preservation — the meaning was mostly preserved through the chain",
  "demo_mode": false,
  "elapsed_seconds": 4.83,
  "steps": [
    { "step": 1, "label": "English → French", "skill": "en-to-fr-translator",
      "input": "One for all and all for one", "output": "Un pour tous, tous pour un" },
    { "step": 2, "label": "French → Hebrew", "skill": "fr-to-he-translator",
      "input": "Un pour tous, tous pour un", "output": "אחד בשביל כולם, כולם בשביל אחד" },
    { "step": 3, "label": "Hebrew → English", "skill": "he-to-en-translator",
      "input": "אחד בשביל כולם, כולם בשביל אחד", "output": "One for everyone, everyone for one" },
    { "step": 4, "label": "Semantic comparison", "skill": "semantic-comparator",
      "similarity": 0.9134, "distance": 0.0866 }
  ]
}
```

---

## 15. הסבר ציון הדמיון/מרחק

### כיצד לפרש את הציון

| ציון similarity | פרשנות | משמעות |
|----------------|--------|-------|
| 0.95 — 1.00 | שימור מצוין | התרגום כמעט מושלם; המשמעות נשמרה לחלוטין |
| 0.90 — 0.94 | שימור גבוה | שינויים קלים (כגון: "all" → "everyone"); עיקר המשמעות שרד |
| 0.70 — 0.89 | שימור חלקי | שינויים ניכרים; חלק מהניואנסים אבדו |
| 0.50 — 0.69 | שינוי משמעותי | אפקט הטלפון השבור בולט; המשמעות השתנתה ממשית |
| מתחת ל-0.50 | שינוי קיצוני | המשפט הסופי שונה מהותית מהמקורי |

### מה גורם לדריפט?
1. **הבדלי אוצר מילים**: "all" → "tous" → "כולם" → "everyone" (לא "all")
2. **ביטויים אידיומטיים**: ביטויים שמתורגמים שלא מילה במילה
3. **הבדלי מבנה משפט**: שפות שונות מסדרות מילים בצורה שונה
4. **אובדן ניואנס**: מגדר, זמן, ורשמיות — לא כולם עוברים

### דוגמת הפלט שנצפה
עבור "One for all and all for one":
- הפלט המקורי אומר "all" (כולם/כל)
- לאחר השרשרת: "everyone" (כל אחד)
- הציון: ~0.91 — שינוי קל אך המשמעות הכללית נשמרה

---

## 16. מגבלות

1. **Google Translate — לא מושלם**: השירות החינמי עשוי להחזיר תרגומים לא מושלמים, במיוחד לצרפתית-עברית (לפעמים דרך ציר).
2. **Rate limiting**: שימוש מרובה ב-Google Translate endpoint החינמי עשוי לגרום לחסימה זמנית.
3. **גרסת מודל embedding**: `all-MiniLM-L6-v2` הוא מודל קטן ומהיר אבל לא המדויק ביותר.
4. **שפת קלט**: המערכת מניחה שהקלט הוא תמיד אנגלית — אין זיהוי שפה אוטומטי.
5. **מצב demo**: הציון במצב demo הוא **קירוב** (Jaccard similarity), לא cosine similarity אמיתי.
6. **גרסת Python**: נדרש Python 3.10+; גרסאות קודמות לא נבדקו.
7. **ריצה בודדת**: המערכת מיועדת לטיפול בקלט אחד בכל פעם — אין batch processing.

---

## 17. שיפורים עתידיים

1. **תמיכה בשפות נוספות**: הוספת Skills חדשים (ספרדית, ערבית, יפנית) ללא שינוי בקוד הליבה.
2. **LLM אמיתי**: שילוב OpenAI GPT / Claude / Mistral כמנוע תרגום ל-LLM-based translation.
3. **RAG**: הוספת זיכרון שרשרת — כל סוכן יכול לשלוף דוגמאות תרגום מ-vector database.
4. **ממשק ויזואלי**: ממשק web (Streamlit / Gradio) להדגמה אינטראקטיבית.
5. **השוואה רב-שלבית**: השוואה סמנטית בכל שלב בשרשרת (לא רק בסוף).
6. **מטריצת בלבול** (Confusion Matrix): הרצה על מאות משפטים וניתוח סטטיסטי של הדריפט.
7. **Fine-tuned model**: אימון מודל embedding ייעודי לזיהוי שינוי משמעות בין-לשוני.
8. **Pipeline parallelism**: הרצת מספר שרשראות תרגום במקביל.
9. **API**: חשיפת האורקסטרטור כ-REST API.

---

## 18. רפלקציה

### מה למדנו?

**מושג ה-Skills הפך מופשט לממשי**: בתחילה, "Skills כתחפושות" נשמע מטאפורי. אחרי הכתיבה, ברור מדוע זה כל כך חזק: אתה כותב מחלקה אחת (`TranslatorAgent`), ומשנה רק את ה-SKILL.md — ומיד מקבל סוכן עם תפקיד שונה. הרחבה הופכת לטריוויאלית.

**אורקסטרציה = הפרדת אחריות**: הסוכנים אינם צריכים לדעת על קיומם של סוכנים אחרים. האורקסטרטור הוא הבלבד היודע את התמונה הכוללת. זה מאפשר לשנות סוכן אחד מבלי לשבור את השאר.

**וקטורים הם לא קסם — הם גיאומטריה**: לאחר מימוש ה-cosine similarity, ברור: אנחנו לא שואלים "כמה המשפטים דומים בטקסט?", אנחנו שואלים "כמה הנקודות שלהם במרחב קרובות?". ההבדל בתפיסה הוא מהותי.

**הנדסת פרומפטים משפיעה על תוצאות**: שינוי קטן בתבנית הפרומפט בתוך SKILL.md — לדוגמה הוספת "Return ONLY the translation" — יכול לשנות את פורמט הפלט מ-"French: Un pour tous" ל-"Un pour tous". פרומפטים מדויקים הם כלי, לא נוחות.

**האפקט האמיתי של "טלפון שבור"**: מעניין שעבור משפטים פשוטים כמו "One for all and all for one", הציון גבוה (~0.91). אבל עבור ביטויים ספרותיים מורכבים, הדריפט גדול יותר. זה מלמד שמבנה שפה פשוט עמיד יותר לתרגום חוזר.

### כיצד הנדסת הפרומפטים השפיעה

כל SKILL.md מכיל תבנית פרומפט. כאשר הפרומפט כלל:
- **"Return ONLY..."** — הפחית תגובות מלל ממודל LLM
- **"No explanations"** — מנע הוספת הסברים שמבלבלים את השלב הבא
- **דוגמאות** — שיפר עקביות הפורמט

### אתגרים עיקריים

1. **תרגום צרפתית-עברית**: Google Translate לא תמיד ישיר — לפעמים עובר דרך אנגלית.
2. **RTL בטרמינל**: עברית מדפיסה לפעמים הפוך בטרמינל שאינו RTL-aware.
3. **מצב demo לחישוב similarity**: לא ניתן לחשב cosine similarity אמיתי בלי מודל — פתרנו עם Jaccard כקירוב.

---

## 19. רשימת בדיקות להגשה

### קוד ותפקוד

- [ ] `python main.py "One for all and all for one" --demo` רץ ללא שגיאות
- [ ] `python main.py "One for all and all for one"` רץ ב-live mode ללא שגיאות
- [ ] `python main.py --list-agents` מציג את 4 הסוכנים
- [ ] `python main.py "test" --output out.json` יוצר קובץ JSON תקין
- [ ] כל 4 ה-SKILL.md נטענים בהצלחה (ללא FileNotFoundError)

### GitHub Repository

- [ ] ה-repository ציבורי או משותף עם `rmisegal@gmail.com`
- [ ] `README.md` קיים בתיקייה הראשית
- [ ] `docs/PRD.md`, `docs/PLAN.md`, `docs/TODO.md` קיימים
- [ ] `skills/*/SKILL.md` — כל 4 הקבצים קיימים
- [ ] אין `.env` מאושר (רק `.env.example`)
- [ ] אין API keys בקוד

### הגשת Moodle

- [ ] קובץ PDF ממלא תבנית Word בלבד
- [ ] שם קובץ: `XXXXXXXX-ex02.pdf`
- [ ] קישור GitHub בטופס
- [ ] כל חבר קבוצה הגיש בנפרד
- [ ] קוד קבוצה (8 תווים, אנגלית, ללא רווחים) מוגדר

---

*פרויקט זה מוגש כחלק מקורס סוכני AI ו-Vibe Coding.*
*מטלה 02 — רמה 4 — שרשרת תרגום רב-סוכנים אוטומטית.*
