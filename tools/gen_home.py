# -*- coding: utf-8 -*-
"""Generate Home.xml for skin.mybuild."""
from urllib.parse import quote_plus
from xml.sax.saxutils import escape

P = "plugin://plugin.program.mybuild.wizard/"
YT = "plugin://plugin.video.youtube/kodion/search/query/?q="


def yt(q):
    return YT + quote_plus(q)


def plug(**kw):
    return P + "?" + "&".join("%s=%s" % (k, v) for k, v in kw.items())


def vid(path):
    return 'ActivateWindow(Videos,"%s",return)' % path


# key, label, tile, onclick, widget path, widget label
ITEMS = [
    ("search", "חיפוש", "search", vid(plug(action="search")), plug(action="search"), "חיפושים אחרונים"),
    ("continue", "המשך צפייה", "continue", vid(plug(action="continue")), plug(action="continue"), "המשך מאיפה שעצרת"),
    ("movies", "סרטים חינמיים", "movies", vid(plug(cat="movies")), yt("FilmRise full movie"), "סרטים מלאים בחינם"),
    ("series", "סדרות", "series", vid(plug(cat="series")), yt("כאן 11 פרק מלא"), "פרקים מלאים"),
    ("kids", "ילדים", "kids", vid(plug(cat="kids")), yt("שירי ילדים בעברית"), "לילדים"),
    ("docu", "תיעודי", "docu", vid(plug(cat="docu")), yt("DW Documentary"), "סרטים תיעודיים"),
    ("science", "מדע וידע", "science", vid(plug(cat="science")), yt("Kurzgesagt"), "מדע וטכנולוגיה"),
    ("food", "בישול", "food", vid(plug(cat="food")), yt("מתכון קל בעברית"), "מתכונים"),
    ("travel", "טיולים וטבע", "travel", vid(plug(cat="travel")), yt("4K walking tour"), "סיורים ונופים"),
    ("news", "חדשות", "news", vid(plug(cat="news")), yt("כאן חדשות"), "חדשות"),
    ("comedy", "קומדיה", "comedy", vid(plug(cat="comedy")), yt("סטנדאפ ישראלי"), "צחוקים"),
    ("sport", "ספורט", "sport", vid(plug(cat="sport")), yt("תקציר משחק כדורגל"), "תקצירים"),
    ("fitness", "כושר", "fitness", vid(plug(cat="fitness")), yt("אימון כושר בבית בעברית"), "אימונים בבית"),
    ("learn", "ללמוד", "learn", vid(plug(cat="learn")), yt("CrashCourse"), "ללמוד משהו חדש"),
    ("diy", "עשה זאת בעצמך", "diy", vid(plug(cat="diy")), yt("תיקון בבית מדריך בעברית"), "מדריכים"),
    ("animals", "בעלי חיים", "animals", vid(plug(cat="animals")), yt("funny animals compilation"), "חיות"),
    ("cars", "רכב", "cars", vid(plug(cat="cars")), yt("Top Gear official"), "רכב"),
    ("games", "גיימינג", "games", vid(plug(cat="games")), yt("official game trailer"), "טריילרים"),
    ("podcasts", "פודקאסטים", "podcasts", vid(plug(cat="podcasts")), yt("פודקאסט בעברית פרק"), "פודקאסטים"),
    ("relax", "רגיעה ושינה", "relax", vid(plug(cat="relax")), yt("fireplace 4K"), "להירגע"),
    ("music", "מוזיקה", "music", vid(plug(cat="music")), yt("קליפ ישראלי חדש"), "קליפים"),
    ("mymovies", "הסרטים שלי", "mymovies", "ActivateWindow(Videos,videodb://movies/titles/,return)", "videodb://recentlyaddedmovies/", "נוספו לאחרונה"),
    ("myshows", "הסדרות שלי", "myshows", "ActivateWindow(Videos,videodb://tvshows/titles/,return)", "videodb://recentlyaddedepisodes/", "פרקים חדשים"),
    ("youtube", "YouTube", "youtube", vid("plugin://plugin.video.youtube/"), "plugin://plugin.video.youtube/special/popular_right_now/", "פופולרי עכשיו"),
    ("radio", "רדיו", "radio", 'ActivateWindow(Music,"plugin://plugin.audio.radio_de/",return)', "", ""),
    ("favourites", "מועדפים", "favourites", "ActivateWindow(Favourites)", "favourites://", "המועדפים שלך"),
    ("addons", "הרחבות", "addons", "ActivateWindow(AddonBrowser)", "", ""),
    ("settings", "הגדרות", "settings", "ActivateWindow(Settings)", "", ""),
]


def item(i, key, label, tile, onclick, widget, wlabel):
    return f"""				<item id="{i}">
					<label>{escape(label)}</label>
					<icon>tiles/{tile}.png</icon>
					<onclick>{escape(onclick)}</onclick>
					<property name="widget">{escape(widget)}</property>
					<property name="widgetlabel">{escape(wlabel)}</property>
					<property name="key">{key}</property>
				</item>"""


items_xml = "\n".join(item(i + 1, *it) for i, it in enumerate(ITEMS))

HOME = f"""<?xml version="1.0" encoding="UTF-8"?>
<window>
	<defaultcontrol always="true">9000</defaultcontrol>
	<backgroundcolor>FF070A14</backgroundcolor>
	<onload condition="!Skin.HasSetting(firstrun_done)">Skin.SetBool(firstrun_done)</onload>
	<controls>
		<!-- background -->
		<control type="image">
			<texture>special://skin/backgrounds/aurora.jpg</texture>
		</control>
		<control type="image">
			<texture background="true">$VAR[HomeHeroArt]</texture>
			<aspectratio>scale</aspectratio>
			<fadetime>500</fadetime>
			<animation effect="fade" start="0" end="45" time="400" condition="Control.HasFocus(9100)">Conditional</animation>
			<visible>Control.HasFocus(9100) + !Skin.HasSetting(home_no_hero)</visible>
		</control>
		<control type="image">
			<left>0</left><top>380</top><width>1920</width><height>700</height>
			<texture colordiffuse="E6050811">common/grad_v.png</texture>
		</control>

		<!-- header -->
		<include>Clock</include>
		<control type="group">
			<left>1430</left><top>36</top>
			<control type="label">
				<left>0</left><top>0</top><width>420</width><height>70</height>
				<font>font_huge</font><textcolor>text</textcolor><align>right</align>
				<label>[COLOR accent]My[/COLOR]Build</label>
			</control>
			<control type="label">
				<left>0</left><top>72</top><width>420</width><height>34</height>
				<font>font_small</font><textcolor>dim</textcolor><align>right</align>
				<label>$VAR[Greeting]</label>
			</control>
		</control>

		<!-- top icon buttons -->
		<control type="grouplist" id="9020">
			<left>480</left><top>40</top><width>500</width><height>76</height>
			<orientation>horizontal</orientation><itemgap>16</itemgap>
			<ondown>9010</ondown>
			<include content="IconButton"><param name="id">9021</param><param name="icon">icons/settings.png</param><param name="onclick">ActivateWindow(Settings)</param></include>
			<include content="IconButton"><param name="id">9022</param><param name="icon">icons/star.png</param><param name="onclick">ActivateWindow(Favourites)</param></include>
			<include content="IconButton"><param name="id">9023</param><param name="icon">icons/sliders.png</param><param name="onclick">ActivateWindow(SkinSettings)</param></include>
			<include content="IconButton"><param name="id">9024</param><param name="icon">icons/power.png</param><param name="onclick">ActivateWindow(ShutdownMenu)</param></include>
		</control>

		<!-- search bar -->
		<control type="group">
			<left>70</left><top>176</top>
			<control type="button" id="9010">
				<width>1780</width><height>90</height>
				<label>חיפוש סרטים, סדרות וסרטונים...</label>
				<font>font_body</font><align>right</align><textoffsetx>110</textoffsetx>
				<textcolor>dim</textcolor><focusedcolor>FF061018</focusedcolor>
				<texturefocus border="32" colordiffuse="accent">common/pill.png</texturefocus>
				<texturenofocus border="32" colordiffuse="40FFFFFF">common/pill.png</texturenofocus>
				<onclick>ActivateWindow(Videos,"{escape(plug(action='newsearch'))}",return)</onclick>
				<onup>9020</onup><ondown>9000</ondown>
			</control>
			<control type="image">
				<left>1700</left><top>23</top><width>44</width><height>44</height>
				<texture colordiffuse="dim">icons/search.png</texture>
				<visible>!Control.HasFocus(9010)</visible>
			</control>
			<control type="image">
				<left>1700</left><top>23</top><width>44</width><height>44</height>
				<texture colordiffuse="FF061018">icons/search.png</texture>
				<visible>Control.HasFocus(9010)</visible>
			</control>
		</control>

		<!-- main categories -->
		<control type="label">
			<left>70</left><top>300</top><width>1780</width><height>50</height>
			<font>font_heading</font><textcolor>text</textcolor><align>right</align>
			<label>מה בא לך לראות?</label>
		</control>
		<control type="fixedlist" id="9000">
			<left>0</left><top>350</top><width>1920</width><height>320</height>
			<orientation>horizontal</orientation>
			<focusposition>3</focusposition>
			<movement>2</movement>
			<scrolltime tween="cubic" easing="out">320</scrolltime>
			<onup>9010</onup><ondown>9100</ondown>
			<onleft>9000</onleft><onright>9000</onright>
			<itemlayout width="420" height="320">
				<control type="image">
					<left>30</left><top>20</top><width>380</width><height>214</height>
					<texture>$INFO[ListItem.Icon]</texture>
					<animation effect="fade" start="100" end="70" time="0" condition="true">Conditional</animation>
				</control>
				<control type="label">
					<left>30</left><top>246</top><width>380</width><height>44</height>
					<font>font_label</font><textcolor>dim</textcolor><align>right</align>
					<label>$INFO[ListItem.Label]</label>
				</control>
			</itemlayout>
			<focusedlayout width="420" height="320">
				<control type="group">
					<animation effect="zoom" start="100" end="108" time="220" tween="back" easing="out" center="220,127" condition="Control.HasFocus(9000) + !Skin.HasSetting(reduced_motion)">Conditional</animation>
					<control type="image">
						<left>14</left><top>8</top><width>412</width><height>250</height>
						<texture border="48">common/shadow.png</texture>
					</control>
					<control type="image">
						<left>30</left><top>20</top><width>380</width><height>214</height>
						<texture>$INFO[ListItem.Icon]</texture>
					</control>
					<control type="image">
						<left>16</left><top>6</top><width>408</width><height>242</height>
						<texture border="40" colordiffuse="text">common/focus_ring.png</texture>
						<visible>Control.HasFocus(9000)</visible>
					</control>
				</control>
				<control type="label">
					<left>30</left><top>256</top><width>380</width><height>44</height>
					<font>font_heading</font><textcolor>text</textcolor><align>right</align>
					<label>$INFO[ListItem.Label]</label>
				</control>
			</focusedlayout>
			<content>
{items_xml}
			</content>
		</control>

		<!-- widget row -->
		<control type="group">
			<visible>!String.IsEmpty(Container(9000).ListItem.Property(widget)) + !Skin.HasSetting(home_no_widget)</visible>
			<control type="label">
				<left>70</left><top>680</top><width>1780</width><height>46</height>
				<font>font_label</font><textcolor>dim</textcolor><align>right</align>
				<label>$INFO[Container(9000).ListItem.Property(widgetlabel)]</label>
			</control>
			<include content="Spinner"><param name="left">930</param><param name="top">820</param><param name="size">56</param><param name="visible">Container(9100).IsUpdating</param></include>
			<control type="list" id="9100">
				<left>40</left><top>724</top><width>1840</width><height>340</height>
				<orientation>horizontal</orientation>
				<scrolltime tween="cubic" easing="out">300</scrolltime>
				<onup>9000</onup><ondown>9100</ondown>
				<onleft>9100</onleft><onright>9100</onright>
				<itemlayout width="368" height="320">
					<control type="image">
						<left>14</left><top>14</top><width>340</width><height>191</height>
						<texture border="16" colordiffuse="row">common/panel_sm.png</texture>
					</control>
					<control type="image">
						<left>14</left><top>14</top><width>340</width><height>191</height>
						<texture background="true" diffuse="masks/mask_16x9.png">$VAR[ThumbVar]</texture>
						<aspectratio scalediffuse="false">scale</aspectratio>
					</control>
					<control type="textbox">
						<left>14</left><top>214</top><width>340</width><height>70</height>
						<font>font_small</font><textcolor>dim</textcolor><align>right</align>
						<label>$INFO[ListItem.Label]</label>
					</control>
				</itemlayout>
				<focusedlayout width="368" height="320">
					<control type="group">
						<include>TileFocusZoom</include>
						<control type="image">
							<left>14</left><top>14</top><width>340</width><height>191</height>
							<texture border="16" colordiffuse="row">common/panel_sm.png</texture>
						</control>
						<control type="image">
							<left>14</left><top>14</top><width>340</width><height>191</height>
							<texture background="true" diffuse="masks/mask_16x9.png">$VAR[ThumbVar]</texture>
							<aspectratio scalediffuse="false">scale</aspectratio>
						</control>
						<control type="image">
							<left>0</left><top>0</top><width>368</width><height>219</height>
							<texture border="40" colordiffuse="accent">common/focus_ring.png</texture>
							<visible>Control.HasFocus(9100)</visible>
						</control>
					</control>
					<control type="textbox">
						<left>14</left><top>222</top><width>340</width><height>70</height>
						<font>font_small_bold</font><textcolor>text</textcolor><align>right</align>
						<label>$INFO[ListItem.Label]</label>
					</control>
				</focusedlayout>
				<content target="videos">$INFO[Container(9000).ListItem.Property(widget)]</content>
			</control>
			<control type="label">
				<left>70</left><top>800</top><width>1780</width><height>60</height>
				<font>font_body</font><textcolor>dimmer</textcolor><align>center</align>
				<label>אין כאן עדיין תוכן</label>
				<visible>Integer.IsEqual(Container(9100).NumItems,0) + !Container(9100).IsUpdating</visible>
			</control>
		</control>
		<control type="label">
			<left>70</left><top>760</top><width>1780</width><height>60</height>
			<font>font_body</font><textcolor>dimmer</textcolor><align>center</align>
			<label>לחץ OK כדי לפתוח</label>
			<visible>String.IsEmpty(Container(9000).ListItem.Property(widget)) | Skin.HasSetting(home_no_widget)</visible>
		</control>
	</controls>
</window>
"""
open("skin.mybuild/xml/Home.xml", "w", encoding="utf-8").write(HOME)
print("Home.xml written")
