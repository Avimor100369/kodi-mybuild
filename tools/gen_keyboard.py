# -*- coding: utf-8 -*-
"""DialogKeyboard.xml: 4 rows x 13 keys (ids 100-112,120-132,140-152,160-172) + special row."""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "skin.mybuild", "xml", "DialogKeyboard.xml")
KW, KH, GAP, N = 122, 86, 12, 13
ROWS = [100, 120, 140, 160]
x0 = (1920 - (N * KW + (N - 1) * GAP)) // 2
y0 = 540
kbw = N * KW + (N - 1) * GAP
SPECIAL = [(302, "icons/shift.png", 1), (304, "#?1", 1), (309, "icons/globe.png", 1), (32, "icons/space.png", 5),
           (8, "icons/backspace.png", 2), (305, "icons/arrow_left.png", 1), (306, "icons/arrow_right.png", 1), (300, "סיום", 1)]
assert sum(u for _, _, u in SPECIAL) == N
sy = y0 + 4 * (KH + GAP)
spec, col_map, xs = [], {}, x0
for sid, lab, units in SPECIAL:
    w = units * KW + (units - 1) * GAP
    c0 = (xs - x0) // (KW + GAP)
    for c in range(c0, c0 + units):
        col_map[c] = sid
    spec.append((sid, xs, w, lab, c0))
    xs += w + GAP
out = []
for r, base in enumerate(ROWS):
    for c in range(N):
        kid = base + c
        left = base + (c - 1 if c else N - 1)
        right = base + (c + 1 if c < N - 1 else 0)
        up = ROWS[r - 1] + c if r else 312
        down = ROWS[r + 1] + c if r < 3 else col_map[c]
        out.append(f'''<control type="button" id="{kid}">
	<left>{x0 + c * (KW + GAP)}</left><top>{y0 + r * (KH + GAP)}</top><width>{KW}</width><height>{KH}</height>
	<font>font_key</font><align>center</align><aligny>center</aligny>
	<texturenofocus border="16" colordiffuse="1AFFFFFF">common/panel_sm.png</texturenofocus>
	<onleft>{left}</onleft><onright>{right}</onright><onup>{up}</onup><ondown>{down}</ondown>
</control>''')
ids = [s[0] for s in spec]
for i, (sid, sx, w, lab, c0) in enumerate(spec):
    icon = lab.startswith("icons/")
    hide_text = '<textcolor>00FFFFFF</textcolor><focusedcolor>00FFFFFF</focusedcolor>' if icon else ""
    nofocus = "accent" if sid == 300 else "33FFFFFF"
    focus = "text" if sid == 300 else "accent"
    tc = '<textcolor>FF000000</textcolor><focusedcolor>FF000000</focusedcolor>' if sid == 300 else ""
    out.append(f'''<control type="button" id="{sid}">{hide_text}{tc}
	<left>{sx}</left><top>{sy}</top><width>{w}</width><height>{KH}</height>
	<font>font_key</font><label>{"" if icon else lab}</label>
	<texturenofocus border="16" colordiffuse="{nofocus}">common/panel_sm.png</texturenofocus>
	<texturefocus border="16" colordiffuse="{focus}">common/panel_sm.png</texturefocus>
	<onleft>{ids[i - 1]}</onleft><onright>{ids[(i + 1) % len(ids)]}</onright><onup>{ROWS[3] + c0}</onup><ondown>312</ondown>
</control>''')
    if icon:
        out.append(f'''<control type="image">
	<left>{sx + (w - 44) // 2}</left><top>{sy + (KH - 44) // 2}</top><width>44</width><height>44</height>
	<texture colordiffuse="text">{lab}</texture>
</control>''')
xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
	<defaultcontrol always="true">{ROWS[0] + 6}</defaultcontrol>
	<controls>
<include>DialogShade</include>
<control type="group">
	<animation effect="slide" start="0,300" end="0,0" time="300" tween="cubic" easing="out">WindowOpen</animation>
	<animation effect="slide" start="0,0" end="0,300" time="220" tween="cubic" easing="in">WindowClose</animation>
	<include content="Panel"><param name="left">{x0 - 50}</param><param name="top">270</param><param name="width">{kbw + 100}</param><param name="height">790</param><param name="color">panel</param></include>
	<control type="label" id="311">
		<left>{x0}</left><top>296</top><width>{kbw}</width><height>56</height>
		<font>font_heading</font><align>right</align><aligny>center</aligny>
	</control>
	<control type="label" id="313">
		<left>{x0}</left><top>296</top><width>{kbw}</width><height>56</height>
		<font>font_body</font><textcolor>dim</textcolor><align>left</align><aligny>center</aligny>
	</control>
	<control type="edit" id="312">
		<left>{x0}</left><top>370</top><width>{kbw}</width><height>100</height>
		<font>font_title</font><textcolor>text</textcolor><focusedcolor>text</focusedcolor>
		<align>right</align><aligny>center</aligny><textoffsetx>40</textoffsetx>
		<texturefocus border="32" colordiffuse="FF333333">common/pill.png</texturefocus>
		<texturenofocus border="32" colordiffuse="FF222222">common/pill.png</texturenofocus>
		<ondown>{ROWS[0] + 6}</ondown><onup>300</onup>
	</control>
	<control type="label">
		<left>{x0}</left><top>478</top><width>{kbw}</width><height>40</height>
		<font>font_tiny</font><textcolor>dimmer</textcolor><align>right</align>
		<label>[COLOR accent]$INFO[Control.GetLabel(309)][/COLOR]   •   החלפת שפה: כפתור הגלובוס</label>
	</control>
{"".join(out)}
</control>
	</controls>
</window>
'''
open(OUT, "w", encoding="utf-8").write(xml)
print("keyboard written", x0, kbw)
