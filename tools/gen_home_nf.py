# -*- coding: utf-8 -*-
"""Netflix-style Home.xml for skin.mybuild: hero banner + horizontal rows + side nav (left)."""
from urllib.parse import quote_plus
from xml.sax.saxutils import escape
import os
P = "plugin://plugin.program.mybuild.wizard/"
YTS = "plugin://plugin.video.youtube/kodion/search/query/?q="
YTC = "plugin://plugin.video.youtube/channel/%s/"


def yt(q):
    return YTS + quote_plus(q)


def plug(**kw):
    return P + "?" + "&".join("%s=%s" % (k, v) for k, v in kw.items())


def vid(path):
    return 'ActivateWindow(Videos,"%s",return)' % path


CATS = [
    ("חיפוש", "search", vid(plug(action="search"))),
    ("המשך צפייה", "continue", vid(plug(action="continue"))),
    ("סרטים חינמיים", "movies", vid(plug(cat="movies"))),
    ("סדרות", "series", vid(plug(cat="series"))),
    ("ילדים", "kids", vid(plug(cat="kids"))),
    ("תיעודי", "docu", vid(plug(cat="docu"))),
    ("מדע וידע", "science", vid(plug(cat="science"))),
    ("בישול", "food", vid(plug(cat="food"))),
    ("טיולים וטבע", "travel", vid(plug(cat="travel"))),
    ("חדשות", "news", vid(plug(cat="news"))),
    ("קומדיה", "comedy", vid(plug(cat="comedy"))),
    ("ספורט", "sport", vid(plug(cat="sport"))),
    ("כושר", "fitness", vid(plug(cat="fitness"))),
    ("ללמוד", "learn", vid(plug(cat="learn"))),
    ("עשה זאת בעצמך", "diy", vid(plug(cat="diy"))),
    ("בעלי חיים", "animals", vid(plug(cat="animals"))),
    ("רכב", "cars", vid(plug(cat="cars"))),
    ("גיימינג", "games", vid(plug(cat="games"))),
    ("פודקאסטים", "podcasts", vid(plug(cat="podcasts"))),
    ("רגיעה ושינה", "relax", vid(plug(cat="relax"))),
    ("מוזיקה", "music", vid(plug(cat="music"))),
    ("הסרטים שלי", "mymovies", "ActivateWindow(Videos,videodb://movies/titles/,return)"),
    ("הסדרות שלי", "myshows", "ActivateWindow(Videos,videodb://tvshows/titles/,return)"),
    ("YouTube", "youtube", vid("plugin://plugin.video.youtube/")),
    ("רדיו", "radio", 'ActivateWindow(Music,"plugin://plugin.audio.radio_de/",return)'),
    ("מועדפים", "favourites", "ActivateWindow(favouritesbrowser)"),
    ("הגדרות", "settings", "ActivateWindow(Settings)"),
]

# (row id, title, path, more-onclick)
ROWS = [
    (9110, "פופולרי עכשיו", "plugin://plugin.video.youtube/special/popular_right_now/", vid("plugin://plugin.video.youtube/special/popular_right_now/")),
    (9120, "סרטים מלאים בחינם", yt("FilmRise full movie"), vid(plug(cat="movies"))),
    (9130, "סדרות ישראליות - כאן 11", yt("כאן 11 פרק מלא"), vid(plug(cat="series"))),
    (9140, "לילדים", yt("שירי ילדים בעברית"), vid(plug(cat="kids"))),
    (9150, "תיעודי - National Geographic", YTC % "UCpVm7bg6pXKo1Pr6k5kxG9A", vid(plug(cat="docu"))),
    (9160, "טבע מדהים - BBC Earth", YTC % "UCwmZiChSryoWQCZMIQezgTg", vid(plug(cat="travel"))),
    (9170, "מדע - Kurzgesagt", YTC % "UCsXVk37bltHxD1rDPwtNM8Q", vid(plug(cat="science"))),
    (9180, "בישול", yt("מתכון קל בעברית"), vid(plug(cat="food"))),
    (9190, "סטנדאפ וצחוקים", yt("סטנדאפ ישראלי"), vid(plug(cat="comedy"))),
]

ROW_TOP = 600
NAV_W = 120


def cat_items():
    out = []
    for i, (lab, tile, act) in enumerate(CATS):
        out.append(f"""					<item id="{i + 1}">
						<label>{escape(lab)}</label>
						<icon>tiles/{tile}.png</icon>
						<onclick>{escape(act)}</onclick>
					</item>""")
    return "\n".join(out)


def cat_row():
    return f"""			<control type="group" id="9101">
				<width>1800</width><height>300</height>
				<control type="label">
					<left>0</left><top>0</top><width>1740</width><height>50</height>
					<font>font_heading</font><textcolor>text</textcolor><align>right</align>
					<label>קטגוריות</label>
				</control>
				<control type="list" id="9100">
					<left>0</left><top>52</top><width>1800</width><height>240</height>
					<orientation>horizontal</orientation>
					<onleft>9020</onleft>
					<onup>9100</onup><ondown>{ROWS[0][0]}</ondown>
					<scrolltime tween="cubic" easing="out">300</scrolltime>
					<itemlayout width="340" height="240">
						<control type="image">
							<left>10</left><top>16</top><width>320</width><height>180</height>
							<texture>$INFO[ListItem.Icon]</texture>
						</control>
						<control type="label">
							<left>24</left><top>146</top><width>292</width><height>44</height>
							<font>font_label</font><textcolor>text</textcolor><align>right</align>
							<shadowcolor>CC000000</shadowcolor>
							<label>$INFO[ListItem.Label]</label>
						</control>
					</itemlayout>
					<focusedlayout width="340" height="240">
						<control type="group">
							<animation effect="zoom" start="100" end="110" time="200" tween="sine" easing="out" center="170,106" condition="Control.HasFocus(9100) + !Skin.HasSetting(reduced_motion)">Conditional</animation>
							<control type="image">
								<left>10</left><top>16</top><width>320</width><height>180</height>
								<texture>$INFO[ListItem.Icon]</texture>
							</control>
							<control type="image">
								<left>-2</left><top>4</top><width>344</width><height>204</height>
								<texture border="40" colordiffuse="text">common/focus_ring.png</texture>
								<visible>Control.HasFocus(9100)</visible>
							</control>
							<control type="label">
								<left>24</left><top>146</top><width>292</width><height>44</height>
								<font>font_label</font><textcolor>text</textcolor><align>right</align>
								<shadowcolor>CC000000</shadowcolor>
								<label>$INFO[ListItem.Label]</label>
							</control>
						</control>
					</focusedlayout>
					<content>
{cat_items()}
					</content>
				</control>
			</control>"""


def row(i, rid, title, path, more):
    up = ROWS[i - 1][0] if i > 0 else 9100
    down = ROWS[i + 1][0] if i + 1 < len(ROWS) else rid
    thumb = """<texture background="true" diffuse="masks/mask_16x9.png">$VAR[ThumbVar]</texture>
								<aspectratio scalediffuse="false">scale</aspectratio>"""
    return f"""			<control type="group" id="{rid + 1}">
				<width>1800</width><height>290</height>
				<control type="label">
					<left>0</left><top>0</top><width>1740</width><height>50</height>
					<font>font_heading</font><textcolor>text</textcolor><align>right</align>
					<label>{escape(title)}</label>
				</control>
				<control type="label">
					<left>0</left><top>8</top><width>600</width><height>40</height>
					<font>font_small</font><textcolor>dim</textcolor><align>left</align>
					<label>$INFO[Container({rid}).NumItems,, פריטים]</label>
					<visible>Control.HasFocus({rid})</visible>
				</control>
				<include content="Spinner"><param name="left">880</param><param name="top">120</param><param name="size">50</param><param name="visible">Container({rid}).IsUpdating</param></include>
				<control type="label">
					<left>0</left><top>120</top><width>1740</width><height>50</height>
					<font>font_body</font><textcolor>dimmer</textcolor><align>center</align>
					<label>אין כרגע תוכן בשורה הזו</label>
					<visible>Integer.IsEqual(Container({rid}).NumItems,0) + !Container({rid}).IsUpdating</visible>
				</control>
				<control type="list" id="{rid}">
					<left>0</left><top>52</top><width>1800</width><height>230</height>
					<orientation>horizontal</orientation>
					<onleft>9020</onleft>
					<onup>{up}</onup><ondown>{down}</ondown>
					<scrolltime tween="cubic" easing="out">300</scrolltime>
					<preloaditems>2</preloaditems>
					<itemlayout width="340" height="230">
						<control type="image">
							<left>10</left><top>16</top><width>320</width><height>180</height>
							<texture border="16" colordiffuse="FF1F1F1F">common/panel_sm.png</texture>
						</control>
						<control type="image">
							<left>10</left><top>16</top><width>320</width><height>180</height>
							{thumb}
						</control>
						<control type="progress">
							<left>26</left><top>184</top><width>288</width><height>5</height>
							<info>ListItem.PercentPlayed</info>
							<visible>ListItem.IsResumable</visible>
						</control>
					</itemlayout>
					<focusedlayout width="340" height="230">
						<control type="group">
							<animation effect="zoom" start="100" end="110" time="200" tween="sine" easing="out" center="170,106" condition="Control.HasFocus({rid}) + !Skin.HasSetting(reduced_motion)">Conditional</animation>
							<control type="image">
								<left>10</left><top>16</top><width>320</width><height>180</height>
								<texture border="16" colordiffuse="FF1F1F1F">common/panel_sm.png</texture>
							</control>
							<control type="image">
								<left>10</left><top>16</top><width>320</width><height>180</height>
								{thumb}
							</control>
							<control type="image">
								<left>-2</left><top>4</top><width>344</width><height>204</height>
								<texture border="40" colordiffuse="text">common/focus_ring.png</texture>
								<visible>Control.HasFocus({rid})</visible>
							</control>
						</control>
					</focusedlayout>
					<content target="videos">{escape(path)}</content>
				</control>
			</control>"""


rows_xml = "\n".join(row(i, *r) for i, r in enumerate(ROWS))

NAV = [("search", "חיפוש", f'ActivateWindow(Videos,"{plug(action="newsearch")}",return)'),
       ("home", "בית", "SetFocus(9100)"),
       ("list", "קטגוריות", vid(P)),
       ("star", "מועדפים", "ActivateWindow(favouritesbrowser)"),
       ("sliders", "הסקין שלי", "ActivateWindow(SkinSettings)"),
       ("settings", "הגדרות", "ActivateWindow(Settings)"),
       ("power", "יציאה", "ActivateWindow(ShutdownMenu)")]


def nav_items():
    out = []
    for i, (ic, lab, act) in enumerate(NAV):
        cid = 9021 + i
        out.append(f"""			<control type="group">
				<width>{NAV_W}</width><height>96</height>
				<control type="button" id="{cid}">
					<width>{NAV_W}</width><height>96</height><label></label>
					<texturefocus colordiffuse="00FFFFFF">common/white.png</texturefocus>
					<texturenofocus colordiffuse="00FFFFFF">common/white.png</texturenofocus>
					<onclick>{escape(act)}</onclick>
					<onright>9100</onright><onleft>{cid}</onleft>
					<onup>{cid - 1 if i else 9021 + len(NAV) - 1}</onup><ondown>{cid + 1 if i < len(NAV) - 1 else 9021}</ondown>
				</control>
				<control type="image">
					<left>30</left><top>18</top><width>60</width><height>60</height>
					<texture colordiffuse="accent">common/circle.png</texture>
					<visible>Control.HasFocus({cid})</visible>
				</control>
				<control type="image">
					<left>42</left><top>30</top><width>36</width><height>36</height>
					<texture colordiffuse="text">icons/{ic}.png</texture>
				</control>
			</control>""")
    return "\n".join(out)


nav_labels = "\n".join(f"""		<control type="label">
			<left>{NAV_W + 10}</left><top>{240 + i * 104}</top><width>300</width><height>60</height>
			<font>font_body_bold</font><textcolor>text</textcolor><align>left</align><aligny>center</aligny>
			<label>{lab}</label>
			<visible>Control.HasFocus({9021 + i})</visible>
			<animation effect="fade" start="0" end="100" time="150">Visible</animation>
		</control>""" for i, (_, lab, _) in enumerate(NAV))

HOME = f"""<?xml version="1.0" encoding="UTF-8"?>
<window>
	<defaultcontrol always="true">9100</defaultcontrol>
	<backgroundcolor>FF000000</backgroundcolor>
	<controls>
		<control type="image">
			<texture>special://skin/backgrounds/dark.jpg</texture>
		</control>

		<!-- ============ HERO ============ -->
		<control type="group">
			<visible>!ControlGroup(9020).HasFocus</visible>
			<animation effect="fade" time="250">VisibleChange</animation>
			<control type="image">
				<left>0</left><top>0</top><width>1920</width><height>800</height>
				<texture background="true">$VAR[HeroArt]</texture>
				<aspectratio>scale</aspectratio>
				<fadetime>450</fadetime>
				<visible>!Skin.HasSetting(home_no_hero)</visible>
			</control>
			<!-- fades: right side (text) and bottom -->
			<control type="image">
				<left>620</left><top>0</top><width>1300</width><height>800</height>
				<texture colordiffuse="F2000000">common/grad_h_r.png</texture>
			</control>
			<control type="image">
				<left>0</left><top>300</top><width>1920</width><height>500</height>
				<texture colordiffuse="FF000000">common/grad_v.png</texture>
			</control>
			<control type="image">
				<left>0</left><top>800</top><width>1920</width><height>280</height>
				<texture colordiffuse="FF000000">common/white.png</texture>
			</control>
			<control type="group">
				<left>960</left><top>70</top>
				<control type="label">
					<left>0</left><top>0</top><width>860</width><height>50</height>
					<font>font_body_bold</font><textcolor>accent</textcolor><align>right</align>
					<label>$VAR[HeroKicker]</label>
				</control>
				<control type="textbox">
					<left>0</left><top>52</top><width>860</width><height>170</height>
					<font>font_huge</font><textcolor>text</textcolor><align>right</align>
					<label>$VAR[HeroTitle]</label>
				</control>
				<control type="label">
					<left>0</left><top>232</top><width>860</width><height>40</height>
					<font>font_small_bold</font><textcolor>FF46D369</textcolor><align>right</align>
					<label>$VAR[HeroMeta]</label>
				</control>
				<control type="textbox">
					<left>0</left><top>282</top><width>860</width><height>130</height>
					<font>font_plot</font><textcolor>FFDDDDDD</textcolor><align>right</align>
					<label>$VAR[HeroPlot]</label>
				</control>
				<control type="group">
					<top>436</top>
					<visible>!Control.HasFocus(9100)</visible>
					<control type="image">
						<left>600</left><top>0</top><width>260</width><height>72</height>
						<texture border="16" colordiffuse="text">common/panel_sm.png</texture>
					</control>
					<control type="image">
						<left>780</left><top>18</top><width>36</width><height>36</height>
						<texture colordiffuse="FF000000">icons/play.png</texture>
					</control>
					<control type="label">
						<left>600</left><top>0</top><width>170</width><height>72</height>
						<font>font_body_bold</font><textcolor>FF000000</textcolor><align>center</align><aligny>center</aligny>
						<label>OK לצפייה</label>
					</control>
					<control type="image">
						<left>320</left><top>0</top><width>260</width><height>72</height>
						<texture border="16" colordiffuse="99808080">common/panel_sm.png</texture>
					</control>
					<control type="label">
						<left>320</left><top>0</top><width>260</width><height>72</height>
						<font>font_body_bold</font><textcolor>text</textcolor><align>center</align><aligny>center</aligny>
						<label>תפריט: אפשרויות</label>
					</control>
				</control>
			</control>
		</control>

		<!-- clock -->
		<control type="label">
			<left>{NAV_W + 40}</left><top>40</top><width>400</width><height>50</height>
			<font>font_heading</font><textcolor>FFDDDDDD</textcolor><align>left</align>
			<label>$INFO[System.Time]</label>
		</control>

		<!-- ============ ROWS ============ -->
		<control type="grouplist" id="9000">
			<left>{NAV_W}</left><top>{ROW_TOP}</top><width>1800</width><height>{1080 - ROW_TOP}</height>
			<orientation>vertical</orientation><itemgap>6</itemgap>
			<scrolltime tween="cubic" easing="out">350</scrolltime>
			<onleft>9020</onleft>
			<usecontrolcoords>false</usecontrolcoords>
{cat_row()}
{rows_xml}
		</control>

		<!-- ============ SIDE NAV (left) ============ -->
		<control type="image">
			<left>0</left><top>0</top><width>{NAV_W}</width><height>1080</height>
			<texture colordiffuse="E6000000">common/white.png</texture>
		</control>
		<control type="image">
			<left>0</left><top>0</top><width>560</width><height>1080</height>
			<texture colordiffuse="F2000000">common/grad_h.png</texture>
			<visible>ControlGroup(9020).HasFocus</visible>
			<animation effect="fade" time="200">VisibleChange</animation>
		</control>
		<control type="label">
			<left>18</left><top>40</top><width>90</width><height>80</height>
			<font>font_huge</font><textcolor>accent</textcolor><align>center</align>
			<label>M</label>
		</control>
		<control type="grouplist" id="9020">
			<left>0</left><top>222</top><width>{NAV_W}</width><height>760</height>
			<orientation>vertical</orientation><itemgap>8</itemgap>
			<onright>9100</onright>
{nav_items()}
		</control>
{nav_labels}
	</controls>
</window>
"""
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "skin.mybuild", "xml", "Home.xml"), "w", encoding="utf-8").write(HOME)
print("netflix home written")
