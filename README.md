# kodi-mybuild

מאגר Kodi פרטי: ויזארד MyBuild, סקין MyBuild בסגנון נטפליקס, ומאגר לעדכונים אוטומטיים.
כל התוכן בבילד חוקי.

## התקנה ראשונה
1. מתקינים את `repository.mybuild-1.0.0.zip` דרך **הגדרות ← הרחבות ← התקן מקובץ zip**.
2. **התקן ממאגר ← MyBuild Repository ← הרחבות תוכניות/וידאו ← MyBuild Wizard**.
3. מריצים את הוויזארד ובוחרים בעיצוב MyBuild.

משם והלאה כל עדכון מגיע אוטומטית.

## מבנה
- `src/` – קוד המקור של ההרחבות (ויזארד, סקין, מאגר)
- `repo/` – הקבצים ש-Kodi מוריד (addons.xml, md5, zips) – נוצרים אוטומטית
- `tools/build_repo.py` – בונה את `repo/` מתוך `src/`
- `tools/gen_*.py` – מחוללי ה-XML והגרפיקה של הסקין

## עדכון גרסה
מעלים את מספר הגרסה ב-`src/<addon>/addon.xml`, מריצים `python3 tools/build_repo.py` ודוחפים.
