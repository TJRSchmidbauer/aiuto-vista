#!/usr/bin/env python3
"""Verdrahtungsplaene in Bauteilansicht (Blatt 4 und 5) – Aiuto-Vista CYD."""
import os
from svgkit import Sheet, INK
HERE = os.path.dirname(os.path.abspath(__file__))
RED, BLK, ORA, GRN, BLU, YEL, PUR = "#d32f2f", "#222", "#ef6c00", "#2e7d32", "#1565c0", "#c9a200", "#7b1fa2"
GREY = "#5d676f"

def wire(sh, pts, col, w=5):
    sh.line(pts, color="#ffffff", w=w+4)
    sh.line(pts, color=col, w=w)

def pad(sh, x, y, r=6):
    sh.circle(x, y, r, fill="#d9b44a", stroke="#7a5c00", sw=1.5)
    sh.circle(x, y, r/2.6, fill="#fff", stroke="#7a5c00", sw=1)

def jst(sh, x, y, names, title, cols=None, pitch=32):
    """Steckverbinder am Platinenrand (y = Kante); Namen innen (weiss), Draehte nach unten."""
    n = len(names)
    w = n*pitch+10
    sh.rect(x-w/2, y-8, w, 22, fill="#f4f1e8", stroke="#555", sw=1.5, rx=3)
    sh.text(x, y-40, title, 12, bold=True, anchor="middle", fill="#fff")
    pos = []
    for i, nm in enumerate(names):
        px = x - w/2 + 5 + pitch/2 + i*pitch
        sh.rect(px-4, y-4, 8, 14, fill="#d9b44a", stroke="#7a5c00", sw=1)
        sh.text(px, y-16, nm, 10, bold=True, anchor="middle", fill=(cols[i] if cols else "#fff"))
        pos.append((px, y+10))
    return pos

def mcp(sh, x, y, label, addr, jumper, sc=9):
    """MCP4725-Modul von oben, Stiftleiste links, Reihenfolge OUT GND SCL SDA VCC GND."""
    w, h = 15*sc, 16.6*sc
    sh.rect(x, y, w, h, fill="#1b4fa0", stroke="#0b2a5c", sw=2, rx=6)
    for hx, hy in [(x+w-12, y+12), (x+w-12, y+h-12)]:
        sh.circle(hx, hy, 5, fill="#fff", stroke="#0b2a5c", sw=1.5)
    sh.rect(x+60, y+h/2-24, 50, 44, fill="#222", stroke="#000", sw=1.5, rx=2)
    sh.text(x+85, y+h/2+4, "MCP4725", 10, bold=True, anchor="middle", fill="#ddd")
    sh.rect(x+60, y+h/2+30, 20, 12, fill="#8d6e63", stroke="#4e342e", sw=1)   # Pull-ups (SMD)
    sh.rect(x+90, y+h/2+30, 20, 12, fill="#8d6e63", stroke="#4e342e", sw=1)
    sh.rect(x+w-32, y+h/2-58, 22, 14, fill="#d9b44a", stroke="#7a5c00", sw=1)   # ADDR-Loetbruecke
    sh.text(x+w-21, y+h/2-62, "A0", 10, bold=True, anchor="middle", fill="#fff")
    sh.text(x+w/2, y+h+16, label, 14, bold=True, anchor="middle")
    sh.text(x+w/2, y+h+32, addr + " · " + jumper, 11, anchor="middle", fill=GREY)
    pins = {}
    pitch = 2.54*sc
    y0 = y + (h-5*pitch)/2
    for i, nm in enumerate(["OUT", "GND", "SCL", "SDA", "VCC", "GND"]):
        py = y0 + i*pitch
        pad(sh, x+9, py, 5.5)
        sh.text(x+20, py+4, nm, 10, bold=True, fill="#fff")
        pins[(nm, i)] = (x+9, py)
    return pins

def bnc(sh, x, y, label):
    """BNC-Einbaubuchse von hinten (Loetseite) mit zwei Flaechen."""
    r = 34
    sh.add(f'<rect x="{x-r-8}" y="{y-r-8}" width="{2*r+16}" height="{2*r+16}" rx="6" fill="#eef0f2" stroke="#9aa3a9" stroke-width="1.5"/>')
    sh.circle(x, y, r, fill="#c9cfd4", stroke=INK, sw=2.5)
    sh.add(f'<rect x="{x-r-2}" y="{y-r*0.66-1}" width="{2*r+4}" height="2" fill="#fff"/>')
    sh.circle(x, y, 22, fill="#e3e7ea", stroke=INK, sw=2)
    sh.circle(x, y, 10, fill="#d9b44a", stroke="#7a5c00", sw=2)        # Loetoese Seele
    sh.circle(x, y, 4, fill="#fff", stroke="#7a5c00", sw=1)
    sh.rect(x-9, y+26, 18, 24, fill="#d9b44a", stroke="#7a5c00", sw=1.5, rx=2)   # Masse-Fahne
    sh.circle(x, y+43, 3.5, fill="#fff", stroke="#7a5c00", sw=1)
    sh.text(x, y-r-16, label, 14, bold=True, anchor="middle")
    return (x, y), (x, y+43)

def resistor(sh, x, y, label, w=64):
    sh.line([(x-w/2-14, y), (x+w/2+14, y)], color="#999", w=2)
    sh.rect(x-w/2, y-9, w, 18, fill="#e6c68a", stroke="#7a5c00", sw=1.5, rx=8)
    for dx, c in [(-18, "#c62828"), (-8, "#c62828"), (2, "#6d4c41"), (16, "#c9a200")]:
        sh.rect(x+dx-2, y-9, 4, 18, fill=c, stroke="none", sw=0)
    sh.text(x, y-16, label, 12, bold=True, anchor="middle")

def legend(sh, x, y, items):
    sh.text(x, y, "Leitungsfarben", 14, bold=True)
    for i, (c, t) in enumerate(items):
        sh.rect(x, y+12+i*22, 34, 7, fill=c, stroke="none", sw=0); sh.text(x+44, y+20+i*22, t, 12)

# ----------------------------------------------------------------------------
def sheet4():
    sh = Sheet(title="Verdrahtungsplan – CYD, DAC-Module, BNC", sheet="4 / 5",
               subtitle="Bauteilansicht (Platinen von der Rückseite gesehen)")
    sc = 5.6; cw, ch = 85.8*sc, 51.6*sc; cx, cy = 110, 140
    sh.rect(cx, cy, cw, ch, fill="#0e5a3a", stroke="#063a24", sw=3, rx=10)
    for hx in (cx+(85.8-78.5)/2*sc, cx+cw-(85.8-78.5)/2*sc):
        for hy in (cy+(51.6-42)/2*sc, cy+ch-(51.6-42)/2*sc):
            sh.circle(hx, hy, 7, fill="#fff", stroke="#063a24", sw=2)
    sh.rect(cx+170, cy+40, 150, 90, fill="#bfc5ca", stroke="#555", sw=2, rx=3)
    sh.text(cx+245, cy+88, "ESP32-WROOM-32", 13, bold=True, anchor="middle")
    sh.rect(cx+345, cy+60, 90, 60, fill="#1b1b1b", stroke="#000", sw=1.5, rx=2)
    sh.text(cx+390, cy+95, "SD-Karte", 11, anchor="middle", fill="#ccc")
    sh.text(cx+cw/2, cy+ch/2+10, "CYD ESP32-2432S028 · Rückseite", 14, bold=True, anchor="middle", fill="#fff")
    sh.rect(cx-10, cy+60, 20, 36, fill="#d0d4d8", stroke="#555", sw=1.5, rx=3); sh.text(cx-14, cy+82, "USB-C", 11, anchor="end")
    sh.rect(cx-10, cy+120, 20, 24, fill="#d0d4d8", stroke="#555", sw=1.5, rx=3); sh.text(cx-14, cy+136, "Micro-USB", 11, anchor="end")
    sh.text(cx, cy-14, "USB-Seite = links (Rückansicht) = rechts von vorn gesehen", 12, fill=GREY)
    sh.text(cx+14, cy+24, "Lage der Stecker nach Platinenaufdruck prüfen.", 11, fill="#e8f5e9")
    ey = cy+ch
    p1 = jst(sh, cx+85, ey, ["VIN", "IO1", "IO3", "GND"], "P1 (Strom)")
    cn1 = jst(sh, cx+250, ey, ["3V3", "IO27", "IO22", "GND"], "CN1 (I²C → DACs)")
    p3 = jst(sh, cx+415, ey, ["GND", "IO35", "IO22", "IO21"], "P3 (frei)")
    m1 = mcp(sh, 760, 140, "U1 · MCP4725 (CH1)", "0x60", "A0 offen")
    m2 = mcp(sh, 760, 410, "U2 · MCP4725 (CH2)", "0x61", "A0 an VCC gelötet")
    chan = {"SCL": 650, "SDA": 668, "VCC": 686, "GND": 704}
    mapping = [("VCC", ORA, cn1[0], 650), ("SCL", BLU, cn1[1], 670), ("SDA", GRN, cn1[2], 690), ("GND", BLK, cn1[3], 710)]
    for nm, col, (px, py), ylev in mapping:
        xc = chan[nm]
        targets = [(mx, my) for m in (m1, m2) for (n2, i), (mx, my) in m.items() if n2 == nm and not (nm == "GND" and i == 1)]
        top = min(t[1] for t in targets)
        wire(sh, [(px, py), (px, ylev), (xc, ylev), (xc, top)], col)
        for (mx, my) in targets:
            wire(sh, [(xc, my), (mx, my)], col); sh.dot(xc, my, r=5, color=col)
    sh.text(cx+14, cy+ch/2+36, "P1: VIN ← +5 V (über D1), GND ← Akku-Minus (Blatt 5)", 12, bold=True, fill="#ffcdd2")
    for k, (m, y0, ybel) in enumerate([(m1, 140, 140+149+48), (m2, 410, 410+149+48)]):
        ox, oy = m[("OUT", 0)]
        bx, byc = 1230, oy-26
        (cx0, cy0), (lx, ly) = bnc(sh, bx, byc, f"J{k+1} · BNC CH{k+1}")
        resistor(sh, 1040, byc, f"R{3+k} 220 Ω")
        wire(sh, [(ox, oy), (ox, byc), (1000-32, byc)], YEL, 4)
        wire(sh, [(1040+46, byc), (bx, byc)], YEL, 4)
        wire(sh, [(lx, ly), (lx, ybel), (704, ybel)], BLK, 4); sh.dot(704, ybel, r=5, color=BLK)
    legend(sh, 60, 780, [(ORA, "3V3  (CN1 → VCC beider Module)"), (BLU, "SCL = IO27"), (GRN, "SDA = IO22"), (BLK, "GND (auch BNC-Außenleiter)"), (YEL, "OUT → 220 Ω → BNC-Mittelstift")])
    sh.text(500, 792, "Hinweise", 14, bold=True)
    for i, t in enumerate([
        "• Nur eine GND-Leitung je Modul nötig, die beiden GND-Stifte sind auf dem Modul verbunden.",
        "• 100 nF direkt zwischen VCC und GND jedes Moduls (Lötstifte) einlöten.",
        "• BNC-Außenleiter: schwarze Leitung vom Lötfähnchen zur GND-Sammelleitung.",
        "• Gewinde der Buchse Ø 10 mm mit zwei Flächen (9 mm), passend zum Gehäuseausschnitt.",
        "• 220-Ω-Widerstand direkt an der BNC-Seele; Farbringe: rot-rot-braun-gold.",
        "• Vor dem Einbau: I²C-Scan, 0x60 und 0x61 müssen erscheinen."]):
        sh.text(500, 816+i*20, t, 12)
    return sh

def sheet5():
    sh = Sheet(title="Verdrahtungsplan – Stromversorgung", sheet="5 / 5",
               subtitle="3 × AA, Schalter, MT3608, Diode, CYD-Stecker P1")
    # Zellfach (Draufsicht): 3 Zellen nebeneinander, Feder links (−), Platte rechts (+)
    sh.rect(50, 100, 470, 300, fill="#f6f5f1", stroke="#888", sw=2, rx=8, dash="8 5")
    sh.text(62, 124, "Zellfach (gedruckt), von vorn gesehen", 13, bold=True, fill=GREY)
    ys = [165, 255, 345]
    pos = {}
    for i, y in enumerate(ys):
        sh.rect(120, y-22, 250, 44, fill="#ffd54f", stroke="#8a6d00", sw=2, rx=20)
        sh.rect(370, y-8, 14, 16, fill="#bfc5ca", stroke="#555", sw=1.5)
        sh.text(245, y+5, f"B{i+1}  AA 1,5 V", 14, bold=True, anchor="middle")
        sh.text(138, y+5, "−", 18, bold=True); sh.text(350, y+5, "+", 18, bold=True)
        # Feder links
        pts = [(100, y)]
        for k in range(6): pts.append((100+k*3.3, y + (7 if k % 2 == 0 else -7)))
        sh.line([(108, y-10), (116, y-5), (108, y), (116, y+5), (108, y+10)], color="#777", w=2)
        sh.rect(92, y-16, 8, 32, fill="#c9cfd4", stroke="#555", sw=1.5)
        sh.rect(396, y-16, 8, 32, fill="#c9cfd4", stroke="#555", sw=1.5)
        sh.text(96, y+32, f"K{i+1}a", 11, bold=True, anchor="middle")
        sh.text(400, y+32, f"K{i+1}b", 11, bold=True, anchor="middle")
        pos[i] = ((96, y), (400, y))
    # Reihenschaltung: W1 K1b->K2a, W2 K2b->K3a
    wire(sh, [(400, ys[0]+16), (440, ys[0]+16), (440, 210), (70, 210), (70, ys[1]), (92, ys[1])], RED, 4)
    sh.text(260, 206, "W1", 13, bold=True, fill=RED, anchor="middle")
    wire(sh, [(400, ys[1]+16), (440, ys[1]+16), (440, 300), (70, 300), (70, ys[2]), (92, ys[2])], "#ad1457", 4)
    sh.text(260, 296, "W2", 13, bold=True, fill="#ad1457", anchor="middle")
    # Pack minus K1a, Pack plus K3b
    wire(sh, [(96, ys[0]-16), (96, 140), (30, 140), (30, 520)], BLK, 5)
    wire(sh, [(400, ys[2]+16), (480, ys[2]+16), (480, 470)], RED, 5)
    sh.text(36, 136, "Pack −", 12, bold=True)
    sh.text(486, 470, "Pack +", 12, bold=True, fill=RED)
    # Schalter S1
    sx, sy = 640, 470
    sh.rect(sx-42, sy-20, 84, 40, fill="#222", stroke="#000", sw=2, rx=4)
    sh.rect(sx-18, sy-12, 36, 24, fill="#9aa3a9", stroke="#555", sw=1.5, rx=2)
    sh.rect(sx-6, sy-18, 12, 16, fill="#e0e0e0", stroke="#555", sw=1)
    lugs = [sx-26, sx, sx+26]
    for i, lx in enumerate(lugs):
        sh.rect(lx-5, sy+20, 10, 26, fill="#d9b44a", stroke="#7a5c00", sw=1.2)
        sh.circle(lx, sy+38, 2.5, fill="#fff", stroke="#7a5c00", sw=1)
    sh.text(sx, sy-34, "S1 Schiebeschalter (Draufsicht)", 12, bold=True, anchor="middle")
    for lx, t in zip(lugs, ["1", "2", "3"]): sh.text(lx, sy+14, t, 11, bold=True, anchor="middle", fill="#fff")
    sh.text(sx+60, sy+4, "Mitte = 2", 11, fill=GREY)
    wire(sh, [(480, 470), (480, 540), (sx, 540), (sx, sy+38)], RED, 5)          # Pack+ -> Mitte
    # MT3608
    mx, my = 800, 260; mw, mh = 216, 102
    sh.rect(mx, my, mw, mh, fill="#1b4fa0", stroke="#0b2a5c", sw=2, rx=5)
    sh.rect(mx+70, my+16, 56, 50, fill="#222", stroke="#000", sw=1.5, rx=3); sh.text(mx+98, my+46, "Spule", 11, anchor="middle", fill="#ccc")
    sh.rect(mx+22, my+20, 26, 30, fill="#2c2c2c", stroke="#000", sw=1.5); sh.text(mx+35, my+39, "IC", 10, anchor="middle", fill="#ccc")
    sh.rect(mx+150, my+16, 30, 30, fill="#2a6fd6", stroke="#0b2a5c", sw=1.5, rx=3); sh.circle(mx+165, my+31, 8, fill="#dfe6ee", stroke="#333", sw=1)
    sh.text(mx+165, my+60, "Trimmer", 10, anchor="middle", fill="#fff")
    sh.text(mx+mw/2, my-12, "U3 · MT3608 Boost-Modul", 14, bold=True, anchor="middle")
    pads = {"IN+": (mx+10, my+14), "IN−": (mx+10, my+mh-14), "OUT+": (mx+mw-10, my+14), "OUT−": (mx+mw-10, my+mh-14)}
    for nm, (px, py) in pads.items():
        pad(sh, px, py, 7)
        if nm.startswith("IN"):
            sh.text(px+12, py+4, nm, 11, bold=True, fill="#fff")
        else:
            sh.text(px-12, py+4, nm, 11, bold=True, fill="#fff", anchor="end")
    # S1 aussen -> IN+
    wire(sh, [(lugs[0], sy+38), (lugs[0], 580), (760, 580), (760, my+14), (mx+10, my+14)], PUR, 4)
    # IN- -> Pack -
    wire(sh, [(mx+10, my+mh-14), (770, my+mh-14), (770, 600), (30, 600), (30, 520)], BLK, 4)
    sh.text(150, 594, "GND-Sammelleitung (Pack −)", 12, bold=True)
    # D1
    dx, dy = 1110, my+14
    sh.line([(dx-50, dy), (dx+50, dy)], color="#999", w=2)
    sh.rect(dx-26, dy-10, 52, 20, fill="#222", stroke="#000", sw=1.5, rx=8)
    sh.rect(dx+14, dy-10, 8, 20, fill="#cfd8dc", stroke="none", sw=0)
    sh.text(dx, dy-20, "D1 · 1N5819", 12, bold=True, anchor="middle")
    sh.text(dx+18, dy+28, "Strich = Kathode", 11, anchor="middle", fill=GREY)
    wire(sh, [(mx+mw-10, my+14), (dx-50, dy)], RED, 5)
    # P1 am CYD
    p1 = jst(sh, 1250, 420, ["VIN", "TX", "RX", "GND"], "CYD · P1", cols=[RED, "#bbb", "#bbb", "#fff"])
    wire(sh, [(dx+50, dy), (1360, dy), (1360, 480), (p1[0][0], 480), p1[0]], RED, 5)
    wire(sh, [(mx+mw-10, my+mh-14), (1150, my+mh-14), (1150, 510), (p1[3][0], 510), p1[3]], BLK, 4)
    sh.text(1250, 545, "TX/RX unbenutzt", 11, fill=GREY, anchor="middle")
    # optional Teiler
    sh.rect(800, 640, 500, 140, fill="none", stroke="#b3261e", sw=1.5, dash="6 4")
    sh.text(812, 662, "optional: Akkuanzeige (Firmware noch nicht umgesetzt)", 12, fill="#b3261e", bold=True)
    sh.text(812, 684, "Pack + (hinter S1) → R1 100 kΩ → Knoten → R2 100 kΩ → GND", 12)
    sh.text(812, 704, "Knoten → CYD P3 · IO35, dazu C2 100 nF vom Knoten nach GND", 12)
    sh.text(812, 724, "Messwert = ½ · U(Pack): frisch 4,8 V → 2,4 V am ADC", 12)
    sh.text(812, 744, "Nicht verbinden, wenn der Teiler nicht gebraucht wird.", 12, fill=GREY)
    legend(sh, 60, 700, [(RED, "Plus (Zellen, Pack +, +5 V)"), (BLK, "Minus / GND"), (PUR, "Pack + hinter dem Schalter"), ("#ad1457", "W2 (Zellen-Verbinder)")])
    sh.text(60, 880, "Inbetriebnahme", 14, bold=True)
    for i, t in enumerate([
        "1. Zellen NICHT einlegen. Schalter, MT3608, D1 verdrahten; Zellen einlegen, S1 an, am Trimmer 5,3 V an OUT+ einstellen (ohne CYD).",
        "2. S1 aus, OUT+/OUT− über D1 mit P1 (VIN/GND) verbinden. Strich der Diode zeigt zum CYD.",
        "3. Zum Flashen über USB: S1 ausschalten (D1 verhindert Rückspeisung des Boosts).",
        "4. Verpolung vermeiden: Federseite (−) links, Plattenseite (+) rechts – alle drei Zellen gleich einlegen."]):
        sh.text(60, 904+i*20, t, 12)
    return sh

if __name__ == "__main__":
    sheet4().save(os.path.join(HERE, "verdrahtungsplan_blatt4.svg"))
    sheet5().save(os.path.join(HERE, "verdrahtungsplan_blatt5.svg"))
    print("ok")
