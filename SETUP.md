# 🚀 מדריך התקנה והגדרה

## שלב 1: הכנת סביבת העבודה

### 1.1 התקן Python
וודא שיש לך Python 3.9 ומעלה:
```bash
python --version
```

אם אין, התקן מ: https://www.python.org/downloads/

### 1.2 התקן את התלויות
```bash
cd ~/projects/backpack-intelligence
pip install -r requirements.txt
```

---

## שלב 2: הגדרת Notion

### 2.1 צור אינטגרציה ב-Notion

1. גש ל: https://www.notion.so/my-integrations
2. לחץ על "+ New integration"
3. תן לה שם: "Backpack Intelligence"
4. בחר את ה-Workspace שלך
5. **העתק את ה-Internal Integration Token** (זה ה-API Key שלך)

### 2.2 צור Database ב-Notion

1. פתח את דף ה-Notion שלך (היכן שיש לך את מסמכי הפרויקט)
2. צור Database חדש:
   - לחץ על `+` ← בחר `Database` ← `Table - Inline`
   - תן לו שם: "Intelligence Findings"

3. הוסף את השדות הבאים (Properties):

| שם השדה | סוג | אפשרויות (אם רלוונטי) |
|---------|-----|----------------------|
| Title | Title | - |
| Source | Select | Google News, Reddit, Kickstarter, Indiegogo, Competitor Website, Patent Database |
| Category | Select | Market Research, Competitor Product, User Feedback, Funding/Investment, Technology/Patent, Industry News |
| Link | URL | - |
| Summary | Text | - |
| Relevance | Select | High, Medium, Low |
| Date | Date | - |

### 2.3 שתף את ה-Database עם האינטגרציה

1. פתח את ה-Database
2. לחץ על `•••` (פינה ימנית עליונה)
3. בחר `+ Add connections`
4. בחר את האינטגרציה "Backpack Intelligence" שיצרת
5. לחץ `Confirm`

### 2.4 העתק את מזהה ה-Database

מה-URL של ה-Database, העתק את המזהה:
```
https://www.notion.so/[workspace]/[DATABASE_ID]?v=...
                                 ^^^^^^^^^^^^
                                 זה המזהה
```

המזהה הוא ה-32 תווים לפני הסימן `?`

---

## שלב 3: הגדרת Reddit API (אופציונלי אבל מומלץ)

### 3.1 צור Reddit App

1. גש ל: https://www.reddit.com/prefs/apps
2. גלול למטה ולחץ "create another app..."
3. מלא:
   - **name**: Backpack Intelligence
   - **type**: בחר `script`
   - **description**: Research tool
   - **redirect uri**: http://localhost:8080
4. לחץ "create app"

### 3.2 העתק את הפרטים

- **Client ID**: המחרוזת מתחת לשם האפליקציה (14 תווים)
- **Client Secret**: לחץ על "edit" אם צריך לראות

---

## שלב 4: הגדרת קובץ .env

צור קובץ `.env` בתיקיית הפרויקט:

```bash
cp .env.example .env
```

ערוך את הקובץ `.env` והוסף את הערכים שלך:

```env
# חובה - Notion
NOTION_API_KEY=secret_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
NOTION_DATABASE_ID=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# מומלץ - Reddit
REDDIT_CLIENT_ID=xxxxxxxxxxxxxx
REDDIT_CLIENT_SECRET=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
REDDIT_USER_AGENT=BackpackResearch/1.0

# אופציונלי - OpenAI (לסיכומים חכמים)
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

---

## שלב 5: בדיקת הגדרה

הרץ בדיקה ראשונה:

```bash
python src/main.py
```

אם הכל עובד, תראה:
```
🎒 Backpack Intelligence System Starting
✓ Configuration validated
✓ Notion client initialized
🔍 Searching for news...
...
✓ Successfully added X findings to Notion
```

---

## שלב 6: העלאה ל-GitHub ואוטומציה

### 6.1 צור Repository ב-GitHub

1. גש ל: https://github.com/new
2. תן שם: `backpack-intelligence`
3. בחר `Private` (מומלץ)
4. **אל תוסיף** README, .gitignore, או license (כבר יש לנו)
5. לחץ "Create repository"

### 6.2 העלה את הקוד

```bash
cd ~/projects/backpack-intelligence

# אתחל git
git init
git add .
git commit -m "Initial commit: Backpack Intelligence System"

# חבר ל-GitHub (החלף USERNAME בשם המשתמש שלך)
git remote add origin https://github.com/USERNAME/backpack-intelligence.git
git branch -M main
git push -u origin main
```

### 6.3 הוסף Secrets ל-GitHub

1. גש ל-Repository שלך ב-GitHub
2. לחץ `Settings` (למעלה)
3. בצד שמאל: `Secrets and variables` → `Actions`
4. לחץ `New repository secret` והוסף:

| שם ה-Secret | ערך |
|------------|------|
| `NOTION_API_KEY` | ה-API Key מ-Notion |
| `NOTION_DATABASE_ID` | מזהה ה-Database |
| `REDDIT_CLIENT_ID` | Reddit Client ID (אם יש) |
| `REDDIT_CLIENT_SECRET` | Reddit Secret (אם יש) |
| `REDDIT_USER_AGENT` | `BackpackResearch/1.0` |

### 6.4 הפעל ידנית פעם ראשונה

1. גש ל-`Actions` ב-Repository
2. בחר את ה-workflow "Daily Intelligence Gathering"
3. לחץ `Run workflow` → `Run workflow`
4. המתן כדקה ובדוק שהכל עבד

---

## שלב 7: התאמה אישית

### 7.1 שנה זמן הרצה

ערוך `.github/workflows/daily-research.yml`:

```yaml
schedule:
  - cron: '0 8 * * *'  # 8:00 AM UTC
```

דוגמאות:
- `0 5 * * *` - 5:00 AM UTC (8:00 בבוקר בישראל בחורף)
- `0 20 * * *` - 8:00 PM UTC
- `0 8,20 * * *` - פעמיים ביום: 8 AM ו-8 PM

### 7.2 שנה מילות מפתח

ערוך `config.yaml` והוסף/הסר מילות מפתח:

```yaml
keywords:
  primary:
    - "modular backpack"
    - "המילות שלך כאן"
```

### 7.3 הוסף מתחרים

הוסף ב-`config.yaml`:

```yaml
competitor_sites:
  - url: "https://www.new-competitor.com"
    name: "New Competitor"
    pages:
      - "/products"
```

---

## 🎉 סיימת!

המערכת כעת תרוץ אוטומטית כל יום ותעדכן את ה-Notion שלך עם ממצאים חדשים.

### בדיקת סטטוס

- **לוגים**: בדוק ב-Actions → בחר run אחרון → לחץ על "gather-intelligence"
- **Notion**: בדוק את ה-Database שלך

### תמיכה

אם משהו לא עובד:
1. בדוק את הלוגים ב-Actions
2. וודא שכל ה-Secrets מוגדרים נכון
3. בדוק שה-Database משותף עם האינטגרציה

---

## טיפים למתקדמים

### הרצה מקומית עם תזמון
אם אתה רוצה שזה ירוץ מקומית (לא ב-GitHub Actions):

**Mac/Linux:**
```bash
# הוסף ל-crontab
crontab -e

# הוסף שורה:
0 8 * * * cd ~/projects/backpack-intelligence && python src/main.py
```

**Windows:**
השתמש ב-Task Scheduler

### Logs
כל הרצה שומרת לוג ב-`intelligence.log`
