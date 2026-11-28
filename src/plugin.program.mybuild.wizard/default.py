# -*- coding: utf-8 -*-
"""MyBuild Wizard - בילד חוקי ל-Kodi (Android, Kodi 21+).

מה הוויזארד עושה:
  1. מתקין תוספים חוקיים מהמאגר הרשמי של Kodi (סרטים, סדרות, תיעודי, הרצאות).
  2. מגדיר עברית, כתוביות בעברית ופונט שתומך בעברית.
  3. מעצב את הסקין: Arctic Horizon 2 אם זמין במאגר, אחרת Estuary בעיצוב כהה ונקי.
  4. מוסיף קיצורי דרך ל"מועדפים" כדי שהכול יהיה במרחק לחיצה אחת.
  5. מכוונן ביצועים (באפר) לאנדרואיד.
"""
import json
import re
import xbmc
import xbmcaddon
import xbmcgui
import xbmcvfs

ADDON = xbmcaddon.Addon()
NAME = "MyBuild"
DIALOG = xbmcgui.Dialog()

# תוספים חוקיים מהמאגר הרשמי של Kodi (Kodi Add-on repository).
# (id, שם בעברית, קטגוריה, האם להוסיף למועדפים)
ADDONS = [
    ("plugin.video.youtube", "YouTube", "סרטים, סדרות וערוצים", True),
    ("plugin.video.vimeo", "Vimeo", "סרטים קצרים ועצמאיים", True),
    ("plugin.video.arteplussept", "ARTE", "סרטים ותיעודיים אירופאיים", True),
    ("plugin.video.ted.talks", "TED Talks", "הרצאות מעניינות", True),
    ("plugin.video.composite_for_plex", "Plex (Composite)", "הספרייה שלך משרת Plex", False),
    ("service.subtitles.opensubtitles-com", "OpenSubtitles", "כתוביות בעברית", False),
    ("service.upnext", "Up Next", "מעבר אוטומטי לפרק הבא בסדרות", False),
    ("plugin.audio.radio_de", "Radio", "אלפי תחנות רדיו מכל העולם", True),
    ("script.globalsearch", "Global Search", "חיפוש בכל הספרייה במקום אחד", False),
]

HEBREW = "resource.language.he_il"


def log(msg):
    xbmc.log("[%s] %s" % (NAME, msg), xbmc.LOGINFO)


def rpc(method, params=None):
    req = {"jsonrpc": "2.0", "id": 1, "method": method}
    if params is not None:
        req["params"] = params
    try:
        res = json.loads(xbmc.executeJSONRPC(json.dumps(req)))
    except Exception as e:  # noqa
        log("RPC %s failed: %s" % (method, e))
        return None
    if "error" in res:
        log("RPC %s error: %s" % (method, res["error"]))
        return None
    return res.get("result")


def set_setting(sid, value):
    ok = rpc("Settings.SetSettingValue", {"setting": sid, "value": value}) is not None
    log("setting %s=%s -> %s" % (sid, value, ok))
    return ok


def has_addon(aid):
    return xbmc.getCondVisibility("System.HasAddon(%s)" % aid)


def install(aid, timeout=60):
    """מתקין תוסף מהמאגר הרשמי ומחכה עד שיותקן. מחזיר True/False."""
    if has_addon(aid):
        return True
    xbmc.executebuiltin("InstallAddon(%s)" % aid, True)
    mon = xbmc.Monitor()
    for _ in range(timeout):
        if has_addon(aid):
            rpc("Addons.SetAddonEnabled", {"addonid": aid, "enabled": True})
            return True
        if mon.waitForAbort(1):
            break
    return False


def step_addons(progress):
    installed, failed = [], []
    for i, (aid, name, desc, _fav) in enumerate(ADDONS):
        progress.update(int(i * 100 / len(ADDONS)), "מתקין: %s\n%s" % (name, desc))
        if progress.iscanceled():
            break
        (installed if install(aid) else failed).append(name)
    return installed, failed


def step_settings():
    # כתוביות ואודיו
    set_setting("subtitles.languages", ["Hebrew", "English"])
    set_setting("locale.subtitlelanguage", "Hebrew")
    set_setting("locale.audiolanguage", "mediadefault")
    set_setting("subtitles.charset", "CP1255")
    # מראה ונוחות
    set_setting("lookandfeel.font", "Arial")  # פונט עם תמיכה מלאה בעברית ב-Estuary
    set_setting("lookandfeel.enablerssfeeds", False)
    set_setting("videolibrary.showunwatchedplots", [0, 1, 2])
    set_setting("filelists.showparentdiritems", False)
    # ביצועים לאנדרואיד (Kodi 21+: Settings > Services > Caching)
    set_setting("filecache.buffermode", 4)
    set_setting("filecache.memorysize", 200)
    set_setting("filecache.readfactor", 400)
    # התאמת קצב רענון לסרט (נגד גמגום)
    set_setting("videoplayer.adjustrefreshrate", 2)


def style_estuary():
    """עיצוב Estuary: ערכת צבע כהה ונקייה ותפריט בית מצומצם."""
    set_setting("lookandfeel.skincolors", "midnight")
    xbmc.sleep(500)
    for btn in ("HomeMenuNoMusicButton", "HomeMenuNoRadioButton", "HomeMenuNoGamesButton",
                "HomeMenuNoPicturesButton", "HomeMenuNoMusicVideoButton",
                "HomeMenuNoWeatherButton", "HomeMenuNoProgramsButton"):
        xbmc.executebuiltin("Skin.SetBool(%s)" % btn)
    # להשאיר: סרטים, סדרות, וידאו, טלוויזיה, תוספים, מועדפים
    for btn in ("HomeMenuNoFavButton", "HomeMenuNoMovieButton", "HomeMenuNoTVShowButton",
                "HomeMenuNoVideosButton", "HomeMenuNoTVButton"):
        xbmc.executebuiltin("Skin.Reset(%s)" % btn)


MY_SKIN = "skin.mybuild"


def _copy_tree(src, dst):
    xbmcvfs.mkdirs(dst)
    dirs, files = xbmcvfs.listdir(src)
    for f in files:
        xbmcvfs.copy(src + f, dst + f)
    for d in dirs:
        _copy_tree(src + d + "/", dst + d + "/")


def install_my_skin():
    """מתקין את הסקין MyBuild: קודם מהמאגר (לעדכונים אוטומטיים), אחרת מהעותק שבתוך הוויזארד."""
    if has_addon("repository.mybuild") and install(MY_SKIN, timeout=90):
        return _activate_skin()
    src = ADDON.getAddonInfo("path").rstrip("/\\") + "/resources/" + MY_SKIN + "/"
    dst = "special://home/addons/" + MY_SKIN + "/"
    if not xbmcvfs.exists(src + "addon.xml"):
        return False
    _copy_tree(src, dst)
    # התאמת הסקין לגרסת Kodi המותקנת (Kodi 20 / 21 / 22)
    gui = (rpc("Addons.GetAddonDetails", {"addonid": "xbmc.gui", "properties": ["version"]}) or {})
    ver = (gui.get("addon") or {}).get("version")
    if ver:
        path = xbmcvfs.translatePath(dst + "addon.xml")
        with open(path, "r", encoding="utf-8") as f:
            data = f.read()
        data = re.sub(r'(addon="xbmc.gui" version=")[^"]+', r"\g<1>" + ver, data)
        with open(path, "w", encoding="utf-8") as f:
            f.write(data)
    xbmc.executebuiltin("UpdateLocalAddons")
    mon = xbmc.Monitor()
    for _ in range(30):
        if rpc("Addons.SetAddonEnabled", {"addonid": MY_SKIN, "enabled": True}) is not None:
            break
        if mon.waitForAbort(1):
            return False
    xbmc.sleep(1000)
    return _activate_skin()


def _activate_skin():
    if not set_setting("lookandfeel.skin", MY_SKIN):
        return False
    xbmc.sleep(3000)
    xbmc.executebuiltin("SendClick(11)")  # "לשמור את השינוי?" -> כן
    xbmc.sleep(1500)
    return xbmc.getSkinDir() == MY_SKIN


def step_skin():
    choice = DIALOG.select("בחר עיצוב", [
        "MyBuild - הסקין החדש, אריחים צבעוניים ועברית מלאה (מומלץ)",
        "Estuary - הסקין הרגיל של Kodi",
    ])
    if choice == 0:
        DIALOG.notification(NAME, "מתקין את הסקין, זה לוקח עד דקה...", xbmcgui.NOTIFICATION_INFO, 8000)
        if install_my_skin():
            return "MyBuild"
        DIALOG.notification(NAME, "לא הצלחתי להפעיל את הסקין, ממשיך עם Estuary", xbmcgui.NOTIFICATION_WARNING)
    if xbmc.getSkinDir() != "skin.estuary":
        set_setting("lookandfeel.skin", "skin.estuary")
        xbmc.sleep(3000)
        xbmc.executebuiltin("SendClick(11)")
    style_estuary()
    return "Estuary מעוצב"


def step_favourites():
    current = rpc("Favourites.GetFavourites", {"properties": ["windowparameter"]}) or {}
    existing = {f.get("windowparameter") for f in (current.get("favourites") or [])}
    home = "plugin://%s/" % ADDON.getAddonInfo("id")
    if home not in existing:
        rpc("Favourites.AddFavourite", {"title": "MyBuild - קטגוריות", "type": "window",
                                        "window": "videos", "windowparameter": home,
                                        "thumbnail": ADDON.getAddonInfo("icon")})
    for aid, name, _desc, fav in ADDONS:
        if not fav or not has_addon(aid):
            continue
        path = "plugin://%s/" % aid
        if path in existing:
            continue
        try:
            icon = xbmcaddon.Addon(aid).getAddonInfo("icon")
        except Exception:  # noqa
            icon = ""
        rpc("Favourites.AddFavourite", {"title": name, "type": "window", "window": "videos",
                                        "windowparameter": path, "thumbnail": icon})


def step_accessibility():
    """נגישות: גודל ממשק ומקלדת נוחה."""
    if xbmc.getSkinDir() == "skin.mybuild":
        # הסקין MyBuild כבר מותאם לטלוויזיה; זום מגדיל את הממשק מעבר לשולי המסך
        set_setting("lookandfeel.skinzoom", 0)
    else:
        size = DIALOG.select("גודל טקסט וממשק", ["רגיל", "גדול (מומלץ לטלוויזיה)", "גדול מאוד"])
        zoom = {0: 0, 1: 6, 2: 12}.get(size)
        if zoom is not None:
            set_setting("lookandfeel.skinzoom", zoom)
    # מקלדת: עברית ואנגלית במקלדת המסך
    set_setting("locale.keyboardlayouts", ["English QWERTY", "Hebrew QWERTY"])
    # ניווט מהיר יותר ברשימות ואישור פעולות פחות
    set_setting("filelists.showparentdiritems", False)
    set_setting("input.enablemouse", True)
    # שמירת מיקום צפייה ומעבר לפרק הבא
    set_setting("videoplayer.autoplaynextitem", [1, 2])


def step_language():
    if DIALOG.yesno(NAME, "להעביר את Kodi לעברית?"):
        if install(HEBREW):
            set_setting("locale.country", "Israel")
            set_setting("locale.language", HEBREW)  # Kodi ייטען מחדש את הממשק
            return True
    return False


def main():
    if not DIALOG.yesno(NAME, "ברוך הבא!\nהוויזארד יתקין תוספים חוקיים לסרטים, סדרות ותוכן מעניין "
                              "ויעצב את Kodi.\nלהתחיל?"):
        return
    progress = xbmcgui.DialogProgress()
    progress.create(NAME, "מתחיל...")
    installed, failed = step_addons(progress)
    progress.update(80, "מגדיר כתוביות, ביצועים ומראה...")
    step_settings()
    step_favourites()
    progress.close()

    skin = step_skin()
    msg = "הותקנו: %s\nעיצוב: %s" % (", ".join(installed) or "-", skin)
    if failed:
        msg += "\nלא זמינים כרגע: %s" % ", ".join(failed)
    DIALOG.ok(NAME, msg)

    step_accessibility()
    step_language()
    if DIALOG.yesno(NAME, "סיימנו! מומלץ להפעיל מחדש את Kodi.\nלסגור עכשיו?"):
        xbmc.executebuiltin("Quit")


if __name__ == "__main__":
    main()
