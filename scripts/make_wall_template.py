import os

MM = 72.0 / 25.4  # exact PDF points per mm
PAGE_W = 215.9    # US Letter Portrait width (8.5 in)
PAGE_H = 279.4    # US Letter Portrait height (11.0 in)
Y_OFF = (PAGE_H - 245.7) / 2.0  # 16.85 mm bottom & top margin


class PDFPage:
    def __init__(self, x_origin_mm):
        self.xo = x_origin_mm
        self.yo = Y_OFF
        self.cmds = []

    def px(self, xw): return (self.xo + xw) * MM
    def py(self, yw): return (self.yo + yw) * MM

    def set_color(self, r, g, b, fill=False):
        self.cmds.append(f"{r:.3f} {g:.3f} {b:.3f} {'rg' if fill else 'RG'}")

    def set_width(self, w_mm):
        self.cmds.append(f"{w_mm * MM:.3f} w")

    def set_dash(self, pattern=None):
        if not pattern:
            self.cmds.append("[] 0 d")
        else:
            p = " ".join(f"{v*MM:.2f}" for v in pattern)
            self.cmds.append(f"[{p}] 0 d")

    def line(self, x1, y1, x2, y2):
        self.cmds.append(f"{self.px(x1):.3f} {self.py(y1):.3f} m {self.px(x2):.3f} {self.py(y2):.3f} l S")

    def rect(self, x1, y1, x2, y2, stroke=True, fill=False):
        x, y = self.px(min(x1, x2)), self.py(min(y1, y2))
        w, h = abs(x2 - x1) * MM, abs(y2 - y1) * MM
        op = "B" if (stroke and fill) else ("f" if fill else "S")
        self.cmds.append(f"{x:.3f} {y:.3f} {w:.3f} {h:.3f} re {op}")

    def circle(self, cx, cy, r_mm, stroke=True, fill=False):
        k = 0.5522847498 * r_mm * MM
        x, y, r = self.px(cx), self.py(cy), r_mm * MM
        self.cmds.append(f"{x+r:.3f} {y:.3f} m")
        self.cmds.append(f"{x+r:.3f} {y+k:.3f} {x+k:.3f} {y+r:.3f} {x:.3f} {y+r:.3f} c")
        self.cmds.append(f"{x-k:.3f} {y+r:.3f} {x-r:.3f} {y+k:.3f} {x-r:.3f} {y:.3f} c")
        self.cmds.append(f"{x-r:.3f} {y-k:.3f} {x-k:.3f} {y-r:.3f} {x:.3f} {y-r:.3f} c")
        self.cmds.append(f"{x+k:.3f} {y-r:.3f} {x+r:.3f} {y-k:.3f} {x+r:.3f} {y:.3f} c")
        op = "B" if (stroke and fill) else ("f" if fill else "S")
        self.cmds.append(op)

    def crosshair(self, cx, cy, arm_mm=5.0, r_mm=None):
        self.line(cx - arm_mm, cy, cx + arm_mm, cy)
        self.line(cx, cy - arm_mm, cx, cy + arm_mm)
        if r_mm:
            self.circle(cx, cy, r_mm, stroke=True, fill=False)

    def text(self, x, y, s, size_pt=9, bold=False, align="left", color=(0.1, 0.1, 0.1)):
        esc = s.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        font = "F2" if bold else "F1"
        approx_w = len(s) * size_pt * (0.55 if bold else 0.50)
        tx = self.px(x)
        if align == "center":
            tx -= approx_w / 2.0
        elif align == "right":
            tx -= approx_w
        ty = self.py(y)
        r, g, b = color
        self.cmds.append(f"BT /{font} {size_pt:.1f} Tf {r:.3f} {g:.3f} {b:.3f} rg {tx:.3f} {ty:.3f} Td ({esc}) Tj ET")

    def draw_common(self, sheet_num):
        # Clip cleanly to printable safe area (5.5 mm border)
        self.cmds.append("q")
        cx1, cy1 = 5.5 * MM, 5.5 * MM
        cw, ch = (PAGE_W - 11.0) * MM, (PAGE_H - 11.0) * MM
        self.cmds.append(f"{cx1:.3f} {cy1:.3f} {cw:.3f} {ch:.3f} re W n")

        # 1. Outer Display Footprint (395.4 x 245.7 mm = 15.57" x 9.67")
        self.set_dash(None)
        self.set_color(0.15, 0.15, 0.15)
        self.set_width(0.6)
        self.rect(-197.7, 0.0, 197.7, 245.7)

        # 2. Active 15.6" Touchscreen outline (light gray dashed for eye-level check)
        self.set_dash([3.0, 2.0])
        self.set_color(0.62, 0.62, 0.62)
        self.set_width(0.35)
        self.rect(-172.2, 25.5, 172.2, 220.2)

        # 3. Horizontal Bubble-Level Centerline (Y_wall = 122.85 mm)
        self.set_dash([6.0, 2.0, 1.5, 2.0])
        self.set_color(0.55, 0.55, 0.55)
        self.set_width(0.3)
        self.line(-197.7, 122.85, 197.7, 122.85)

        # 4. CENTER JOIN LINE at X_wall = 0 (magenta dashed + 3 registration crosshairs)
        self.set_dash([4.0, 2.5])
        self.set_color(0.75, 0.0, 0.55)
        self.set_width(0.45)
        self.line(0.0, -8.0, 0.0, 253.0)
        self.set_dash(None)
        for ty in [35.0, 122.85, 215.0]:
            self.crosshair(0.0, ty, arm_mm=5.5, r_mm=3.0)

        # 5. FRENCH CLEAT WALL RAIL (X_wall = -60.0..+116.5, Y_wall = 174.2..211.2; screw slots Y_wall = 182.2)
        self.set_color(0.05, 0.35, 0.78)
        self.set_color(0.90, 0.95, 1.0, fill=True)
        self.set_width(0.55)
        self.set_dash(None)
        self.rect(-55.0, 174.2, 110.0, 199.7, stroke=True, fill=True)
        self.rect(-60.0, 174.2, -55.0, 211.2, stroke=True, fill=True)
        self.rect(110.0, 174.2, 116.5, 211.2, stroke=True, fill=True)

        # 4 elongated wall-screw slots (X_wall = -38, 0, +42, +88; Y_wall = 182.2; 12 x 5.2 mm)
        self.set_color(0.85, 0.1, 0.1)
        self.set_color(1.0, 1.0, 1.0, fill=True)
        self.set_width(0.45)
        for sx in [-38.0, 0.0, 42.0, 88.0]:
            self.rect(sx - 6.0, 182.2 - 2.6, sx + 6.0, 182.2 + 2.6, stroke=True, fill=True)
            self.crosshair(sx, 182.2, arm_mm=4.2)

        # 6. BOTTOM WALL SNAP RECEIVERS (Slotted vertical mount at X_wall = -135.0 & +182.0, Y_wall = 24.2 mm)
        for rx in [-135.0, 182.0]:
            self.set_color(0.05, 0.55, 0.25)
            self.set_color(0.90, 0.98, 0.92, fill=True)
            self.set_width(0.5)
            self.set_dash(None)
            self.rect(rx - 7.6, 3.8, rx + 7.6, 34.7, stroke=True, fill=True)
            # Rear 12.4 x 15.0 mm anchor flange recess
            self.set_dash([1.5, 1.2])
            self.set_color(0.25, 0.6, 0.35)
            self.set_width(0.3)
            self.rect(rx - 6.2, 16.7, rx + 6.2, 31.7, stroke=True, fill=False)
            # Vertical 4.8 x 9.6 mm adjustment slot
            self.set_dash(None)
            self.set_color(0.85, 0.1, 0.1)
            self.set_color(1.0, 1.0, 1.0, fill=True)
            self.set_width(0.45)
            self.rect(rx - 2.4, 19.4, rx + 2.4, 29.0, stroke=True, fill=True)
            self.crosshair(rx, 24.2, arm_mm=6.0)

        # 7. STANDARD 1-GANG OUTLET OPTIONS (Sheet 2, Right Half)
        self.set_color(0.0, 0.45, 0.72)
        self.set_color(0.93, 0.97, 1.0, fill=True)
        self.set_width(0.55)
        self.set_dash(None)
        self.rect(105.0 - 34.75, 111.7 - 58.5, 105.0 + 34.75, 111.7 + 58.5, stroke=True, fill=True)
        self.set_dash([3.0, 2.0])
        self.set_color(0.85, 0.15, 0.1)
        self.set_width(0.5)
        self.rect(105.0 - 28.6, 111.7 - 47.65, 105.0 + 28.6, 111.7 + 47.65, stroke=True, fill=False)
        self.set_dash(None)
        self.crosshair(105.0, 111.7, arm_mm=6.0)

        # Alternative HORIZONTAL Outlet
        self.set_dash([2.0, 2.0])
        self.set_color(0.45, 0.45, 0.45)
        self.set_width(0.35)
        self.rect(111.5 - 58.5, 124.95 - 34.75, 111.5 + 58.5, 124.95 + 34.75, stroke=True, fill=False)

        # 8. KEEP-OUT ZONE on Sheet 1 (Orange Pi + Noctua Fan)
        self.set_dash([3.0, 2.0])
        self.set_color(0.75, 0.45, 0.1)
        self.set_width(0.4)
        self.rect(-135.0, 98.0, -61.0, 224.0, stroke=True, fill=False)

        # 9. TEXT LABELS & CALIBRATION RULERS
        if sheet_num == 1:
            self.text(-190.0, 249.5, "SKYHEARTH 15.6\" WALL TEMPLATE (1:1 SCALE)  --  SHEET 1 OF 2 (LEFT HALF)", size_pt=9.0, bold=True)
            self.text(-190.0, 238.0, "PRINT AT 100% / ACTUAL SIZE (DO NOT SCALE TO FIT!)", size_pt=8.0, bold=True, color=(0.8, 0.1, 0.1))
            self.text(-190.0, 231.5, "Align Sheet 2 along purple center line matching all 3 crosshairs & tape flat.", size_pt=7.2, color=(0.45, 0.0, 0.35))

            self.text(-98.0, 168.0, "KEEP WALL CLEAR", size_pt=8.5, bold=True, align="center", color=(0.7, 0.38, 0.05))
            self.text(-98.0, 160.5, "(Orange Pi + Noctua Fan Zone)", size_pt=7.5, align="center", color=(0.55, 0.35, 0.1))

            self.text(-135.0, 42.5, "LEFT SNAP RECEIVER", size_pt=7.5, bold=True, align="center", color=(0.05, 0.45, 0.2))
            self.text(-135.0, 37.0, "Slotted Drywall Anchor (+/-2.4mm)", size_pt=6.8, align="center", color=(0.8, 0.1, 0.1))
            self.text(-135.0, -5.5, "X = -5.31\" (-135mm) | Y = 0.95\" up", size_pt=6.8, align="center", color=(0.3, 0.3, 0.3))

            self.text(-32.0, 203.0, "FRENCH CLEAT (LEFT)", size_pt=7.0, bold=True, align="center", color=(0.05, 0.35, 0.78))
            self.text(-188.0, 125.0, "LEVEL LINE (Display Center)", size_pt=7.0, color=(0.45, 0.45, 0.45))

            # 100mm & 4.00" Calibration Rulers
            rx0, ry0 = -165.0, 74.0
            self.set_dash(None)
            self.set_color(0.1, 0.1, 0.1)
            self.set_width(0.45)
            self.line(rx0, ry0, rx0 + 100.0, ry0)
            for mm_t in range(0, 101, 10):
                h_t = 4.5 if mm_t % 50 == 0 else 2.5
                self.line(rx0 + mm_t, ry0, rx0 + mm_t, ry0 + h_t)
            self.text(rx0 + 50.0, ry0 + 7.5, "SCALE CHECK: MUST MEASURE EXACTLY 100 mm", size_pt=7.2, bold=True, align="center")
            ry1 = ry0 - 12.0
            self.line(rx0, ry1, rx0 + 101.6, ry1)
            for inch_t in range(5):
                self.line(rx0 + inch_t * 25.4, ry1, rx0 + inch_t * 25.4, ry1 + 3.5)
            self.text(rx0 + 50.8, ry1 - 4.8, "IMPERIAL CHECK: MUST MEASURE EXACTLY 4.00 INCHES (0 to 4\")", size_pt=7.0, align="center", color=(0.3, 0.3, 0.3))
        else:
            self.text(10.0, 249.5, "SKYHEARTH 15.6\" WALL TEMPLATE (1:1)  --  SHEET 2 OF 2 (RIGHT HALF)", size_pt=9.0, bold=True)
            self.text(10.0, 238.0, "TRIM LEFT EDGE ON PURPLE LINE & ALIGN 3 CROSSHAIRS WITH SHEET 1", size_pt=7.2, bold=True, color=(0.65, 0.0, 0.48))

            self.text(56.0, 203.0, "FRENCH CLEAT WALL (MOUNT LEVEL -- 4 SLOTS)", size_pt=7.2, bold=True, align="center", color=(0.05, 0.35, 0.78))
            self.text(56.0, 193.5, "Anchor at least 2-3 slots (catch a stud if present!)", size_pt=6.8, align="center", color=(0.15, 0.35, 0.65))

            self.text(105.0, 152.5, "VERTICAL OUTLET (REC.)", size_pt=7.2, bold=True, align="center", color=(0.0, 0.38, 0.68))
            self.text(105.0, 146.5, "Blue = 69.5x117mm Plate", size_pt=6.5, align="center", color=(0.2, 0.4, 0.6))
            self.text(105.0, 141.0, "Red Dashed = 1-Gang Box", size_pt=6.5, align="center", color=(0.8, 0.12, 0.1))
            self.text(105.0, 102.0, "Plug Adapter into", size_pt=7.0, bold=True, align="center", color=(0.1, 0.1, 0.1))
            self.text(105.0, 96.0, "TOP receptacle!", size_pt=7.0, bold=True, align="center", color=(0.1, 0.1, 0.1))
            self.text(105.0, 82.0, "Safe X: 3.5\" to 5.5\" right", size_pt=6.4, align="center", color=(0.35, 0.35, 0.35))
            self.text(105.0, 76.5, "(Trace actual box to cut)", size_pt=6.4, align="center", color=(0.35, 0.35, 0.35))
            self.text(111.5, 162.5, "Gray dashed = Alt Horizontal Outlet (ports LEFT)", size_pt=6.3, align="center", color=(0.45, 0.45, 0.45))

            self.text(146.0, 42.5, "RIGHT SNAP RECEIVER", size_pt=7.0, bold=True, align="center", color=(0.05, 0.45, 0.2))
            self.text(146.0, 37.0, "Slotted Drywall Anchor (+/-2.4mm)", size_pt=6.4, align="center", color=(0.8, 0.1, 0.1))
            self.text(152.0, -5.5, "X = +7.17\" (+182mm) | Y = 0.95\" up", size_pt=6.8, align="center", color=(0.3, 0.3, 0.3))

            rx0, ry0 = 14.0, 26.0
            self.set_dash(None)
            self.set_color(0.1, 0.1, 0.1)
            self.set_width(0.45)
            self.line(rx0, ry0, rx0 + 50.8, ry0)
            for inch_t in range(3):
                self.line(rx0 + inch_t * 25.4, ry0, rx0 + inch_t * 25.4, ry0 + 3.5)
            self.text(rx0 + 25.4, ry0 + 5.5, "2.00\" (50.8mm) Check", size_pt=6.8, bold=True, align="center")

        self.text(-190.0 if sheet_num == 1 else 10.0, -11.0,
                  "Outer Black = Final Frame (15.57\" x 9.67\")  |  Inner Gray Dashed = 15.6\" Active Touchscreen",
                  size_pt=6.8, color=(0.35, 0.35, 0.35))

        self.cmds.append("Q")
        return "\n".join(self.cmds)


def build_pdf(out_path):
    p1 = PDFPage(x_origin_mm=204.0)
    s1 = p1.draw_common(1)
    p2 = PDFPage(x_origin_mm=11.9)
    s2 = p2.draw_common(2)

    pw_pt, ph_pt = PAGE_W * MM, PAGE_H * MM
    b1, b2 = s1.encode("latin-1"), s2.encode("latin-1")
    objs = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Kids [5 0 R 7 0 R] /Count 2 >>",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>",
        f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {pw_pt:.3f} {ph_pt:.3f}] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents 6 0 R >>",
        f"<< /Length {len(b1)} >>\nstream\n{s1}\nendstream",
        f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {pw_pt:.3f} {ph_pt:.3f}] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents 8 0 R >>",
        f"<< /Length {len(b2)} >>\nstream\n{s2}\nendstream",
    ]

    with open(out_path, "wb") as f:
        f.write(b"%PDF-1.4\n")
        offsets = [0]
        for idx, body in enumerate(objs, 1):
            offsets.append(f.tell())
            f.write(f"{idx} 0 obj\n{body}\nendobj\n".encode("latin-1"))
        xref_pos = f.tell()
        f.write(f"xref\n0 {len(objs)+1}\n0000000000 65535 f \n".encode("latin-1"))
        for off in offsets[1:]:
            f.write(f"{off:010d} 00000 n \n".encode("latin-1"))
        f.write(f"trailer\n<< /Size {len(objs)+1} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode("latin-1"))


if __name__ == "__main__":
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = os.path.join(root_dir, "SkyHearth_Wall_Mounting_Template_1to1.pdf")
    build_pdf(out)
    print("Generated:", out, os.path.getsize(out), "bytes")
