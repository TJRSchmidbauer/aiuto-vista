"""Tiny SVG helper for the Aiuto-Vista CYD schematics (stdlib only)."""
FONT = "DejaVu Sans, Arial, sans-serif"
INK = "#1d2327"

class Sheet:
    def __init__(self, w=1600, h=1131, title="", sheet="1/1", subtitle=""):
        self.w, self.h = w, h
        self.o = []
        self.frame(title, sheet, subtitle)

    def add(self, s): self.o.append(s)

    def frame(self, title, sheet, subtitle):
        w, h = self.w, self.h
        self.add(f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fff"/>')
        self.add(f'<rect x="20" y="20" width="{w-40}" height="{h-40}" fill="none" stroke="{INK}" stroke-width="2"/>')
        x0, y0 = w-560, h-130
        self.add(f'<rect x="{x0}" y="{y0}" width="540" height="110" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        self.add(f'<line x1="{x0}" y1="{y0+44}" x2="{w-20}" y2="{y0+44}" stroke="{INK}" stroke-width="1"/>')
        self.add(f'<line x1="{x0+400}" y1="{y0+44}" x2="{x0+400}" y2="{h-20}" stroke="{INK}" stroke-width="1"/>')
        self.text(x0+12, y0+30, title, 20, bold=True)
        self.text(x0+12, y0+68, subtitle, 13)
        self.text(x0+12, y0+90, "Aiuto-Vista · CYD ESP32-2432S028 · Gehäuse v0.6", 12, fill="#5d676f")
        self.text(x0+412, y0+68, f"Blatt {sheet}", 16, bold=True)
        self.text(x0+412, y0+90, "Entwurf", 11, fill="#b3261e")

    # ---- primitives ----
    def text(self, x, y, s, size=14, bold=False, anchor="start", fill=INK, rot=0, italic=False):
        s = s.replace("&", "&amp;").replace("<", "&lt;")
        t = f' transform="rotate({rot} {x} {y})"' if rot else ""
        self.add(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
                 f'font-weight="{"700" if bold else "400"}" font-style="{"italic" if italic else "normal"}" '
                 f'text-anchor="{anchor}" fill="{fill}"{t}>{s}</text>')

    def line(self, pts, color=INK, w=2, dash=None, join=True):
        d = " ".join(f"{x},{y}" for x, y in pts)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{da}/>')

    def dot(self, x, y, r=4.5, color=INK):
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    def rect(self, x, y, w, h, fill="#fff", stroke=INK, sw=2, rx=0, dash=None):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{da}/>')

    def circle(self, x, y, r, fill="none", stroke=INK, sw=2):
        self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    # ---- schematic symbols ----
    def gnd(self, x, y):
        self.line([(x, y), (x, y+10)])
        self.line([(x-14, y+10), (x+14, y+10)]); self.line([(x-9, y+16), (x+9, y+16)]); self.line([(x-4, y+22), (x+4, y+22)])

    def res(self, x, y, label, value, vertical=False):
        """Resistor IEC. (x,y)=centre. Terminals at +-30."""
        if vertical:
            self.line([(x, y-30), (x, y-14)]); self.line([(x, y+14), (x, y+30)])
            self.rect(x-7, y-14, 14, 28)
            self.text(x+14, y-2, label, 14, bold=True); self.text(x+14, y+15, value, 13)
        else:
            self.line([(x-30, y), (x-14, y)]); self.line([(x+14, y), (x+30, y)])
            self.rect(x-14, y-7, 28, 14)
            self.text(x, y-14, label, 14, bold=True, anchor="middle"); self.text(x, y+26, value, 13, anchor="middle")

    def cap(self, x, y, label, value, vertical=True):
        if vertical:
            self.line([(x, y-30), (x, y-4)]); self.line([(x, y+4), (x, y+30)])
            self.line([(x-12, y-4), (x+12, y-4)], w=3); self.line([(x-12, y+4), (x+12, y+4)], w=3)
            self.text(x+16, y-2, label, 14, bold=True); self.text(x+16, y+15, value, 13)

    def cell(self, x, y, label, note=""):
        """Vertical cell: + on top (long line), - at bottom (short). Terminals at y-30 / y+30."""
        self.line([(x, y-30), (x, y-6)]); self.line([(x, y+6), (x, y+30)])
        self.line([(x-18, y-6), (x+18, y-6)], w=3); self.line([(x-9, y+6), (x+9, y+6)], w=5)
        self.text(x+26, y-2, label, 14, bold=True); self.text(x+26, y+15, note, 12, fill="#5d676f")
        self.text(x-30, y-9, "+", 14, bold=True, anchor="end"); self.text(x-30, y+16, "−", 14, bold=True, anchor="end")

    def switch(self, x, y, label, note=""):
        """SPST in a horizontal line, terminals x-40 / x+40 at y."""
        self.line([(x-40, y), (x-18, y)]); self.line([(x+18, y), (x+40, y)])
        self.line([(x-18, y), (x+14, y-18)])
        self.circle(x-18, y, 3.5, fill="#fff"); self.circle(x+18, y, 3.5, fill="#fff")
        self.text(x, y-30, label, 14, bold=True, anchor="middle"); self.text(x, y+30, note, 12, anchor="middle", fill="#5d676f")

    def diode(self, x, y, label, note=""):
        """Horizontal diode, anode left, cathode right. Terminals x-30 / x+30."""
        self.line([(x-30, y), (x-10, y)]); self.line([(x+10, y), (x+30, y)])
        self.add(f'<polygon points="{x-10},{y-12} {x-10},{y+12} {x+10},{y}" fill="{INK}"/>')
        self.line([(x+10, y-12), (x+10, y+12)], w=3)
        self.text(x, y-20, label, 14, bold=True, anchor="middle"); self.text(x, y+32, note, 12, anchor="middle", fill="#5d676f")

    def bnc(self, x, y, label, note=""):
        """BNC panel jack symbol. Centre-pin terminal on the left (x-40,y), shell terminal at the bottom (x,y+46)."""
        self.circle(x, y, 18, sw=2.5); self.circle(x, y, 9, sw=2); self.dot(x, y, 3.5)
        self.line([(x-40, y), (x-18, y)])
        self.line([(x, y+18), (x, y+46)])
        self.text(x, y-30, label, 15, bold=True, anchor="middle"); self.text(x, y-46, note, 12, anchor="middle", fill="#5d676f")

    def box(self, x, y, w, h, title, sub="", fill="#f6f5f1", stroke=INK, dash=None, tsize=16):
        self.rect(x, y, w, h, fill=fill, stroke=stroke, sw=2.5, rx=4, dash=dash)
        self.text(x+w/2, y+22, title, tsize, bold=True, anchor="middle")
        if sub: self.text(x+w/2, y+40, sub, 12, anchor="middle", fill="#5d676f")

    def pin(self, x, y, side, name, num="", inside="", color=INK, ln=26, size=13):
        """Pin stub on a box edge at (x,y). side 'L' pin sticks out to the left, 'R' right."""
        sgn = -1 if side == "L" else 1
        x2 = x + sgn*ln
        self.line([(x, y), (x2, y)], color=color)
        self.text(x - sgn*8, y+5, name, size, bold=True, anchor=("start" if side == "L" else "end"))
        if num: self.text((x+x2)/2, y-6, num, 11, anchor="middle", fill="#5d676f")
        return (x2, y)

    def net(self, x, y, name, side="R", color=INK):
        sgn = 1 if side == "R" else -1
        self.text(x+sgn*6, y-6, name, 13, bold=True, anchor=("start" if side == "R" else "end"), fill=color)

    def save(self, path):
        body = "\n".join(self.o)
        open(path, "w", encoding="utf-8").write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}">\n{body}\n</svg>\n')
