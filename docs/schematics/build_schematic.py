#!/usr/bin/env python3
"""Stromlaufplaene (3 Blaetter) fuer Aiuto-Vista mit CYD + 2x MCP4725 + 3xAA.
Ausfuehren:  python3 build_schematic.py   (schreibt stromlaufplan_blatt1..3.svg)"""
import os
from svgkit import Sheet, INK

HERE = os.path.dirname(os.path.abspath(__file__))
C5V, C3V3, CSDA, CSCL, COUT, CBAT = "#c62828", "#e65100", "#2e7d32", "#1565c0", "#8a6d00", "#7b1fa2"
GREY = "#5d676f"

def table(sh, x, y, cols, rows, widths, title, fs=12):
    sh.text(x, y-8, title, 15, bold=True)
    w = sum(widths); h = 22
    sh.rect(x, y, w, h, fill="#eceae4", sw=1.5)
    cx = x
    for c, cw in zip(cols, widths):
        sh.text(cx+6, y+16, c, fs, bold=True); cx += cw
    for i, r in enumerate(rows):
        yy = y + h*(i+1); sh.rect(x, yy, w, h, sw=1); cx = x
        for c, cw in zip(r, widths):
            sh.text(cx+6, yy+16, c, fs); cx += cw

def capH(sh, x, y, label, value):
    """Decoupling cap, vertical, top terminal (x,y-30) bottom (x,y+30)."""
    sh.cap(x, y, label, value)

# ================================================================== Blatt 1
def sheet1():
    sh = Sheet(title="Stromlaufplan – Gesamtübersicht", sheet="1 / 3",
               subtitle="Energie · CYD · 2 × MCP4725 · BNC-Ausgänge")
    # ---------- Stromversorgung ----------
    sh.rect(50, 80, 640, 530, stroke="#9aa3a9", sw=1.5, dash="8 6", fill="none")
    sh.text(62, 102, "Stromversorgung: 3 × AA im Zellfach, Schalter, Boost auf 5 V", 14, bold=True, fill=GREY)
    for cy, lab in [(450, "B1"), (360, "B2"), (270, "B3")]:
        sh.cell(110, cy, lab, "AA 1,5 V")
    sh.line([(110, 390), (110, 420)]); sh.line([(110, 300), (110, 330)])
    sh.line([(110, 480), (110, 510)]); sh.gnd(110, 510); sh.dot(110, 510)
    sh.text(124, 506, "Pack −", 12, fill=GREY)
    sh.line([(110, 240), (110, 210), (150, 210)], color=CBAT)
    sh.text(66, 205, "Pack +", 12, fill=GREY)
    sh.switch(190, 210, "S1", "Schiebeschalter")
    sh.box(330, 170, 190, 140, "U3  MT3608", "Boost-Modul")
    sh.pin(330, 210, "L", "IN+", ln=26); sh.pin(330, 280, "L", "IN−", ln=26)
    sh.pin(520, 210, "R", "OUT+", ln=26); sh.pin(520, 280, "R", "OUT−", ln=26)
    sh.text(425, 246, "Trimmer auf", 12, anchor="middle", fill=GREY); sh.text(425, 262, "5,3 V stellen", 12, anchor="middle", fill=GREY)
    sh.line([(230, 210), (304, 210)], color=CBAT); sh.dot(260, 210, color=CBAT)
    sh.line([(304, 280), (304, 340)]); sh.gnd(304, 340)
    sh.line([(546, 280), (546, 340)]); sh.gnd(546, 340)
    sh.line([(546, 210), (580, 210)], color=C5V)
    sh.diode(610, 210, "D1", "1N5819")
    sh.line([(640, 210), (754, 210)], color=C5V)
    sh.net(660, 210, "+5V", "R", C5V)
    # optional Akkuanzeige
    sh.rect(215, 355, 200, 215, fill="none", stroke="#b3261e", sw=1.2, dash="5 5")
    sh.text(275, 372, "optional: Akkuanzeige", 12, fill="#b3261e"); sh.text(275, 388, "(Firmware noch offen)", 12, fill="#b3261e")
    sh.line([(260, 210), (260, 410)], color=CBAT)
    sh.res(260, 440, "R1", "100 kΩ", vertical=True)       # 410..470
    sh.line([(260, 470), (260, 490)], color=CBAT); sh.dot(260, 490, color=CBAT)
    sh.res(260, 520, "R2", "100 kΩ", vertical=True)       # 490..550
    sh.line([(260, 550), (260, 556)]); sh.gnd(260, 556)
    sh.line([(260, 490), (350, 490)], color=CBAT); sh.dot(350, 490, color=CBAT)
    sh.cap(350, 520, "C2", "100 nF"); sh.line([(350, 550), (350, 556)]); sh.gnd(350, 556)
    sh.line([(350, 490), (754, 490)], color=CBAT)
    sh.text(420, 483, "Messpunkt: ½ · U(Pack)", 12, fill=GREY)
    # ---------- CYD ----------
    sh.box(780, 100, 250, 480, "U0  CYD ESP32-2432S028", "2,8″ Touch · ESP32-WROOM-32", tsize=15)
    sh.text(905, 160, "USB-C / Micro-USB: nur Flashen und Daten", 11, anchor="middle", fill=GREY)
    sh.text(792, 178, "P1  (4-pol. JST)", 12, bold=True, fill=GREY)
    sh.pin(780, 210, "L", "VIN", ln=26)
    sh.pin(780, 240, "L", "TX (IO1)", ln=26); sh.text(742, 234, "nc", 11, fill=GREY, anchor="end")
    sh.pin(780, 270, "L", "RX (IO3)", ln=26); sh.text(742, 264, "nc", 11, fill=GREY, anchor="end")
    sh.pin(780, 300, "L", "GND", ln=26); sh.line([(754, 300), (754, 322)]); sh.gnd(754, 322)
    sh.text(792, 440, "P3  (4-pol. JST)", 12, bold=True, fill=GREY)
    sh.pin(780, 490, "L", "IO35", ln=26)
    sh.pin(780, 520, "L", "GND", ln=26); sh.line([(754, 520), (754, 540)]); sh.gnd(754, 540)
    sh.text(792, 462, "IO22, IO21 unbenutzt", 11, fill=GREY)
    sh.text(1018, 178, "CN1  (4-pol. JST)", 12, bold=True, fill=GREY, anchor="end")
    sh.pin(1030, 210, "R", "3V3", ln=26); sh.pin(1030, 240, "R", "IO27", ln=26)
    sh.pin(1030, 270, "R", "IO22", ln=26); sh.pin(1030, 300, "R", "GND", ln=26)
    sh.line([(1056, 300), (1056, 322)]); sh.gnd(1056, 322)
    # ---------- Busse ----------
    sh.line([(1056, 210), (1085, 210)], color=C3V3); sh.dot(1085, 210, color=C3V3)
    sh.line([(1085, 210), (1085, 550)], color=C3V3)
    sh.line([(1056, 240), (1105, 240)], color=CSCL); sh.dot(1105, 240, color=CSCL)
    sh.line([(1105, 230), (1105, 520)], color=CSCL)
    sh.line([(1056, 270), (1125, 270)], color=CSDA); sh.dot(1125, 270, color=CSDA)
    sh.line([(1125, 200), (1125, 490)], color=CSDA)
    sh.text(1085, 200, "3V3", 12, bold=True, anchor="end", fill=C3V3)
    # ---------- DACs ----------
    def dac(y0, name, addr, a0_gnd, ch):
        x0 = 1190
        sh.box(x0, y0, 160, 220, name, f"MCP4725 · {addr}", tsize=14)
        ys, yc, yv = y0+70, y0+100, y0+130
        sh.pin(x0, ys, "L", "SDA", ln=26); sh.pin(x0, yc, "L", "SCL", ln=26); sh.pin(x0, yv, "L", "VCC", ln=26)
        sh.line([(1125, ys), (1164, ys)], color=CSDA); sh.dot(1125, ys, color=CSDA)
        sh.line([(1105, yc), (1164, yc)], color=CSCL); sh.dot(1105, yc, color=CSCL)
        sh.line([(1085, yv), (1164, yv)], color=C3V3); sh.dot(1085, yv, color=C3V3)
        # 100 nF at VCC, going down
        sh.dot(1148, yv, color=C3V3)
        sh.line([(1148, yv), (1148, yv+22)], color=C3V3)
        sh.add(f'<line x1="1136" y1="{yv+22}" x2="1160" y2="{yv+22}" stroke="{INK}" stroke-width="3"/>')
        sh.add(f'<line x1="1136" y1="{yv+29}" x2="1160" y2="{yv+29}" stroke="{INK}" stroke-width="3"/>')
        sh.line([(1148, yv+29), (1148, yv+40)]); sh.gnd(1148, yv+40)
        sh.text(1166, yv+30, f"C{2+ch}", 12, bold=True); sh.text(1166, yv+44, "100 nF", 11)
        # bottom pins
        sh.line([(x0+50, y0+220), (x0+50, y0+246)]); sh.text(x0+50, y0+212, "GND", 13, bold=True, anchor="middle"); sh.gnd(x0+50, y0+246)
        sh.line([(x0+110, y0+220), (x0+110, y0+246)]); sh.text(x0+110, y0+212, "A0", 13, bold=True, anchor="middle")
        if a0_gnd: sh.gnd(x0+110, y0+246)
        else:
            sh.text(x0+110, y0+262, "3V3", 12, bold=True, anchor="middle", fill=C3V3)
        # output
        sh.pin(x0+160, ys, "R", "OUT", ln=26)
        sh.line([(x0+186, ys), (1385, ys)], color=COUT)
        sh.res(1415, ys, f"R{2+ch}", "220 Ω")
        sh.line([(1445, ys), (1475, ys)], color=COUT)
        sh.bnc(1515, ys, f"J{ch}  BNC", f"CH{ch}")
        sh.gnd(1515, ys+46)
    dac(130, "U1  DAC-A", "0x60", True, 1)
    dac(420, "U2  DAC-B", "0x61", False, 2)
    # ---------- Tabellen ----------
    table(sh, 50, 660, ["Bez.", "Bauteil", "Wert / Typ", "Bemerkung"],
          [["B1–B3", "Mignon-Zellen", "AA 1,5 V", "in Reihe, Zellfach"],
           ["S1", "Schiebeschalter", "3 Lötfahnen", "Mitte + eine Außenfahne"],
           ["U3", "Boost-Modul", "MT3608", "auf 5,3 V stellen (mit D1)"],
           ["D1", "Schottky-Diode", "1N5819", "Strich (Kathode) zum CYD"],
           ["R1, R2", "Widerstände", "100 kΩ", "optional, Akkuanzeige"],
           ["C2", "Kondensator", "100 nF", "optional"],
           ["U1, U2", "DAC-Module", "MCP4725", "0x60 (A0=GND), 0x61 (A0=VCC)"],
           ["C3, C4", "Kondensatoren", "100 nF", "an VCC jedes DAC-Moduls"],
           ["R3, R4", "Widerstände", "220 Ω", "Schutz, in Reihe zum BNC"],
           ["J1, J2", "BNC-Einbaubuchsen", "2 Flächen", "Gewinde 10 mm"]],
          [70, 150, 130, 240], "Bauteilliste")
    table(sh, 700, 660, ["Signal", "CYD-Stecker", "Pin", "geht an"],
          [["+5 V", "P1 (JST)", "VIN", "D1 Kathode"],
           ["GND", "P1 (JST)", "GND", "Pack −, U3 IN−/OUT−"],
           ["3V3", "CN1 (JST)", "3V3", "VCC von U1, U2"],
           ["SCL", "CN1 (JST)", "IO27", "SCL von U1, U2"],
           ["SDA", "CN1 (JST)", "IO22", "SDA von U1, U2"],
           ["GND", "CN1 (JST)", "GND", "GND von U1, U2, BNC"],
           ["Akku", "P3 (JST)", "IO35", "Mitte R1/R2 (optional)"]],
          [70, 100, 70, 220], "Anschlussbelegung CYD (Platinenaufdruck gilt)")
    sh.text(50, 960, "Hinweise", 15, bold=True)
    for i, n in enumerate(["• Boost zuerst im Leerlauf auf 5,3 V einstellen (mit D1, ergibt ≈ 4,95 V an VIN), erst dann an VIN anschließen.",
                           "• Beim Flashen über USB den Schalter S1 ausschalten. D1 verhindert, dass der Boost in den USB-Port speist.",
                           "• DAC-Ausgänge: 0 … 3,3 V. Das Oszilloskop braucht 1 MΩ Eingangswiderstand (nicht 50 Ω).",
                           "• Die BNC-Gehäuse (Masse) beider Buchsen liegen gemeinsam am CYD-GND.",
                           "• Die I²C-Pull-ups (meist 10 kΩ) sitzen auf den MCP4725-Modulen."]):
        sh.text(50, 982+i*20, n, 13)
    return sh

# ================================================================== Blatt 2
def sheet2():
    sh = Sheet(title="Stromlaufplan – Stromversorgung", sheet="2 / 3",
               subtitle="Zellfach (3 × AA), Schalter, MT3608, Diode, Messteiler")
    sh.rect(50, 90, 540, 600, stroke="#9aa3a9", sw=1.5, dash="8 6", fill="none")
    sh.text(62, 112, "Zellfach (gedruckt): 3 Zellen nebeneinander, alle gleich ausgerichtet", 14, bold=True, fill=GREY)
    sh.text(62, 130, "links (x−) Federkontakte = Minus · rechts (x+) Plattenkontakte = Plus (von vorne gesehen)", 12, fill=GREY)
    rows = [("Zelle 1 (vorn)", 200), ("Zelle 2 (Mitte)", 360), ("Zelle 3 (hinten)", 520)]
    for i, (nm, y) in enumerate(rows, start=1):
        sh.text(150, y-34, nm, 13, bold=True)
        sh.rect(130, y-22, 14, 44, fill="#cfd8dc", sw=1.5)
        sh.text(137, y+40, f"K{i}a", 13, bold=True, anchor="middle"); sh.text(137, y+55, "Feder −", 11, anchor="middle", fill=GREY)
        sh.rect(446, y-22, 14, 44, fill="#cfd8dc", sw=1.5)
        sh.text(453, y+40, f"K{i}b", 13, bold=True, anchor="middle"); sh.text(453, y+55, "Platte +", 11, anchor="middle", fill=GREY)
        sh.rect(160, y-18, 250, 36, fill="#fffbe6", sw=2, rx=18); sh.rect(410, y-8, 10, 16, fill="#fffbe6", sw=2)
        sh.text(285, y+6, f"B{i}  AA", 15, bold=True, anchor="middle")
        sh.text(176, y+6, "−", 18, bold=True); sh.text(392, y+6, "+", 18, bold=True)
        sh.line([(144, y), (160, y)]); sh.line([(420, y), (446, y)])
    # Pack minus: K1a -> left bus
    sh.line([(130, 200), (84, 200), (84, 740)], color=INK); sh.text(78, 220, "Pack −", 12, bold=True, anchor="end")
    # W1: K1b -> K2a (below row 1, at y=290)
    sh.line([(460, 200), (500, 200), (500, 290), (100, 290), (100, 360), (130, 360)], color=C5V, w=2.5)
    sh.text(510, 286, "W1", 13, bold=True, fill=C5V)
    # W2: K2b -> K3a (below row 2, at y=450)
    sh.line([(460, 360), (530, 360), (530, 450), (104, 450), (104, 520), (130, 520)], color="#ad1457", w=2.5)
    sh.text(540, 446, "W2", 13, bold=True, fill="#ad1457")
    # Pack plus: K3b -> out
    sh.line([(460, 520), (560, 520), (560, 170), (640, 170)], color=CBAT, w=2.5); sh.text(566, 330, "Pack +", 12, bold=True, fill=CBAT)
    # S1
    sh.box(650, 100, 150, 130, "S1", "")
    sh.text(725, 138, "Schiebeschalter", 11, anchor="middle", fill=GREY)
    sh.text(725, 158, "Fahne 1 (außen)", 12, anchor="middle"); sh.text(725, 170, "Fahne 2 (Mitte)", 12, anchor="middle", bold=True); sh.text(725, 198, "Fahne 3 (außen)", 12, anchor="middle")
    sh.line([(640, 170), (650, 170)], color=CBAT); sh.line([(800, 170), (880, 170)], color=CBAT)
    sh.text(650, 250, "Mitte + eine Außenfahne", 11); sh.text(650, 266, "benutzen, die andere frei lassen.", 11); sh.text(650, 282, "Durchgang prüfen.", 11)
    # MT3608
    sh.box(880, 100, 210, 200, "U3  MT3608", "Boost-Modul")
    sh.pin(880, 170, "L", "IN+", ln=0); sh.pin(880, 270, "L", "IN−", ln=22)
    sh.text(985, 205, "Trimmer: Ausgang", 12, anchor="middle", fill=GREY); sh.text(985, 222, "auf 5,3 V stellen", 12, anchor="middle", fill=GREY)
    sh.pin(1090, 170, "R", "OUT+", ln=26); sh.pin(1090, 270, "R", "OUT−", ln=26)
    sh.line([(1116, 170), (1180, 170)], color=C5V)
    sh.diode(1215, 170, "D1", "1N5819")
    sh.text(1215, 132, "Strich = Kathode", 11, anchor="middle", fill=GREY)
    sh.line([(1245, 170), (1330, 170)], color=C5V)
    sh.text(1250, 152, "+5V → CYD P1 · VIN", 13, bold=True, fill=C5V)
    sh.line([(858, 270), (880, 270)]); sh.line([(858, 270), (858, 740)])
    sh.line([(1116, 270), (1330, 270)]); sh.text(1250, 252, "GND → CYD P1 · GND", 13, bold=True)
    sh.line([(84, 740), (1116, 740)]); sh.dot(858, 270); sh.dot(858, 740); sh.gnd(858, 740)
    sh.line([(1116, 270), (1116, 740)]); sh.dot(1116, 270); sh.dot(1116, 740)
    # Messteiler
    sh.rect(640, 330, 480, 290, fill="none", stroke="#b3261e", sw=1.2, dash="5 5")
    sh.text(652, 352, "optional: Akkuanzeige an CYD P3 · IO35 (Firmware noch nicht umgesetzt)", 12, fill="#b3261e")
    sh.line([(560, 400), (700, 400)], color=CBAT); sh.dot(560, 400, color=CBAT)
    sh.res(730, 400, "R1", "100 kΩ"); sh.line([(760, 400), (800, 400), (800, 440)], color=CBAT)
    sh.dot(800, 440, color=CBAT)
    sh.res(800, 470, "R2", "100 kΩ", vertical=True)     # 440..500
    sh.line([(800, 500), (800, 540)]); sh.gnd(800, 540)
    sh.line([(800, 440), (920, 440)], color=CBAT)
    sh.cap(920, 470, "C2", "100 nF"); sh.line([(920, 500), (920, 540)]); sh.gnd(920, 540); sh.dot(920, 440, color=CBAT)
    sh.line([(920, 440), (1000, 440)], color=CBAT)
    sh.text(1006, 445, "→ CYD P3 · IO35", 13, bold=True)
    sh.text(652, 585, "Messwert = ½ · U(Pack). Frisch 4,8 V → 2,4 V am ADC (max. 3,3 V).", 12)
    sh.text(652, 603, "Abgegriffen hinter dem Schalter S1, daher fließt im Aus-Zustand kein Strom.", 12)
    # tables
    table(sh, 50, 790, ["Anschluss", "Verbindung", "Bemerkung"],
          [["K1a (Feder −)", "Pack −", "Masse des gesamten Geräts"],
           ["K1b (Platte +)", "W1 → K2a", "Verbindungsdraht 1, außen um das Fach"],
           ["K2b (Platte +)", "W2 → K3a", "Verbindungsdraht 2, außen um das Fach"],
           ["K3b (Platte +)", "Pack +", "über S1 zu MT3608 IN+"],
           ["U3 OUT+", "D1 Anode", "Kathode (Strich) an CYD VIN"],
           ["U3 IN−, OUT−", "GND", "beide Pins liegen auf dem Modul zusammen"]],
          [170, 160, 380], "Verdrahtung Zellfach und Netzteil")
    sh.text(800, 810, "Zahlen", 15, bold=True)
    for i, t in enumerate(["3 × AA frisch: 4,5 … 4,8 V · leer ≈ 3,0 V", "MT3608 arbeitet ab 2 V Eingang",
                           "Ausgang 5,3 V, hinter D1 ≈ 4,95 V an VIN", "Trimmer im Leerlauf (ohne CYD) einstellen"]):
        sh.text(800, 832+i*20, "• "+t, 13)
    return sh

# ================================================================== Blatt 3
def sheet3():
    sh = Sheet(title="Stromlaufplan – Signalpfad im Detail", sheet="3 / 3",
               subtitle="MCP4725-Modul, Schutzwiderstand, BNC (Kanal 1 / Kanal 2)")
    # Modul
    sh.box(250, 110, 440, 400, "MCP4725-Modul (Breakout)", "innen vereinfacht", tsize=15)
    # IC
    sh.box(430, 250, 130, 160, "MCP4725", "", tsize=14)
    sh.pin(430, 290, "L", "SDA", ln=0); sh.pin(430, 330, "L", "SCL", ln=0); sh.pin(430, 380, "L", "A0", ln=0)
    sh.text(503, 244, "VDD", 12, bold=True)
    sh.pin(560, 290, "R", "VOUT", ln=0); sh.text(503, 428, "VSS", 12, bold=True)
    # module header pins (left edge) in logical order
    pins = [("VCC", 170, C3V3), ("SDA", 290, CSDA), ("SCL", 330, CSCL), ("GND", 440, INK)]
    for nm, y, c in pins:
        sh.line([(250, y), (210, y)], color=c, w=2.5)
        sh.rect(200, y-6, 12, 12, fill="#e0b800", sw=1.5)
        sh.text(206, y-12, nm, 14, bold=True, anchor="middle")
    # VCC rail + pull-ups
    sh.line([(250, 170), (460, 170)], color=C3V3, w=2.5)
    sh.line([(495, 170), (495, 250)], color=C3V3, w=2.5)   # to VDD
    sh.line([(460, 170), (495, 170)], color=C3V3, w=2.5); sh.dot(495, 170, color=C3V3)
    sh.res(330, 230, "R5", "10 kΩ", vertical=True); sh.line([(330, 170), (330, 200)], color=C3V3); sh.dot(330, 170, color=C3V3)
    sh.res(380, 230, "R6", "10 kΩ", vertical=True); sh.line([(380, 170), (380, 200)], color=C3V3); sh.dot(380, 170, color=C3V3)
    sh.line([(210, 290), (430, 290)], color=CSDA, w=2.5); sh.line([(330, 260), (330, 290)], color=CSDA); sh.dot(330, 290, color=CSDA)
    sh.line([(210, 330), (430, 330)], color=CSCL, w=2.5); sh.line([(380, 260), (380, 330)], color=CSCL); sh.dot(380, 330, color=CSCL)
    sh.text(262, 150, "Pull-ups", 11, fill=GREY)
    # ADDR jumper
    sh.line([(430, 380), (400, 380)]); sh.line([(400, 380), (400, 440)])
    sh.text(300, 376, "ADDR-Jumper", 12, bold=True)
    sh.line([(400, 440), (250, 440)], color=INK, w=2.5)
    sh.text(440, 438, "", 12)
    sh.line([(495, 410), (495, 440)]); sh.line([(250, 440), (210, 440)], color=INK, w=2.5)
    sh.line([(495, 440), (400, 440)]); sh.dot(400, 440)
    sh.line([(495, 440), (495, 470)]); sh.text(505, 435, "", 12)
    # OUT
    sh.line([(560, 290), (690, 290)], color=COUT, w=2.5)
    sh.rect(690, 284, 12, 12, fill="#e0b800", sw=1.5); sh.text(696, 276, "OUT", 14, bold=True, anchor="middle")
    sh.line([(702, 290), (760, 290)], color=COUT, w=2.5)
    # decoupling cap at header (outside module, between VCC and GND pins)
    sh.line([(150, 170), (150, 380)], color=C3V3, w=2); sh.dot(150, 170, color=C3V3)
    sh.line([(210, 170), (150, 170)], color=C3V3, w=2)
    sh.add(f'<line x1="138" y1="380" x2="162" y2="380" stroke="{INK}" stroke-width="3"/>')
    sh.add(f'<line x1="138" y1="387" x2="162" y2="387" stroke="{INK}" stroke-width="3"/>')
    sh.line([(150, 387), (150, 440), (210, 440)], color=INK, w=2); sh.dot(150, 440)
    sh.text(138, 372, "C3 / C4  100 nF", 12, bold=True, anchor="end")
    sh.text(138, 410, "direkt an VCC/GND-Stiften", 11, fill=GREY, anchor="end")
    # R + BNC chain
    sh.res(820, 290, "R3 / R4", "220 Ω")
    sh.line([(850, 290), (900, 290)], color=COUT, w=2.5)
    sh.bnc(940, 290, "J1 / J2  BNC", "Kanal 1 / 2")
    sh.line([(940, 336), (940, 336)])
    sh.gnd(940, 336)
    sh.text(980, 296, "← Mittelstift (Seele)", 12, fill=GREY)
    sh.text(980, 336, "← Außenleiter (Gehäuse) an GND", 12, fill=GREY)
    # physical pin order note
    sh.text(250, 540, "Lötstifte am Modulrand in dieser Reihenfolge:", 13, bold=True)
    for i, p in enumerate(["OUT", "GND", "SCL", "SDA", "VCC", "GND"]):
        x = 270+i*60
        sh.rect(x-9, 552, 18, 18, fill="#e0b800", sw=1.5); sh.text(x, 590, p, 13, bold=True, anchor="middle")
    sh.text(250, 612, "(am Modul prüfen: Aufdruck maßgeblich)", 11, fill=GREY)
    # Kanalunterschiede
    table(sh, 750, 440, ["", "Kanal 1", "Kanal 2"],
          [["Modul", "U1 (DAC-A)", "U2 (DAC-B)"],
           ["I²C-Adresse", "0x60", "0x61"],
           ["ADDR / A0", "GND (offen lassen)", "VCC (Lötbrücke)"],
           ["Schutz", "R3 220 Ω", "R4 220 Ω"],
           ["Buchse", "J1 BNC", "J2 BNC"],
           ["VCC / SDA / SCL", "gemeinsam", "gemeinsam"]],
          [140, 170, 170], "Unterschiede der beiden Kanäle")
    sh.text(750, 640, "Verdrahtung beider Module parallel am CN1-Stecker des CYD:", 13)
    sh.text(750, 660, "3V3 · IO27 (SCL) · IO22 (SDA) · GND", 13, bold=True)
    sh.text(50, 720, "Hinweise", 15, bold=True)
    for i, n in enumerate(["• Oszilloskop-Eingang 1 MΩ (nicht 50 Ω). Mit 220 Ω Vorwiderstand bleibt der Pegelfehler < 0,03 %.",
                           "• 220 Ω schützen den DAC bei Kurzschluss oder Fehlverdrahtung. Widerstand direkt an der BNC-Lötfahne.",
                           "• Beide BNC-Gehäuse liegen an GND (eine Verbindung genügt, keine Masseschleifen).",
                           "• Leitungen zu den DAC-Modulen kurz halten (I²C mit 1 MHz).",
                           "• I²C-Adressen vor dem Einbau prüfen (Scan): 0x60 und 0x61.",
                           "• BNC-Buchse: Gewinde Ø 10 mm mit zwei Flächen (9,0 mm), Mutter 13 mm."]):
        sh.text(50, 742+i*20, n, 13)
    return sh

if __name__ == "__main__":
    for i, f in enumerate([sheet1, sheet2, sheet3], start=1):
        f().save(os.path.join(HERE, f"stromlaufplan_blatt{i}.svg"))
    print("ok")
