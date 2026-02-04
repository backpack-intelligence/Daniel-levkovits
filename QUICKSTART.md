# ⚡ התחלה מהירה (5 דקות)

## מה צריך לעשות עכשיו:

### 1️⃣ הגדר Notion (3 דקות)

**צור אינטגרציה:**
- 🔗 https://www.notion.so/my-integrations → "+ New integration"
- תן שם "Backpack Intelligence"
- 📋 העתק את ה-API Key

**צור Database:**
- פתח Notion → צור `Database (Table)`
- תן שם "Intelligence Findings"
- הוסף את השדות האלה:

| שם | סוג | אפשרויות |
|----|-----|---------|
| Title | Title | - |
| Source | Select | `Google News, Reddit, Kickstarter, Indiegogo, Competitor Website, Patent Database` |
| Category | Select | `Market Research, Competitor Product, User Feedback, Funding/Investment, Technology/Patent, Industry News` |
| Link | URL | - |
| Summary | Text | - |
| Relevance | Select | `High, Medium, Low` |
| Date | Date | - |

**שתף את ה-Database:**
- לחץ `•••` → `Add connections` → בחר את האינטגרציה שלך
- 📋 העתק את מזהה ה-Database מה-URL

---

### 2️⃣ הגדר Reddit (2 דקות - אופציונלי)

- 🔗 https://www.reddit.com/prefs/apps → "create another app"
- type: `script`
- redirect: `http://localhost:8080`
- 📋 העתק Client ID ו-Secret

---

### 3️⃣ הגדר את הקוד (1 דקה)

```bash
# התקן תלויות
pip install -r requirements.txt

# צור .env
cp .env.example .env
```

**ערוך `.env`** והוסף את הערכים שלך:
```env
NOTION_API_KEY=secret_xxxx...
NOTION_DATABASE_ID=xxxx...
REDDIT_CLIENT_ID=xxxx (אופציונלי)
REDDIT_CLIENT_SECRET=xxxx (אופציונלי)
```

---

### 4️⃣ הרץ!

```bash
python src/main.py
```

אמור לראות:
```
🎒 Backpack Intelligence System Starting
✓ Configuration validated
🔍 Searching for news...
✓ Successfully added X findings to Notion
```

בדוק את ה-Notion Database שלך - אמורים להיות שם ממצאים חדשים! 🎉

---

## 🚀 השלב הבא: אוטומציה

רוצה שזה ירוץ אוטומטית כל יום?

### אופציה 1: GitHub Actions (מומלץ - חינמי)

1. צור Repository ב-GitHub (private)
2. העלה את הקוד:
   ```bash
   git remote add origin https://github.com/USERNAME/backpack-intelligence.git
   git push -u origin main
   ```
3. הוסף Secrets ב-GitHub (Settings → Secrets → Actions):
   - `NOTION_API_KEY`
   - `NOTION_DATABASE_ID`
   - `REDDIT_CLIENT_ID` (אם יש)
   - `REDDIT_CLIENT_SECRET` (אם יש)
4. ✅ זהו! ירוץ אוטומטית כל יום ב-8 בבוקר

### אופציה 2: הרצה מקומית עם Cron

Mac/Linux:
```bash
crontab -e
# הוסף:
0 8 * * * cd ~/projects/backpack-intelligence && python src/main.py
```

---

## 📚 מסמכים נוספים

- **SETUP.md** - מדריך מפורט עם כל הפרטים
- **README.md** - מבט כללי על המערכת
- **config.yaml** - התאמה אישית של חיפושים

---

## 🆘 עזרה

**שגיאה: "NOTION_API_KEY is not set"**
→ וודא שיצרת קובץ `.env` עם הערכים הנכונים

**שגיאה: "Failed to add to Notion"**
→ וודא ששיתפת את ה-Database עם האינטגרציה

**לא מוצא כלום**
→ זה נורמלי בהרצה ראשונה. נסה מחר או שנה מילות מפתח ב-`config.yaml`

---

🎒 **בהצלחה עם המחקר!**
