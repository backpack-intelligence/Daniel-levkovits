# Backpack Intelligence System

מערכת מודיעין אוטומטית לאיסוף מידע רלוונטי עבור פרויקט מערכת הנשיאה המודולרית.

## תכונות

המערכת אוספת מידע יומי מהמקורות הבאים:
- 📰 חדשות התעשייה (Google News)
- 💬 משוב משתמשים (Reddit)
- 💰 קמפיינים ומימון (Kickstarter/Indiegogo)
- 🎒 מוצרי מתחרים (Osprey, Gregory, Deuter)
- 📜 פטנטים חדשים (Google Patents)

הממצאים מתעדכנים אוטומטית בבסיס הנתונים ב-Notion שלך.

## התקנה

### 1. שכפול הפרויקט
```bash
git clone <repository-url>
cd backpack-intelligence
```

### 2. התקנת תלויות
```bash
pip install -r requirements.txt
```

### 3. הגדרת משתני סביבה
העתק את `.env.example` ל-`.env` ומלא את הערכים:
```bash
cp .env.example .env
```

ערוך את `.env` והוסף:
- `NOTION_API_KEY` - מפתח API של Notion
- `NOTION_DATABASE_ID` - מזהה בסיס הנתונים ב-Notion
- מפתחות API נוספים (Reddit, OpenAI וכו')

### 4. הגדרת Notion

1. צור אינטגרציה ב-Notion: https://www.notion.so/my-integrations
2. העתק את ה-API Key
3. צור Database חדש ב-Notion עם השדות הבאים:
   - **Title** (כותרת) - text
   - **Source** (מקור) - select
   - **Category** (קטגוריה) - select
   - **Link** (קישור) - url
   - **Summary** (סיכום) - text
   - **Relevance** (רלוונטיות) - select (High/Medium/Low)
   - **Date** (תאריך) - date
4. שתף את ה-Database עם האינטגרציה שיצרת
5. העתק את מזהה ה-Database (מה-URL)

## הרצה מקומית

```bash
python src/main.py
```

## הגדרת GitHub Actions (אוטומציה)

1. העלה את הפרויקט ל-GitHub
2. הוסף Secrets ב-Repository Settings:
   - `NOTION_API_KEY`
   - `NOTION_DATABASE_ID`
   - מפתחות נוספים לפי הצורך

המערכת תרוץ אוטומטית כל יום ב-8:00 בבוקר (ניתן לשנות ב-`.github/workflows/daily-research.yml`)

## מבנה הפרויקט

```
.
├── src/
│   ├── main.py                 # נקודת הכניסה הראשית
│   ├── notion_client.py        # חיבור ל-Notion
│   ├── config.py              # קריאת הגדרות
│   └── scrapers/              # מודולי איסוף מידע
│       ├── news_scraper.py
│       ├── reddit_scraper.py
│       ├── crowdfunding_scraper.py
│       ├── competitor_scraper.py
│       └── patent_scraper.py
├── config.yaml                # הגדרות חיפוש
├── requirements.txt           # תלויות Python
└── .github/workflows/         # אוטומציה
```

## התאמה אישית

ערוך את `config.yaml` כדי להתאים:
- מילות מפתח לחיפוש
- מקורות מידע
- פילטרים
- תדירות הרצה

## תמיכה

לשאלות או בעיות, פתח Issue ב-GitHub.
