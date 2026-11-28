# -*- coding: utf-8 -*-
"""MyBuild - מסך קטגוריות: ילדים, תיעודי, מדע, בישול, חדשות ועוד.

כל פריט הוא חיפוש ב-YouTube או קיצור לתוסף מותקן.
להוספת פריטים: עורכים את CATEGORIES בלבד.
"""
import json
import os
import sys
from urllib.parse import parse_qsl, quote_plus, urlencode

import xbmc
import xbmcaddon
import xbmcgui
import xbmcplugin
import xbmcvfs

ADDON = xbmcaddon.Addon()
HANDLE = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else -1
BASE = sys.argv[0] if sys.argv else "plugin://plugin.program.mybuild.wizard/"
ICON = ADDON.getAddonInfo("icon")
FANART = ADDON.getAddonInfo("fanart")

YT = "plugin://plugin.video.youtube/kodion/search/query/?q=%s"


def yt(title, query):
    return (title, YT % quote_plus(query), True)


def addon(title, addon_id):
    return (title, "plugin://%s/" % addon_id, True, addon_id)


# (מזהה, כותרת, תיאור, פריטים)
CATEGORIES = [
    ("movies", "סרטים חינמיים וחוקיים", "סרטים מלאים מערוצים רשמיים שמפרסמים בחינם", [
        yt("FilmRise - סרטים", "FilmRise full movie"),
        yt("Popcornflix", "Popcornflix full movie"),
        yt("סרטים ישראליים - כאן", "כאן סרט ישראלי מלא"),
        yt("קלאסיקות", "classic movie public domain full"),
        yt("סרטים קצרים", "award winning short film"),
        addon("Vimeo - קולנוע עצמאי", "plugin.video.vimeo"),
    ]),
    ("series", "סדרות חינמיות", "פרקים מלאים מערוצים רשמיים", [
        yt("כאן 11 - פרקים מלאים", "כאן 11 פרק מלא"),
        yt("FilmRise TV", "FilmRise TV full episode"),
        yt("סדרות תיעודיות", "documentary series full episode"),
    ]),
    ("kids", "ילדים", "שירים, סדרות וסיפורים לילדים", [
        yt("שירי ילדים בעברית", "שירי ילדים בעברית"),
        yt("ערוץ הופ!", "ערוץ הופ ילדים"),
        yt("כאן חינוכית - ילדים", "כאן חינוכית ילדים"),
        yt("סיפורים מוקראים בעברית", "סיפור לילדים מוקרא בעברית"),
        yt("שירי ערש", "שירי ערש בעברית להירדם"),
        yt("Sesame Street", "Sesame Street"),
        yt("Cocomelon", "Cocomelon nursery rhymes"),
        yt("National Geographic Kids", "National Geographic Kids"),
        yt("TED-Ed (לילדים גדולים)", "TED-Ed"),
    ]),
    ("docu", "תיעודי", "סרטים תיעודיים מערוצים רשמיים", [
        addon("ARTE", "plugin.video.arteplussept"),
        yt("כאן דוקו", "כאן דוקו סרט תיעודי"),
        yt("DW Documentary", "DW Documentary"),
        yt("National Geographic", "National Geographic documentary"),
        yt("BBC Earth", "BBC Earth"),
        yt("היסטוריה", "history documentary full"),
    ]),
    ("science", "מדע וידע", "הרצאות, חלל וטכנולוגיה", [
        addon("TED Talks", "plugin.video.ted.talks"),
        yt("Kurzgesagt", "Kurzgesagt"),
        yt("Veritasium", "Veritasium"),
        yt("NASA", "NASA"),
        yt("הרצאות בעברית", "הרצאה מרתקת בעברית"),
    ]),
    ("food", "בישול", "מתכונים ותוכניות אוכל", [
        yt("מתכונים בעברית", "מתכון קל בעברית"),
        yt("Gordon Ramsay", "Gordon Ramsay"),
        yt("Tasty", "Tasty recipes"),
        yt("אפייה", "מתכון עוגה בעברית"),
    ]),
    ("travel", "טיולים וטבע", "מסלולים, ערים ונופים ב-4K", [
        yt("טיולים בישראל", "טיול בישראל מסלול"),
        yt("סיורי הליכה 4K", "4K walking tour"),
        yt("נופים מרגיעים", "4K nature relaxing"),
    ]),
    ("news", "חדשות", "ערוצי חדשות רשמיים", [
        yt("כאן חדשות", "כאן חדשות"),
        yt("i24NEWS", "i24NEWS"),
        yt("DW News", "DW News"),
    ]),
    ("comedy", "קומדיה וסטנדאפ", "סטנדאפ ומערכונים", [
        yt("סטנדאפ ישראלי", "סטנדאפ ישראלי"),
        yt("ארץ נהדרת", "ארץ נהדרת מערכון"),
        yt("Stand-up", "stand up comedy"),
    ]),
    ("sport", "ספורט", "תקצירים מערוצים רשמיים", [
        yt("תקצירי כדורגל", "תקציר משחק כדורגל"),
        yt("NBA Highlights", "NBA highlights"),
    ]),
    ("fitness", "כושר ובריאות", "אימונים ויוגה בבית", [
        yt("אימון בבית בעברית", "אימון כושר בבית בעברית"),
        yt("Yoga with Adriene", "Yoga with Adriene"),
        yt("אימון 20 דקות", "20 minute workout"),
        yt("מדיטציה", "מדיטציה מודרכת בעברית"),
    ]),
    ("learn", "ללמוד משהו חדש", "שפות, מחשבים וקורסים", [
        yt("אנגלית", "ללמוד אנגלית בעברית"),
        yt("Khan Academy", "Khan Academy"),
        yt("מחשבים ו-AI", "מדריך בינה מלאכותית בעברית"),
        yt("CrashCourse", "CrashCourse"),
    ]),
    ("diy", "עשה זאת בעצמך", "תיקונים, נגרות וגינון", [
        yt("תיקונים בבית", "תיקון בבית מדריך בעברית"),
        yt("נגרות", "woodworking project"),
        yt("גינון", "גינון למתחילים"),
    ]),
    ("animals", "בעלי חיים", "חיות, טבע ומצלמות חיות", [
        yt("חיות מצחיקות", "funny animals compilation"),
        yt("מצלמות טבע חיות", "live wildlife camera"),
        yt("Nat Geo Wild", "Nat Geo Wild"),
    ]),
    ("cars", "רכב", "ביקורות רכב ומוטורספורט", [
        yt("ביקורות רכב בעברית", "מבחן דרכים רכב"),
        yt("Top Gear", "Top Gear official"),
        yt("Formula 1", "Formula 1 highlights"),
    ]),
    ("games", "גיימינג", "משחקים, ביקורות וטריילרים", [
        yt("טריילרים", "official game trailer"),
        yt("גיימינג בעברית", "גיימינג בעברית"),
    ]),
    ("podcasts", "פודקאסטים", "פודקאסטים בווידאו", [
        yt("פודקאסטים בעברית", "פודקאסט בעברית פרק"),
        yt("פודקאסטים באנגלית", "podcast full episode"),
    ]),
    ("relax", "רגיעה ושינה", "אח מבוער, גשם ונופים", [
        yt("אח בוערת", "fireplace 4K"),
        yt("גשם לשינה", "rain sounds sleep"),
        yt("אקווריום", "aquarium 4K"),
    ]),
    ("music", "מוזיקה", "קליפים והופעות", [
        yt("קליפים ישראלים", "קליפ ישראלי חדש"),
        yt("להיטים", "top hits official video"),
        yt("מוזיקה רגועה", "relaxing music"),
    ]),
]


# מילת חיפוש שמתווספת לחיפוש בתוך קטגוריה
CAT_HINT = {"kids": "לילדים", "docu": "documentary", "science": "science", "food": "מתכון",
            "travel": "travel 4K", "news": "חדשות", "comedy": "סטנדאפ", "sport": "highlights",
            "music": "official video", "movies": "full movie", "series": "full episode",
            "fitness": "workout", "learn": "מדריך", "diy": "DIY", "animals": "animals",
            "cars": "review", "games": "gameplay", "podcasts": "podcast", "relax": "relaxing"}

HISTORY_FILE = "special://profile/addon_data/%s/search_history.json" % ADDON.getAddonInfo("id")


def rpc(method, params=None):
    req = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}
    try:
        return json.loads(xbmc.executeJSONRPC(json.dumps(req))).get("result") or {}
    except Exception:  # noqa
        return {}


def load_history():
    try:
        f = xbmcvfs.File(HISTORY_FILE)
        data = json.loads(f.read() or "[]")
        f.close()
        return data
    except Exception:  # noqa
        return []


def save_history(items):
    xbmcvfs.mkdirs(os.path.dirname(xbmcvfs.translatePath(HISTORY_FILE)))
    f = xbmcvfs.File(HISTORY_FILE, "w")
    f.write(json.dumps(items[:20], ensure_ascii=False))
    f.close()


def remember(query):
    hist = [q for q in load_history() if q != query]
    save_history([query] + hist)


def url(**kw):
    return "%s?%s" % (BASE, urlencode(kw))


def li(title, desc="", icon=None):
    item = xbmcgui.ListItem(label=title)
    item.setArt({"icon": icon or ICON, "thumb": icon or ICON, "fanart": FANART})
    item.getVideoInfoTag().setPlot(desc)
    return item


def has_addon(aid):
    return xbmc.getCondVisibility("System.HasAddon(%s)" % aid)


def root():
    xbmcplugin.setPluginCategory(HANDLE, "MyBuild")
    xbmcplugin.addDirectoryItem(HANDLE, url(action="search"),
                                li("חיפוש", "חיפוש בספרייה שלך וב-YouTube"), True)
    xbmcplugin.addDirectoryItem(HANDLE, url(action="continue"),
                                li("המשך צפייה", "סרטים ופרקים שהתחלת בספרייה"), True)
    for cid, title, desc, _items in CATEGORIES:
        xbmcplugin.addDirectoryItem(HANDLE, url(cat=cid), li(title, desc), True)
    xbmcplugin.addDirectoryItem(HANDLE, url(action="update"),
                                li("בדיקת עדכונים לבילד ולסקין", "מוריד עכשיו את הגרסה האחרונה מהמאגר"), False)
    xbmcplugin.addDirectoryItem(HANDLE, url(action="fitscreen"),
                                li("התאמת המסך (ביטול זום וצבעי ברירת מחדל)", "אם חלק מהמסך חתוך בצדדים"), False)
    xbmcplugin.addDirectoryItem(HANDLE, url(action="estuary"),
                                li("מעבר זמני לסקין Estuary", "חזרה לסקין הרגיל של Kodi"), False)
    xbmcplugin.addDirectoryItem(HANDLE, url(action="wizard"),
                                li("ויזארד התקנה ועיצוב", "התקנת תוספים, עיצוב והגדרות"), False)
    xbmcplugin.endOfDirectory(HANDLE)


def category(cid):
    cat = next((c for c in CATEGORIES if c[0] == cid), None)
    if not cat:
        return
    xbmcplugin.setPluginCategory(HANDLE, cat[1])
    xbmcplugin.addDirectoryItem(HANDLE, url(action="search", cat=cid),
                                li("חיפוש ב%s" % cat[1], cat[2]), True)
    for entry in cat[3]:
        title, path, folder = entry[0], entry[1], entry[2]
        need = entry[3] if len(entry) > 3 else "plugin.video.youtube"
        if not has_addon(need):
            continue
        try:
            icon = xbmcaddon.Addon(need).getAddonInfo("icon") if len(entry) > 3 else None
        except Exception:  # noqa
            icon = None
        xbmcplugin.addDirectoryItem(HANDLE, path, li(title, cat[2], icon), folder)
    xbmcplugin.endOfDirectory(HANDLE)


def search_menu(cid=""):
    xbmcplugin.setPluginCategory(HANDLE, "חיפוש")
    xbmcplugin.addDirectoryItem(HANDLE, url(action="newsearch", cat=cid),
                                li("חיפוש חדש", "הקלד מה לחפש"), True)
    for q in load_history():
        item = li("" + q, "חיפוש קודם")
        item.addContextMenuItems([("מחק מההיסטוריה", "RunPlugin(%s)" % url(action="delhist", q=q)),
                                  ("נקה את כל ההיסטוריה", "RunPlugin(%s)" % url(action="clearhist"))])
        xbmcplugin.addDirectoryItem(HANDLE, url(action="results", q=q, cat=cid), item, True)
    xbmcplugin.endOfDirectory(HANDLE, cacheToDisc=False)


def new_search(cid=""):
    kb = xbmc.Keyboard("", "מה לחפש?")
    kb.doModal()
    q = kb.getText().strip() if kb.isConfirmed() else ""
    if not q:
        xbmcplugin.endOfDirectory(HANDLE, succeeded=False)
        return
    remember(q)
    results(q, cid)


def results(q, cid=""):
    xbmcplugin.setPluginCategory(HANDLE, "תוצאות: " + q)
    xbmcplugin.setContent(HANDLE, "videos")
    flt = {"field": "title", "operator": "contains", "value": q}
    # 1. הספרייה המקומית (סרטים וסדרות שהוספת ל-Kodi)
    for m in rpc("VideoLibrary.GetMovies", {"filter": flt, "properties": ["file", "art", "plot", "year"],
                                             "limits": {"end": 25}}).get("movies", []):
        item = li("%s (%s)" % (m["label"], m.get("year", "")), m.get("plot", ""))
        item.setArt(m.get("art", {}))
        item.setProperty("IsPlayable", "true")
        xbmcplugin.addDirectoryItem(HANDLE, m["file"], item, False)
    for t in rpc("VideoLibrary.GetTVShows", {"filter": flt, "properties": ["art", "plot"],
                                              "limits": {"end": 25}}).get("tvshows", []):
        item = li("" + t["label"], t.get("plot", ""))
        item.setArt(t.get("art", {}))
        xbmcplugin.addDirectoryItem(HANDLE, "videodb://tvshows/titles/%d/" % t["tvshowid"], item, True)
    # 2. YouTube
    if has_addon("plugin.video.youtube"):
        full = ("%s %s" % (q, CAT_HINT.get(cid, ""))).strip()
        xbmcplugin.addDirectoryItem(HANDLE, YT % quote_plus(full),
                                    li("YouTube: " + full, "תוצאות חיפוש ב-YouTube"), True)
    xbmcplugin.endOfDirectory(HANDLE, cacheToDisc=False)


def continue_watching():
    xbmcplugin.setPluginCategory(HANDLE, "המשך צפייה")
    xbmcplugin.setContent(HANDLE, "videos")
    flt = {"field": "inprogress", "operator": "true", "value": ""}
    found = False
    for m in rpc("VideoLibrary.GetMovies", {"filter": flt, "properties": ["file", "art", "plot"]}).get("movies", []):
        item = li("" + m["label"], m.get("plot", ""))
        item.setArt(m.get("art", {}))
        item.setProperty("IsPlayable", "true")
        xbmcplugin.addDirectoryItem(HANDLE, m["file"], item, False)
        found = True
    for e in rpc("VideoLibrary.GetEpisodes", {"filter": flt, "properties": ["file", "art", "plot", "showtitle",
                                                                            "season", "episode"]}).get("episodes", []):
        item = li("%s  S%02dE%02d" % (e.get("showtitle", ""), e.get("season", 0), e.get("episode", 0)),
                  e.get("plot", ""))
        item.setArt(e.get("art", {}))
        item.setProperty("IsPlayable", "true")
        xbmcplugin.addDirectoryItem(HANDLE, e["file"], item, False)
        found = True
    if not found:
        xbmcplugin.addDirectoryItem(HANDLE, url(), li("אין כרגע תוכן בהמשך צפייה",
                                                      "מופיע כאן תוכן מהספרייה המקומית שהתחלת לראות"), True)
    xbmcplugin.endOfDirectory(HANDLE, cacheToDisc=False)


def run():
    params = dict(parse_qsl(sys.argv[2][1:])) if len(sys.argv) > 2 else {}
    if params.get("action") == "color":
        theme = params.get("c", "defaults")
        rpc("Settings.SetSettingValue", {"setting": "lookandfeel.skincolors",
                                         "value": "SKINDEFAULT" if theme == "defaults" else theme})
        return
    if params.get("action") == "update":
        xbmc.executebuiltin("UpdateAddonRepos")
        xbmc.executebuiltin("UpdateLocalAddons")
        xbmcgui.Dialog().notification("MyBuild", "בודק עדכונים... הם יותקנו תוך דקה", ICON, 6000)
        return
    if params.get("action") == "fitscreen":
        rpc("Settings.SetSettingValue", {"setting": "lookandfeel.skinzoom", "value": 0})
        rpc("Settings.SetSettingValue", {"setting": "lookandfeel.skincolors", "value": "SKINDEFAULT"})
        xbmcgui.Dialog().notification("MyBuild", "המסך הותאם", ICON, 4000)
        return
    if params.get("action") == "estuary":
        rpc("Settings.SetSettingValue", {"setting": "lookandfeel.skin", "value": "skin.estuary"})
        xbmc.sleep(3000)
        xbmc.executebuiltin("SendClick(11)")
        return
    if params.get("action") == "wizard" or HANDLE < 0:
        import default
        default.main()
    elif params.get("action") == "search":
        search_menu(params.get("cat", ""))
    elif params.get("action") == "newsearch":
        new_search(params.get("cat", ""))
    elif params.get("action") == "results":
        results(params["q"], params.get("cat", ""))
    elif params.get("action") == "continue":
        continue_watching()
    elif params.get("action") == "delhist":
        save_history([q for q in load_history() if q != params.get("q")])
        xbmc.executebuiltin("Container.Refresh")
    elif params.get("action") == "clearhist":
        save_history([])
        xbmc.executebuiltin("Container.Refresh")
    elif "cat" in params:
        category(params["cat"])
    else:
        root()


if __name__ == "__main__":
    run()
