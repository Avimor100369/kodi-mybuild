# -*- coding: utf-8 -*-
"""Generate dialogs, settings, keyboard and player windows for skin.mybuild."""
import os

X = "skin.mybuild/xml/"


def w(name, body, extra=""):
    with open(X + name + ".xml", "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<window>\n%s\t<controls>\n%s\n\t</controls>\n</window>\n' % (extra, body))


def panel(l, t, wd, h, color="panel"):
    return f'<include content="Panel"><param name="left">{l}</param><param name="top">{t}</param><param name="width">{wd}</param><param name="height">{h}</param><param name="color">{color}</param></include>'


def heading(cid, l, t, wd, label="", font="font_heading", align="right"):
    idattr = f' id="{cid}"' if cid else ""
    return f'''<control type="label"{idattr}>
	<left>{l}</left><top>{t}</top><width>{wd}</width><height>56</height>
	<font>{font}</font><textcolor>text</textcolor><align>{align}</align><aligny>center</aligny>
	<label>{label}</label>
</control>
<control type="image">
	<left>{l}</left><top>{t + 66}</top><width>{wd}</width><height>2</height>
	<texture colordiffuse="20FFFFFF">common/white.png</texture>
</control>'''


def dialog_extra(default):
    return f'\t<defaultcontrol always="true">{default}</defaultcontrol>\n\t<include>DialogPop</include>\n'


# ---------------------------------------------------------------- DialogConfirm (yes/no + ok)
w("DialogConfirm", f'''
<include>DialogShade</include>
<control type="group">
	<left>460</left><top>300</top><width>1000</width><height>480</height>
	{panel(0, 0, 1000, 480)}
	{heading(1, 50, 30, 900)}
	<control type="textbox" id="9">
		<left>50</left><top>120</top><width>900</width><height>220</height>
		<font>font_body</font><textcolor>dim</textcolor><align>right</align>
		<autoscroll delay="5000" time="2000" repeat="6000">true</autoscroll>
	</control>
	<control type="grouplist" id="9000">
		<left>50</left><top>370</top><width>900</width><height>76</height>
		<orientation>horizontal</orientation><align>center</align><itemgap>20</itemgap>
		<control type="button" id="11"><width>260</width><height>76</height><label>כן</label></control>
		<control type="button" id="10"><width>260</width><height>76</height><label>לא</label></control>
		<control type="button" id="12"><width>260</width><height>76</height><label></label></control>
	</control>
</control>''', dialog_extra(11))

# ---------------------------------------------------------------- DialogProgress
w("DialogProgress", f'''
<include>DialogShade</include>
<control type="group">
	<left>460</left><top>320</top><width>1000</width><height>440</height>
	{panel(0, 0, 1000, 440)}
	{heading(1, 50, 30, 900)}
	<control type="textbox" id="9">
		<left>50</left><top>120</top><width>900</width><height>150</height>
		<font>font_body</font><textcolor>dim</textcolor><align>right</align>
	</control>
	<control type="progress" id="20">
		<left>50</left><top>290</top><width>900</width><height>14</height>
		<texturebg border="7" colordiffuse="30FFFFFF">common/pill.png</texturebg>
		<midtexture border="7" colordiffuse="accent">common/pill.png</midtexture>
	</control>
	<control type="grouplist" id="9000">
		<left>50</left><top>334</top><width>900</width><height>76</height>
		<orientation>horizontal</orientation><align>center</align>
		<control type="button" id="10"><width>260</width><height>76</height><label>ביטול</label></control>
	</control>
</control>''', dialog_extra(10))

# ---------------------------------------------------------------- DialogExtendedProgressBar (toast top-left)
w("DialogExtendedProgressBar", f'''
<control type="group">
	<left>60</left><top>40</top><width>620</width><height>140</height>
	<animation effect="slide" start="-700,0" end="0,0" time="300" tween="cubic" easing="out">WindowOpen</animation>
	<animation effect="slide" start="0,0" end="-700,0" time="250" tween="cubic" easing="in">WindowClose</animation>
	{panel(0, 0, 620, 140)}
	<control type="label" id="30">
		<left>30</left><top>18</top><width>560</width><height>40</height>
		<font>font_body_bold</font><align>right</align>
	</control>
	<control type="label" id="31">
		<left>30</left><top>58</top><width>560</width><height>36</height>
		<font>font_small</font><textcolor>dim</textcolor><align>right</align>
	</control>
	<control type="progress" id="32">
		<left>30</left><top>104</top><width>560</width><height>10</height>
		<texturebg border="5" colordiffuse="30FFFFFF">common/pill.png</texturebg>
		<midtexture border="5" colordiffuse="accent">common/pill.png</midtexture>
	</control>
</control>''')

# ---------------------------------------------------------------- DialogSelect
def select_list(cid, detailed):
    icon = f'''<control type="image">
		<left>740</left><top>12</top><width>60</width><height>60</height>
		<texture background="true" diffuse="masks/mask_square.png">$INFO[ListItem.Icon]</texture>
		<aspectratio>keep</aspectratio>
	</control>''' if detailed else ""
    lw = 670 if detailed else 750
    sel = '''<control type="image">
		<left>30</left><top>22</top><width>40</width><height>40</height>
		<texture colordiffuse="$PARAM_COL">icons/check.png</texture>
		<visible>ListItem.IsSelected</visible>
	</control>'''
    label2 = '''<control type="label">
		<left>40</left><top>48</top><width>%d</width><height>30</height>
		<font>font_tiny</font><textcolor>$PARAM_DIM</textcolor><align>right</align>
		<label>$INFO[ListItem.Label2]</label>
	</control>''' % lw if detailed else ""
    top_label = 8 if detailed else 0
    h_label = 46 if detailed else 84
    def layout(focused):
        col = "FF061018" if focused else "accent"
        dim = "FF0B2530" if focused else "dimmer"
        tc = "FF061018" if focused else "text"
        bg = '''<control type="image"><width>820</width><height>80</height>
		<texture border="16" colordiffuse="accent">common/panel_sm.png</texture><visible>Control.HasFocus(%d)</visible></control>''' % cid if focused else ""
        return f'''{bg}
	{icon}
	<control type="label">
		<left>90</left><top>{top_label}</top><width>{lw - 50}</width><height>{h_label}</height>
		<font>{"font_body_bold" if focused else "font_body"}</font><textcolor>{tc}</textcolor><align>right</align><aligny>center</aligny>
		<label>$INFO[ListItem.Label]</label>
	</control>
	{label2.replace("$PARAM_DIM", dim)}
	{sel.replace("$PARAM_COL", col)}'''
    return f'''<control type="list" id="{cid}">
	<left>50</left><top>110</top><width>820</width><height>560</height>
	<onup>{cid}</onup><ondown>{cid}</ondown><onleft>9000</onleft><onright>9000</onright>
	<pagecontrol>{cid}1</pagecontrol>
	<itemlayout height="84" width="820">{layout(False)}</itemlayout>
	<focusedlayout height="84" width="820">{layout(True)}</focusedlayout>
</control>'''


w("DialogSelect", f'''
<include>DialogShade</include>
<control type="group">
	<left>400</left><top>110</top><width>1120</width><height>860</height>
	{panel(0, 0, 1120, 860)}
	{heading(1, 50, 30, 820)}
	<control type="label" id="2">
		<left>50</left><top>30</top><width>400</width><height>56</height>
		<font>font_small</font><textcolor>dimmer</textcolor><align>left</align><aligny>center</aligny>
	</control>
	{select_list(3, False)}
	{select_list(6, True)}
	<control type="scrollbar" id="31"><left>895</left><top>110</top><height>700</height><visible>Control.IsVisible(3)</visible></control>
	<control type="scrollbar" id="61"><left>895</left><top>110</top><height>700</height><visible>Control.IsVisible(6)</visible></control>
	<control type="grouplist" id="9000">
		<left>920</left><top>110</top><width>170</width><height>500</height>
		<orientation>vertical</orientation><itemgap>16</itemgap>
		<onleft>3</onleft><onleft>6</onleft><onright>3</onright><onright>6</onright>
		<control type="button" id="5"><width>170</width><height>72</height><font>font_small_bold</font><label>אישור</label></control>
		<control type="button" id="7"><width>170</width><height>72</height><font>font_small_bold</font><label>ביטול</label></control>
		<control type="button" id="8"><width>170</width><height>72</height><font>font_small_bold</font><label></label></control>
	</control>
</control>''', dialog_extra(3))
# fix list height to fit panel
p = X + "DialogSelect.xml"
s = open(p, encoding="utf-8").read().replace("<height>560</height>", "<height>720</height>")
open(p, "w", encoding="utf-8").write(s)

# ---------------------------------------------------------------- DialogContextMenu
w("DialogContextMenu", '''
<include>DialogShade</include>
<control type="group">
	<centerleft>50%</centerleft><centertop>50%</centertop><width>680</width><height>900</height>
	<control type="image" id="999">
		<left>0</left><top>0</top><width>680</width><height>200</height>
		<texture border="32" colordiffuse="panel">common/panel.png</texture>
	</control>
	<control type="grouplist" id="996">
		<left>30</left><top>30</top><width>620</width><height>840</height>
		<itemgap>6</itemgap>
	</control>
	<control type="button" id="1000">
		<width>620</width><height>76</height>
		<font>font_body</font><align>right</align><textoffsetx>30</textoffsetx>
		<texturenofocus border="16" colordiffuse="00FFFFFF">common/panel_sm.png</texturenofocus>
	</control>
</control>''', '\t<defaultcontrol always="true">996</defaultcontrol>\n\t<include>DialogPop</include>\n')

# ---------------------------------------------------------------- DialogKeyboard
KW, KH, GAP = 128, 86, 12
ROW_IDS = [100, 120, 140, 160]
NKEYS = 12
x0 = (1920 - (NKEYS * KW + (NKEYS - 1) * GAP)) // 2
y0 = 540
keys = []
for r, base in enumerate(ROW_IDS):
    for c in range(NKEYS):
        kid = base + c
        left = base + (c - 1) if c > 0 else base + NKEYS - 1
        right = base + (c + 1) if c < NKEYS - 1 else base
        up = ROW_IDS[r - 1] + c if r > 0 else 312
        down = ROW_IDS[r + 1] + c if r < 3 else None
        keys.append((kid, x0 + c * (KW + GAP), y0 + r * (KH + GAP), left, right, up, down, c))
# bottom special row: (id, label/icon, width)
SPECIAL = [(302, "icons/shift.png", 1), (304, "#?1", 1), (309, "icons/globe.png", 1), (32, "icons/space.png", 4),
           (8, "icons/backspace.png", 2), (305, "icons/arrow_left.png", 1), (306, "icons/arrow_right.png", 1), (300, "סיום", 1)]
sp_ctrls = []
xs = x0
sy = y0 + 4 * (KH + GAP)
col_map = {}
spec_pos = []
for i, (sid, lab, units) in enumerate(SPECIAL):
    width = units * KW + (units - 1) * GAP
    spec_pos.append((sid, xs, width, lab))
    start_col = (xs - x0) // (KW + GAP)
    for cc in range(start_col, start_col + units):
        col_map[cc] = sid
    xs += width + GAP
row4_ids = [s[0] for s in SPECIAL]
key_xml = []
for kid, kx, ky, left, right, up, down, c in keys:
    down = down if down is not None else col_map.get(c, 300)
    key_xml.append(f'''<control type="button" id="{kid}">
	<left>{kx}</left><top>{ky}</top><width>{KW}</width><height>{KH}</height>
	<font>font_key</font><align>center</align><aligny>center</aligny>
	<texturenofocus border="16" colordiffuse="1AFFFFFF">common/panel_sm.png</texturenofocus>
	<onleft>{left}</onleft><onright>{right}</onright><onup>{up}</onup><ondown>{down}</ondown>
</control>''')
for i, (sid, sx, width, lab) in enumerate(spec_pos):
    left = row4_ids[i - 1] if i > 0 else row4_ids[-1]
    right = row4_ids[i + 1] if i < len(row4_ids) - 1 else row4_ids[0]
    up_col = (sx - x0) // (KW + GAP)
    up = ROW_IDS[3] + up_col
    color = ' colordiffuse="accent"' if sid == 300 else ' colordiffuse="33FFFFFF"'
    focus_col = ' colordiffuse="text"' if sid == 300 else ' colordiffuse="accent"'
    is_icon = lab.startswith("icons/")
    label = "" if is_icon else lab
    tc = "FF061018" if sid == 300 else "text"
    key_xml.append(f'''<control type="button" id="{sid}">
	<left>{sx}</left><top>{sy}</top><width>{width}</width><height>{KH}</height>
	<font>font_key</font><label>{label}</label><textcolor>{tc}</textcolor>
	<texturenofocus border="16"{color}>common/panel_sm.png</texturenofocus>
	<texturefocus border="16"{focus_col}>common/panel_sm.png</texturefocus>
	<onleft>{left}</onleft><onright>{right}</onright><onup>{up}</onup><ondown>312</ondown>
</control>''')
    if is_icon:
        key_xml.append(f'''<control type="image">
	<left>{sx + (width - 44) // 2}</left><top>{sy + (KH - 44) // 2}</top><width>44</width><height>44</height>
	<texture colordiffuse="text">{lab}</texture>
	<visible>!Control.HasFocus({sid})</visible>
</control>
<control type="image">
	<left>{sx + (width - 44) // 2}</left><top>{sy + (KH - 44) // 2}</top><width>44</width><height>44</height>
	<texture colordiffuse="FF061018">{lab}</texture>
	<visible>Control.HasFocus({sid})</visible>
</control>''')
kb_w = NKEYS * KW + (NKEYS - 1) * GAP
w("DialogKeyboard", f'''
<include>DialogShade</include>
<control type="group">
	<animation effect="slide" start="0,300" end="0,0" time="300" tween="cubic" easing="out">WindowOpen</animation>
	<animation effect="slide" start="0,0" end="0,300" time="220" tween="cubic" easing="in">WindowClose</animation>
	{panel(x0 - 50, 270, kb_w + 100, 790)}
	<control type="label" id="311">
		<left>{x0}</left><top>296</top><width>{kb_w}</width><height>56</height>
		<font>font_heading</font><align>right</align><aligny>center</aligny>
	</control>
	<control type="label" id="313">
		<left>{x0}</left><top>296</top><width>{kb_w}</width><height>56</height>
		<font>font_body</font><textcolor>dim</textcolor><align>left</align><aligny>center</aligny>
	</control>
	<control type="edit" id="312">
		<left>{x0}</left><top>370</top><width>{kb_w}</width><height>100</height>
		<font>font_title</font><textcolor>text</textcolor><focusedcolor>text</focusedcolor>
		<align>right</align><aligny>center</aligny><textoffsetx>40</textoffsetx>
		<texturefocus border="32" colordiffuse="FF22304D">common/pill.png</texturefocus>
		<texturenofocus border="32" colordiffuse="FF1A2540">common/pill.png</texturenofocus>
		<ondown>{ROW_IDS[0] + 5}</ondown><onup>300</onup>
	</control>
	<control type="label">
		<left>{x0}</left><top>478</top><width>{kb_w}</width><height>40</height>
		<font>font_tiny</font><textcolor>dimmer</textcolor><align>right</align>
		<label>[COLOR accent]$INFO[Control.GetLabel(309)][/COLOR]   שינוי שפה: כפתור הגלובוס</label>
	</control>
	{"".join(key_xml)}
</control>''', '\t<defaultcontrol always="true">' + str(ROW_IDS[0] + 5) + '</defaultcontrol>\n')

# ---------------------------------------------------------------- DialogNumeric
num = []
order = [[1, 2, 3], [4, 5, 6], [7, 8, 9], ["bk", 0, "ok"]]
for r, row in enumerate(order):
    for c, k in enumerate(row):
        cid = {"bk": 23, "ok": 21}.get(k, 10 + k if isinstance(k, int) else 0)
        label = {"bk": "⌫", "ok": "אישור"}.get(k, str(k))
        if k == "bk":
            label = "מחק"
        acc = ' colordiffuse="accent"' if k == "ok" else ""
        num.append(f'''<control type="button" id="{cid}">
	<left>{60 + c * 170}</left><top>{200 + r * 110}</top><width>150</width><height>94</height>
	<font>font_key</font><label>{label}</label>
	{"<texturenofocus border='16' colordiffuse='accent'>common/panel_sm.png</texturenofocus><textcolor>FF061018</textcolor><texturefocus border='16' colordiffuse='text'>common/panel_sm.png</texturefocus>" if k == "ok" else ""}
</control>''')
# navigation for numeric via grid
grid_ids = [[11, 12, 13], [14, 15, 16], [17, 18, 19], [23, 10, 21]]
num_xml = "".join(num)
for r in range(4):
    for c in range(3):
        cid = grid_ids[r][c]
        nav = f"<onleft>{grid_ids[r][c - 1]}</onleft><onright>{grid_ids[r][(c + 1) % 3]}</onright><onup>{grid_ids[r - 1][c]}</onup><ondown>{grid_ids[(r + 1) % 4][c]}</ondown>"
        num_xml = num_xml.replace(f'<control type="button" id="{cid}">', f'<control type="button" id="{cid}">{nav}', 1)
w("DialogNumeric", f'''
<include>DialogShade</include>
<control type="group">
	<left>720</left><top>170</top><width>600</width><height>700</height>
	{panel(0, 0, 600, 700)}
	{heading(1, 50, 26, 500)}
	<control type="label" id="4">
		<left>60</left><top>110</top><width>480</width><height>70</height>
		<font>font_title</font><align>center</align><aligny>center</aligny>
	</control>
	{num_xml}
</control>''', dialog_extra(15))

# ---------------------------------------------------------------- DialogBusy
w("DialogBusy", '''
<control type="group">
	<left>880</left><top>460</top><width>160</width><height>160</height>
	<animation effect="fade" start="0" end="100" time="300" delay="300">WindowOpen</animation>
	<include content="Panel"><param name="width">160</param><param name="height">160</param></include>
	<include content="Spinner"><param name="left">40</param><param name="top">40</param><param name="size">80</param></include>
	<control type="progress" id="10">
		<left>20</left><top>136</top><width>120</width><height>6</height>
		<visible>Integer.IsGreater(System.Progressbar,0)</visible>
		<info>System.Progressbar</info>
	</control>
</control>''')
w("DialogBusyNoCancel", open(X + "DialogBusy.xml", encoding="utf-8").read().split("<controls>")[1].split("</controls>")[0])

# ---------------------------------------------------------------- DialogNotification
w("DialogNotification", f'''
<control type="group">
	<left>1220</left><top>40</top><width>660</width><height>150</height>
	<animation effect="slide" start="720,0" end="0,0" time="350" tween="cubic" easing="out">WindowOpen</animation>
	<animation effect="slide" start="0,0" end="720,0" time="300" tween="cubic" easing="in">WindowClose</animation>
	{panel(0, 0, 660, 150)}
	<control type="image">
		<left>0</left><top>0</top><width>8</width><height>150</height>
		<texture border="4" colordiffuse="accent">common/pill.png</texture>
	</control>
	<control type="image" id="400">
		<left>550</left><top>35</top><width>80</width><height>80</height>
		<aspectratio>keep</aspectratio>
	</control>
	<control type="label" id="401">
		<left>30</left><top>22</top><width>500</width><height>44</height>
		<font>font_body_bold</font><align>right</align>
	</control>
	<control type="textbox" id="402">
		<left>30</left><top>68</top><width>500</width><height>70</height>
		<font>font_small</font><textcolor>dim</textcolor><align>right</align>
	</control>
</control>''')

# ---------------------------------------------------------------- Settings templates
def settings_templates(width):
    return f'''
<control type="button" id="7"><width>{width}</width><height>80</height><align>right</align><font>font_body</font>
	<texturenofocus border="16" colordiffuse="00FFFFFF">common/panel_sm.png</texturenofocus></control>
<control type="radiobutton" id="8"><width>{width}</width><height>80</height></control>
<control type="spincontrolex" id="9"><width>{width}</width><height>80</height></control>
<control type="button" id="10"><width>400</width><height>76</height><align>right</align><textoffsetx>30</textoffsetx>
	<font>font_body</font><texturenofocus border="16" colordiffuse="00FFFFFF">common/panel_sm.png</texturenofocus></control>
<control type="image" id="11"><width>{width}</width><height>2</height><texture colordiffuse="20FFFFFF">common/white.png</texture></control>
<control type="edit" id="12"><width>{width}</width><height>80</height></control>
<control type="sliderex" id="13"><width>{width}</width><height>80</height></control>
<control type="label" id="14"><width>{width}</width><height>56</height><font>font_small_bold</font><textcolor>accent</textcolor><align>right</align><aligny>bottom</aligny></control>
<control type="colorbutton" id="15"><width>{width}</width><height>80</height></control>'''


SETTING_BUTTONS = '''<control type="grouplist" id="9001">
	<left>{l}</left><top>{t}</top><width>{wd}</width><height>76</height>
	<orientation>horizontal</orientation><align>center</align><itemgap>20</itemgap>
	<onup>5</onup><ondown>5</ondown>
	<control type="button" id="28"><width>240</width><height>76</height><label>אישור</label></control>
	<control type="button" id="29"><width>240</width><height>76</height><label>ביטול</label></control>
	<control type="button" id="30"><width>240</width><height>76</height><label>ברירת מחדל</label></control>
</control>'''

# DialogSettings (generic, OSD settings, etc.)
w("DialogSettings", f'''
<include>DialogShade</include>
<control type="group">
	<left>310</left><top>80</top><width>1300</width><height>920</height>
	{panel(0, 0, 1300, 920)}
	{heading(2, 50, 26, 1200)}
	<control type="grouplist" id="5">
		<left>50</left><top>110</top><width>1200</width><height>620</height>
		<itemgap>4</itemgap><pagecontrol>60</pagecontrol>
		<onup>5</onup><ondown>9001</ondown><onleft>5</onleft><onright>5</onright>
	</control>
	<control type="scrollbar" id="60"><left>1262</left><top>110</top><height>620</height></control>
	<control type="textbox" id="6">
		<left>50</left><top>740</top><width>1200</width><height>70</height>
		<font>font_small</font><textcolor>dimmer</textcolor><align>right</align>
	</control>
	{SETTING_BUTTONS.format(l=50, t=820, wd=1200)}
	<control type="group">
		<visible>false</visible>
		{settings_templates(1200)}
	</control>
</control>''', dialog_extra(5))

# DialogAddonSettings
w("DialogAddonSettings", f'''
<include>DialogShade</include>
<control type="group">
	<left>110</left><top>70</top><width>1700</width><height>940</height>
	{panel(0, 0, 1700, 940)}
	{heading(2, 50, 26, 1600)}
	<control type="grouplist" id="3">
		<left>1260</left><top>110</top><width>400</width><height>800</height>
		<itemgap>8</itemgap><onleft>5</onleft><onright>5</onright>
	</control>
	<control type="image">
		<left>1230</left><top>110</top><width>2</width><height>800</height>
		<texture colordiffuse="20FFFFFF">common/white.png</texture>
	</control>
	<control type="grouplist" id="5">
		<left>50</left><top>110</top><width>1150</width><height>660</height>
		<itemgap>4</itemgap><pagecontrol>60</pagecontrol>
		<onup>5</onup><ondown>9001</ondown><onleft>3</onleft><onright>3</onright>
	</control>
	<control type="scrollbar" id="60"><left>1210</left><top>110</top><height>660</height></control>
	<control type="textbox" id="6">
		<left>50</left><top>776</top><width>1150</width><height>60</height>
		<font>font_small</font><textcolor>dimmer</textcolor><align>right</align>
	</control>
	{SETTING_BUTTONS.format(l=50, t=840, wd=1150)}
	<control type="group">
		<visible>false</visible>
		{settings_templates(1150)}
	</control>
</control>''', dialog_extra(5))

# SettingsCategory (Kodi settings pages)
w("SettingsCategory", f'''
<include>GlobalBackground</include>
<include>FadeWindow</include>
<include content="WindowHeader"><param name="title">הגדרות  ›  $INFO[System.CurrentWindow]</param></include>
<control type="group">
	{panel(60, 170, 1800, 870, "panel_glass")}
	<control type="grouplist" id="3">
		<left>1440</left><top>200</top><width>390</width><height>800</height>
		<itemgap>8</itemgap><onleft>5</onleft><onright>5</onright>
	</control>
	<control type="image">
		<left>1410</left><top>200</top><width>2</width><height>810</height>
		<texture colordiffuse="20FFFFFF">common/white.png</texture>
	</control>
	<control type="grouplist" id="5">
		<left>100</left><top>200</top><width>1270</width><height>700</height>
		<itemgap>4</itemgap><pagecontrol>60</pagecontrol>
		<onup>5</onup><ondown>5</ondown><onleft>3</onleft><onright>3</onright>
	</control>
	<control type="scrollbar" id="60"><left>84</left><top>200</top><height>700</height></control>
	<control type="textbox" id="6">
		<left>100</left><top>920</top><width>1270</width><height>100</height>
		<font>font_small</font><textcolor>dimmer</textcolor><align>right</align>
	</control>
	<control type="button" id="20">
		<left>100</left><top>120</top><width>360</width><height>60</height>
		<font>font_small_bold</font><label>רמת הגדרות: $INFO[Control.GetLabel(20)]</label>
		<visible>false</visible>
	</control>
	<control type="label" id="2"><visible>false</visible></control>
	<control type="group">
		<visible>false</visible>
		{settings_templates(1270).replace('<width>400</width><height>76</height><align>right</align>', '<width>390</width><height>76</height><align>right</align>')}
	</control>
</control>''', '\t<defaultcontrol always="true">3</defaultcontrol>\n')

# Settings hub
HUB = [("ממשק ומראה", "ActivateWindow(InterfaceSettings)", "sliders"), ("נגן", "ActivateWindow(PlayerSettings)", "play"),
       ("מדיה וספריות", "ActivateWindow(MediaSettings)", "folder"), ("שירותים", "ActivateWindow(ServiceSettings)", "globe"),
       ("מערכת", "ActivateWindow(SystemSettings)", "settings"), ("הרחבות", "ActivateWindow(AddonBrowser)", "grid"),
       ("מנהל קבצים", "ActivateWindow(FileManager)", "folder"), ("מידע מערכת", "ActivateWindow(SystemInfo)", "info"),
       ("הסקין שלי", "ActivateWindow(SkinSettings)", "star"),
       ("ויזארד MyBuild", 'ActivateWindow(Videos,"plugin://plugin.program.mybuild.wizard/",return)', "home")]
hub = []
for i, (lab, act, ic) in enumerate(HUB):
    r, c = divmod(i, 5)
    left = 1530 - c * 350
    top = 260 + r * 330
    cid = 100 + i
    hub.append(f'''<control type="group">
	<left>{left}</left><top>{top}</top>
	<control type="button" id="{cid}">
		<width>320</width><height>290</height><label></label>
		<texturefocus border="32" colordiffuse="accent">common/panel.png</texturefocus>
		<texturenofocus border="32" colordiffuse="panel_glass">common/panel.png</texturenofocus>
		<onclick>{act.replace('"', '&quot;')}</onclick>
		<onleft>{100 + (i + 1 if c < 4 and i + 1 < len(HUB) else i)}</onleft>
		<onright>{100 + (i - 1 if c > 0 else i)}</onright>
		<onup>{100 + (i - 5 if r > 0 else i)}</onup>
		<ondown>{100 + (i + 5 if i + 5 < len(HUB) else i)}</ondown>
		<animation effect="zoom" start="100" end="105" time="180" center="auto">Focus</animation>
		<animation effect="zoom" start="105" end="100" time="150" center="auto">UnFocus</animation>
	</control>
	<control type="image">
		<left>115</left><top>60</top><width>90</width><height>90</height>
		<texture colordiffuse="text">icons/{ic}.png</texture>
		<visible>!Control.HasFocus({cid})</visible>
	</control>
	<control type="image">
		<left>115</left><top>60</top><width>90</width><height>90</height>
		<texture colordiffuse="FF061018">icons/{ic}.png</texture>
		<visible>Control.HasFocus({cid})</visible>
	</control>
	<control type="label">
		<left>10</left><top>180</top><width>300</width><height>60</height>
		<font>font_heading</font><align>center</align><textcolor>text</textcolor>
		<label>{lab}</label>
		<visible>!Control.HasFocus({cid})</visible>
	</control>
	<control type="label">
		<left>10</left><top>180</top><width>300</width><height>60</height>
		<font>font_heading</font><align>center</align><textcolor>FF061018</textcolor>
		<label>{lab}</label>
		<visible>Control.HasFocus({cid})</visible>
	</control>
</control>''')
w("Settings", f'''
<include>GlobalBackground</include>
<include>FadeWindow</include>
<include content="WindowHeader"><param name="title">הגדרות</param></include>
{"".join(hub)}''', '\t<defaultcontrol always="true">100</defaultcontrol>\n')

# SystemInfo
info_labels = "".join(f'''<control type="label" id="{i}">
	<left>100</left><top>{150 + i * 62}</top><width>1200</width><height>56</height>
	<font>font_body</font><textcolor>dim</textcolor><align>right</align>
</control>''' for i in range(2, 14))
info_btns = "".join(f'<control type="button" id="{i}"><width>390</width><height>76</height><font>font_body</font><align>right</align><texturenofocus border="16" colordiffuse="00FFFFFF">common/panel_sm.png</texturenofocus></control>' for i in range(94, 101))
w("SettingsSystemInfo", f'''
<include>GlobalBackground</include>
<include>FadeWindow</include>
<include content="WindowHeader"><param name="title">מידע מערכת</param></include>
{panel(60, 170, 1800, 870, "panel_glass")}
<control type="grouplist" id="9000">
	<left>1440</left><top>200</top><width>390</width><height>800</height><itemgap>8</itemgap>
	{info_btns}
</control>
{info_labels}
<control type="label">
	<left>100</left><top>980</top><width>1270</width><height>40</height>
	<font>font_small</font><textcolor>dimmer</textcolor><align>right</align>
	<label>Kodi $INFO[System.BuildVersion]  •  $INFO[System.FriendlyName]  •  CPU $INFO[System.CPUUsage]  •  זיכרון $INFO[System.Memory(used.percent)]</label>
</control>''', '\t<defaultcontrol always="true">9000</defaultcontrol>\n')

# SkinSettings
COLORS = [("טורקיז", "defaults"), ("סגול", "violet"), ("כתום", "sunset"), ("ירוק", "mint"), ("ורוד", "rose")]
col_btns = "".join(f'''<control type="button" id="{200 + i}">
	<width>300</width><height>76</height><label>{lab}</label>
	<onclick>RunPlugin(plugin://plugin.program.mybuild.wizard/?action=color&amp;c={key})</onclick>
</control>''' for i, (lab, key) in enumerate(COLORS))
w("SkinSettings", f'''
<include>GlobalBackground</include>
<include>FadeWindow</include>
<include content="WindowHeader"><param name="title">הסקין שלי</param></include>
{panel(260, 190, 1400, 800, "panel_glass")}
<control type="grouplist" id="9000">
	<left>310</left><top>230</top><width>1300</width><height>740</height><itemgap>14</itemgap>
	<control type="label"><width>1300</width><height>50</height><font>font_heading</font><label>ערכת צבע</label></control>
	<control type="grouplist" id="9001">
		<width>1300</width><height>76</height><orientation>horizontal</orientation><itemgap>14</itemgap><align>right</align>
		{col_btns}
	</control>
	<control type="image"><width>1300</width><height>2</height><texture colordiffuse="20FFFFFF">common/white.png</texture></control>
	<control type="label"><width>1300</width><height>50</height><font>font_heading</font><label>מסך הבית</label></control>
	<control type="radiobutton" id="301">
		<width>1300</width><height>80</height><label>הצג שורת תצוגה מקדימה מתחת לקטגוריות</label>
		<selected>!Skin.HasSetting(home_no_widget)</selected>
		<onclick>Skin.ToggleSetting(home_no_widget)</onclick>
	</control>
	<control type="radiobutton" id="302">
		<width>1300</width><height>80</height><label>הצג תמונת רקע של התוכן בזמן גלילה</label>
		<selected>!Skin.HasSetting(home_no_hero)</selected>
		<onclick>Skin.ToggleSetting(home_no_hero)</onclick>
	</control>
	<control type="radiobutton" id="303">
		<width>1300</width><height>80</height><label>אנימציות מופחתות (למכשירים חלשים)</label>
		<selected>Skin.HasSetting(reduced_motion)</selected>
		<onclick>Skin.ToggleSetting(reduced_motion)</onclick>
	</control>
	<control type="image"><width>1300</width><height>2</height><texture colordiffuse="20FFFFFF">common/white.png</texture></control>
	<control type="button" id="304">
		<width>1300</width><height>80</height><align>right</align><label>הפעל את ויזארד ההתקנה מחדש</label>
		<onclick>RunPlugin(plugin://plugin.program.mybuild.wizard/?action=wizard)</onclick>
	</control>
</control>''', '\t<defaultcontrol always="true">9001</defaultcontrol>\n')

# ---------------------------------------------------------------- Simple list dialog helper (FileBrowser, Favourites)
def simple_list(cid, l, t, wd, h, onleft="", onright=""):
    def lay(f):
        bg = f'<control type="image"><width>{wd}</width><height>76</height><texture border="16" colordiffuse="accent">common/panel_sm.png</texture><visible>Control.HasFocus({cid})</visible></control>' if f else ""
        tc = "FF061018" if f else "text"
        return f'''{bg}
	<control type="image">
		<left>{wd - 70}</left><top>14</top><width>48</width><height>48</height>
		<texture background="true">$INFO[ListItem.Icon]</texture><aspectratio>keep</aspectratio>
	</control>
	<control type="label">
		<left>30</left><top>0</top><width>{wd - 120}</width><height>76</height>
		<font>{"font_body_bold" if f else "font_body"}</font><textcolor>{tc}</textcolor><align>right</align><aligny>center</aligny>
		<label>$INFO[ListItem.Label]</label>
	</control>'''
    nav = (f"<onleft>{onleft}</onleft>" if onleft else "") + (f"<onright>{onright}</onright>" if onright else "")
    return f'''<control type="list" id="{cid}">
	<left>{l}</left><top>{t}</top><width>{wd}</width><height>{h}</height>{nav}
	<itemlayout height="80" width="{wd}">{lay(False)}</itemlayout>
	<focusedlayout height="80" width="{wd}">{lay(True)}</focusedlayout>
</control>'''


w("FileBrowser", f'''
<include>DialogShade</include>
<control type="group">
	<left>260</left><top>70</top><width>1400</width><height>940</height>
	{panel(0, 0, 1400, 940)}
	{heading(411, 50, 26, 1300)}
	<control type="label" id="412">
		<left>50</left><top>100</top><width>1300</width><height>40</height>
		<font>font_small</font><textcolor>accent</textcolor><align>right</align>
	</control>
	{simple_list(450, 50, 150, 1050, 760, "9000", "9000")}
	<control type="grouplist" id="9000">
		<left>1120</left><top>150</top><width>240</width><height>500</height><itemgap>14</itemgap>
		<onleft>450</onleft><onright>450</onright>
		<control type="button" id="413"><width>240</width><height>76</height><label>אישור</label></control>
		<control type="button" id="414"><width>240</width><height>76</height><label>ביטול</label></control>
		<control type="button" id="415"><width>240</width><height>76</height><font>font_small_bold</font><label>תיקייה חדשה</label></control>
		<control type="button" id="416"><width>240</width><height>76</height><font>font_small_bold</font><label>היפוך</label></control>
	</control>
</control>''', dialog_extra(450))

w("DialogFavourites", f'''
<include>DialogShade</include>
<control type="group">
	<left>460</left><top>110</top><width>1000</width><height>860</height>
	{panel(0, 0, 1000, 860)}
	{heading(0, 50, 26, 900, "מועדפים")}
	{simple_list(450, 50, 120, 900, 700)}
	<control type="label">
		<left>50</left><top>400</top><width>900</width><height>60</height>
		<font>font_body</font><textcolor>dimmer</textcolor><align>center</align>
		<label>אין עדיין מועדפים</label>
		<visible>Integer.IsEqual(Container(450).NumItems,0)</visible>
	</control>
</control>''', dialog_extra(450))

w("FileManager", f'''
<include>GlobalBackground</include>
<include>FadeWindow</include>
<include content="WindowHeader"><param name="title">מנהל קבצים</param></include>
{panel(60, 170, 880, 870, "panel_glass")}
{panel(980, 170, 880, 870, "panel_glass")}
<control type="label" id="101"><left>100</left><top>190</top><width>800</width><height>40</height><font>font_small</font><textcolor>accent</textcolor></control>
<control type="label" id="102"><left>1020</left><top>190</top><width>800</width><height>40</height><font>font_small</font><textcolor>accent</textcolor></control>
{simple_list(20, 90, 240, 820, 780, "21", "21")}
{simple_list(21, 1010, 240, 820, 780, "20", "20")}''', '\t<defaultcontrol always="true">20</defaultcontrol>\n')

w("DialogTextViewer", f'''
<include>DialogShade</include>
<control type="group">
	<left>210</left><top>70</top><width>1500</width><height>940</height>
	{panel(0, 0, 1500, 940)}
	{heading(1, 50, 26, 1400)}
	<control type="textbox" id="5">
		<left>50</left><top>110</top><width>1380</width><height>800</height>
		<font>font_body</font><textcolor>dim</textcolor><align>right</align><pagecontrol>60</pagecontrol>
	</control>
	<control type="scrollbar" id="60"><left>1450</left><top>110</top><height>800</height><onleft>60</onleft></control>
</control>''', dialog_extra(60))

# DialogMediaSource (add source)
w("DialogMediaSource", f'''
<include>DialogShade</include>
<control type="group">
	<left>310</left><top>130</top><width>1300</width><height>820</height>
	{panel(0, 0, 1300, 820)}
	{heading(2, 50, 26, 1200)}
	<control type="label"><left>50</left><top>110</top><width>1200</width><height>40</height><font>font_small</font><textcolor>dim</textcolor><label>נתיבים</label></control>
	{simple_list(10, 300, 160, 950, 240, "9000", "9000")}
	<control type="grouplist" id="9000">
		<left>50</left><top>160</top><width>230</width><height>260</height><itemgap>10</itemgap>
		<onleft>10</onleft><onright>10</onright><ondown>12</ondown>
		<control type="button" id="11"><width>230</width><height>70</height><font>font_small_bold</font><label>עיון</label></control>
		<control type="button" id="13"><width>230</width><height>70</height><font>font_small_bold</font><label>הוסף</label></control>
		<control type="button" id="14"><width>230</width><height>70</height><font>font_small_bold</font><label>הסר</label></control>
	</control>
	<control type="label"><left>50</left><top>440</top><width>1200</width><height>40</height><font>font_small</font><textcolor>dim</textcolor><label>שם המקור</label></control>
	<control type="edit" id="12">
		<left>50</left><top>490</top><width>1200</width><height>84</height>
		<texturenofocus border="16" colordiffuse="row">common/panel_sm.png</texturenofocus>
		<onup>9000</onup><ondown>9001</ondown>
	</control>
	<control type="grouplist" id="9001">
		<left>50</left><top>640</top><width>1200</width><height>76</height>
		<orientation>horizontal</orientation><align>center</align><itemgap>20</itemgap><onup>12</onup>
		<control type="button" id="18"><width>260</width><height>76</height><label>אישור</label></control>
		<control type="button" id="19"><width>260</width><height>76</height><label>ביטול</label></control>
		<control type="button" id="20"><width>300</width><height>76</height><label>סוג תוכן</label></control>
	</control>
</control>''', dialog_extra(11))

# DialogSlider
w("DialogSlider", f'''
<control type="group">
	<left>560</left><top>820</top><width>800</width><height>200</height>
	{panel(0, 0, 800, 200)}
	<control type="label" id="10"><left>40</left><top>20</top><width>720</width><height>50</height><font>font_body_bold</font></control>
	<control type="label" id="12"><left>40</left><top>20</top><width>720</width><height>50</height><font>font_body</font><textcolor>accent</textcolor><align>left</align></control>
	<control type="slider" id="11">
		<left>40</left><top>110</top><width>720</width><height>30</height>
		<texturesliderbar border="15" colordiffuse="30FFFFFF">common/pill.png</texturesliderbar>
		<textureslidernib colordiffuse="text">common/circle.png</textureslidernib>
		<textureslidernibfocus colordiffuse="accent">common/circle.png</textureslidernibfocus>
	</control>
</control>''', '\t<defaultcontrol always="true">11</defaultcontrol>\n')

# DialogAddonInfo
w("DialogAddonInfo", f'''
<include>DialogShade</include>
<control type="group">
	<left>160</left><top>110</top><width>1600</width><height>860</height>
	{panel(0, 0, 1600, 860)}
	<control type="image">
		<left>1270</left><top>50</top><width>280</width><height>280</height>
		<texture diffuse="masks/mask_square.png">$INFO[ListItem.Icon]</texture><aspectratio>keep</aspectratio>
	</control>
	<control type="label">
		<left>50</left><top>50</top><width>1180</width><height>70</height>
		<font>font_title</font><align>right</align>
		<label>$INFO[ListItem.AddonName]</label>
	</control>
	<control type="label">
		<left>50</left><top>126</top><width>1180</width><height>40</height>
		<font>font_small</font><textcolor>accent</textcolor><align>right</align>
		<label>$INFO[ListItem.AddonVersion,גרסה ]$INFO[ListItem.AddonCreator,  •  ]</label>
	</control>
	<control type="textbox">
		<left>50</left><top>190</top><width>1180</width><height>440</height>
		<font>font_body</font><textcolor>dim</textcolor><align>right</align>
		<autoscroll delay="6000" time="2500" repeat="8000">true</autoscroll>
		<label>$INFO[ListItem.AddonDescription]</label>
	</control>
	<control type="grouplist" id="9000">
		<left>50</left><top>700</top><width>1500</width><height>90</height>
		<orientation>horizontal</orientation><itemgap>14</itemgap><align>right</align>
		<control type="button" id="12"><width>200</width><height>76</height><font>font_small_bold</font><label>פתח</label></control>
		<control type="button" id="6"><width>200</width><height>76</height><font>font_small_bold</font><label>התקן</label></control>
		<control type="button" id="8"><width>200</width><height>76</height><font>font_small_bold</font><label>עדכן</label></control>
		<control type="button" id="7"><width>200</width><height>76</height><font>font_small_bold</font><label>הפעל</label></control>
		<control type="button" id="9"><width>200</width><height>76</height><font>font_small_bold</font><label>הגדרות</label></control>
		<control type="button" id="10"><width>200</width><height>76</height><font>font_small_bold</font><label>תלויות</label></control>
		<control type="radiobutton" id="13"><width>260</width><height>76</height><font>font_small_bold</font><label>עדכון אוטומטי</label></control>
	</control>
</control>''', dialog_extra(12))

# DialogVideoInfo
w("DialogVideoInfo", f'''
<include>DialogShade</include>
<control type="image">
	<texture background="true">$INFO[ListItem.Art(fanart)]</texture><aspectratio>scale</aspectratio>
	<animation effect="fade" start="0" end="35" time="400">WindowOpen</animation>
</control>
<control type="group">
	<left>110</left><top>110</top><width>1700</width><height>860</height>
	{panel(0, 0, 1700, 860, "panel_glass")}
	<control type="image">
		<left>1240</left><top>50</top><width>410</width><height>615</height>
		<texture background="true" diffuse="masks/mask_poster.png">$VAR[PosterVar]</texture><aspectratio scalediffuse="false">scale</aspectratio>
	</control>
	<control type="label">
		<left>50</left><top>50</top><width>1150</width><height>76</height>
		<font>font_title</font><align>right</align><label>$INFO[ListItem.Title]</label>
	</control>
	<control type="label">
		<left>50</left><top>130</top><width>1150</width><height>40</height>
		<font>font_small</font><textcolor>accent</textcolor><align>right</align>
		<label>$INFO[ListItem.Year]$INFO[ListItem.Genre,  •  ]$INFO[ListItem.Duration,  •  , דק']$INFO[ListItem.Rating,  •  ★ ]</label>
	</control>
	<control type="textbox">
		<left>50</left><top>200</top><width>1150</width><height>460</height>
		<font>font_body</font><textcolor>dim</textcolor><align>right</align>
		<autoscroll delay="7000" time="3000" repeat="9000">true</autoscroll>
		<label>$INFO[ListItem.Plot]</label>
	</control>
	<control type="grouplist" id="9000">
		<left>50</left><top>720</top><width>1150</width><height>90</height>
		<orientation>horizontal</orientation><itemgap>16</itemgap><align>right</align>
		<control type="button" id="8"><width>300</width><height>80</height><label>הפעל</label></control>
		<control type="button" id="11"><width>300</width><height>80</height><label>טריילר</label></control>
		<control type="button" id="5"><width>300</width><height>80</height><label>גרסאות</label></control>
	</control>
</control>''', dialog_extra(8))

# DialogSubtitles
w("DialogSubtitles", f'''
<include>DialogShade</include>
<control type="group">
	<left>110</left><top>90</top><width>1700</width><height>900</height>
	{panel(0, 0, 1700, 900)}
	<control type="label" id="100"><left>50</left><top>30</top><width>1600</width><height>56</height><font>font_heading</font></control>
	<control type="image" id="110"><left>50</left><top>30</top><width>56</width><height>56</height><aspectratio>keep</aspectratio></control>
	<control type="label" id="140"><left>50</left><top>96</top><width>1600</width><height>40</height><font>font_small</font><textcolor>accent</textcolor></control>
	{simple_list(150, 1260, 160, 400, 600, "120", "120")}
	{simple_list(120, 50, 160, 1180, 700, "150", "150")}
	<control type="button" id="160">
		<left>1260</left><top>790</top><width>400</width><height>76</height><font>font_small_bold</font><label>חיפוש ידני</label>
		<onup>150</onup><onleft>120</onleft>
	</control>
</control>''', dialog_extra(120))

# DialogButtonMenu (power)
w("DialogButtonMenu", f'''
<include>DialogShade</include>
<control type="group">
	<left>660</left><top>300</top><width>600</width><height>480</height>
	{panel(0, 0, 600, 480)}
	{heading(0, 50, 26, 500, "יציאה")}
	<control type="grouplist" id="9000">
		<left>50</left><top>120</top><width>500</width><height>330</height><itemgap>12</itemgap>
		<control type="button" id="9001"><width>500</width><height>80</height><label>יציאה מ-Kodi</label><onclick>Quit</onclick></control>
		<control type="button" id="9002"><width>500</width><height>80</height><label>טעינה מחדש של המסך</label><onclick>ReloadSkin()</onclick></control>
		<control type="button" id="9003"><width>500</width><height>80</height><label>ביטול</label><onclick>Back</onclick></control>
	</control>
</control>''', dialog_extra(9000))

# ---------------------------------------------------------------- Player
PLAYER_INFO = '''
<control type="image">
	<left>0</left><top>620</top><width>1920</width><height>460</height>
	<texture colordiffuse="F2000000">common/grad_v.png</texture>
</control>
<control type="label">
	<left>80</left><top>770</top><width>1760</width><height>70</height>
	<font>font_title</font><align>right</align>
	<label>$INFO[VideoPlayer.Title]</label>
</control>
<control type="label">
	<left>80</left><top>840</top><width>1760</width><height>40</height>
	<font>font_small</font><textcolor>dim</textcolor><align>right</align>
	<label>$INFO[VideoPlayer.TVShowTitle,, ]$INFO[VideoPlayer.Year]$INFO[Player.FinishTime,  •  מסתיים ב-]</label>
</control>
<control type="progress">
	<left>80</left><top>900</top><width>1760</width><height>12</height>
	<texturebg border="6" colordiffuse="30FFFFFF">common/pill.png</texturebg>
	<midtexture border="6" colordiffuse="60FFFFFF">common/pill.png</midtexture>
	<info>Player.ProgressCache</info>
</control>
<control type="progress">
	<left>80</left><top>900</top><width>1760</width><height>12</height>
	<texturebg/>
	<midtexture border="6" colordiffuse="accent">common/pill.png</midtexture>
	<info>Player.Progress</info>
</control>
<control type="label">
	<left>80</left><top>924</top><width>400</width><height>40</height>
	<font>font_small_bold</font><align>left</align>
	<label>$INFO[Player.Time]</label>
</control>
<control type="label">
	<left>1440</left><top>924</top><width>400</width><height>40</height>
	<font>font_small</font><textcolor>dim</textcolor><align>right</align>
	<label>$INFO[Player.Duration]</label>
</control>'''

w("VideoFullScreen", f'''
<control type="group">
	<visible>Player.ShowInfo | Player.Paused | Player.Forwarding | Player.Rewinding</visible>
	<visible>!Window.IsVisible(VideoOSD)</visible>
	<animation effect="fade" time="250">VisibleChange</animation>
	{PLAYER_INFO}
</control>
<control type="group">
	<visible>Player.Paused + !Window.IsVisible(VideoOSD)</visible>
	<animation effect="fade" time="200">VisibleChange</animation>
	<left>880</left><top>420</top>
	<control type="image"><width>160</width><height>160</height><texture colordiffuse="B3000000">common/circle.png</texture></control>
	<control type="image"><left>40</left><top>40</top><width>80</width><height>80</height><texture>icons/pause.png</texture></control>
</control>
<control type="group">
	<visible>Player.Caching</visible>
	<include content="Spinner"><param name="left">920</param><param name="top">500</param><param name="size">80</param></include>
	<control type="label"><left>760</left><top>600</top><width>400</width><height>40</height><align>center</align><font>font_small</font><label>טוען... $INFO[Player.CacheLevel]%</label></control>
</control>''')

w("DialogSeekBar", f'''
<control type="group">
	<visible>!Window.IsVisible(VideoOSD) + !Window.IsVisible(VideoFullScreen) + Player.HasVideo</visible>
	<visible>Player.Seeking | Player.HasPerformedSeek(3)</visible>
	<animation effect="fade" time="200">VisibleChange</animation>
	{PLAYER_INFO.replace("$INFO[Player.Time]", "$INFO[Player.SeekTime]")}
</control>''')

OSD_BTNS = [("prev", "PlayerControl(Previous)"), ("rew", "Seek(-30)"), ("play", "PlayerControl(Play)"),
            ("ff", "Seek(30)"), ("next", "PlayerControl(Next)"), ("subtitles", "ActivateWindow(osdsubtitlesettings)"),
            ("audio", "ActivateWindow(osdaudiosettings)"), ("sliders", "ActivateWindow(osdvideosettings)"), ("stop", "PlayerControl(Stop)")]
osd = []
for i, (ic, act) in enumerate(OSD_BTNS):
    cid = 600 + i
    icon = "$VAR[PlayPauseIcon]" if ic == "play" else "icons/%s.png" % ic
    osd.append(f'''<include content="IconButton"><param name="id">{cid}</param><param name="icon">{icon}</param>
	<param name="onclick">{act}</param><param name="width">96</param><param name="height">96</param><param name="iconsize">52</param>
	<param name="iconleft">22</param><param name="icontop">22</param></include>''')
osd_xml = "".join(osd)
w("VideoOSD", f'''
<control type="group">
	<animation effect="slide" start="0,200" end="0,0" time="260" tween="cubic" easing="out">WindowOpen</animation>
	<animation effect="slide" start="0,0" end="0,200" time="200" tween="cubic" easing="in">WindowClose</animation>
	<control type="image">
		<left>0</left><top>560</top><width>1920</width><height>520</height>
		<texture colordiffuse="FA000000">common/grad_v.png</texture>
	</control>
	{PLAYER_INFO.replace("<top>770</top>", "<top>650</top>").replace("<top>840</top>", "<top>720</top>").replace("<top>900</top>", "<top>780</top>").replace("<top>924</top>", "<top>804</top>")}
	<control type="grouplist" id="100">
		<left>80</left><top>900</top><width>1760</width><height>100</height>
		<orientation>horizontal</orientation><align>center</align><itemgap>20</itemgap>
		{osd_xml}
	</control>
</control>''', '\t<defaultcontrol always="true">602</defaultcontrol>\n')

w("DialogVolumeBar", f'''
<control type="group">
	<left>760</left><top>40</top><width>400</width><height>90</height>
	<animation effect="fade" time="200">WindowOpen</animation>
	<animation effect="fade" time="200">WindowClose</animation>
	{panel(0, 0, 400, 90)}
	<control type="image"><left>300</left><top>21</top><width>48</width><height>48</height><texture colordiffuse="accent">icons/audio.png</texture></control>
	<control type="label"><left>40</left><top>0</top><width>240</width><height>90</height><aligny>center</aligny><font>font_body_bold</font>
		<label>$VAR[VolumeLabel]</label></control>
</control>''')

w("MusicVisualisation", f'''
<control type="image"><texture>special://skin/backgrounds/aurora_dark.jpg</texture></control>
<control type="visualisation" id="2"><visible>false</visible></control>
<control type="group">
	<left>260</left><top>220</top>
	<control type="image">
		<left>1000</left><top>0</top><width>400</width><height>400</height>
		<texture background="true" diffuse="masks/mask_square.png">$INFO[Player.Art(thumb)]</texture><aspectratio>scale</aspectratio>
	</control>
	<control type="label"><left>0</left><top>80</top><width>960</width><height>80</height><font>font_huge</font><label>$INFO[MusicPlayer.Title]</label></control>
	<control type="label"><left>0</left><top>170</top><width>960</width><height>50</height><font>font_heading</font><textcolor>dim</textcolor><label>$INFO[MusicPlayer.Artist]$INFO[MusicPlayer.Album,  •  ]</label></control>
	<control type="label"><left>0</left><top>230</top><width>960</width><height>40</height><font>font_small</font><textcolor>accent</textcolor><label>$INFO[Player.Time]$INFO[Player.Duration, / ]</label></control>
</control>''')

w("Pointer", '''
<control type="image" id="1">
	<width>40</width><height>40</height><texture>common/pointer.png</texture>
	<animation effect="zoom" end="90" time="100" center="auto" condition="Window.IsActive(Pointer)">Conditional</animation>
</control>''')

print("dialogs done:", len([f for f in os.listdir(X)]))
