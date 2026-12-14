"""Минимальный набор элементов нотации UML 2.5 поверх cairo (векторный PDF и PNG)."""
import math
from pathlib import Path

import cairo

FONT = "Liberation Serif"
LW = 3.0
BODY, NAME, LINE = 32, 40, 42


class Diagram:
    def __init__(self, width, height):
        self.w, self.h = width, height
        self.ops = []
        self._m = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 1, 1))

    # ---------- примитивы ----------
    def _font(self, c, size, bold):
        c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL,
                           cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        c.set_font_size(size)

    def width(self, s, size=BODY, bold=False):
        self._font(self._m, size, bold)
        return self._m.text_extents(s).x_advance

    def text(self, x, y, s, size=BODY, bold=False, anchor="l"):
        """y — базовая линия."""
        def op(c):
            self._font(c, size, bold)
            adv = c.text_extents(s).x_advance
            dx = {"l": 0, "c": adv / 2, "r": adv}[anchor]
            c.move_to(x - dx, y)
            c.show_text(s)
        self.ops.append(op)

    def path(self, pts, dashed=False, close=False, fill=None):
        def op(c):
            c.set_line_width(LW)
            c.set_dash([14, 9] if dashed else [])
            c.move_to(*pts[0])
            for p in pts[1:]:
                c.line_to(*p)
            if close:
                c.close_path()
            if fill is not None:
                c.set_source_rgb(fill, fill, fill)
                c.fill_preserve()
                c.set_source_rgb(0, 0, 0)
            c.stroke()
            c.set_dash([])
        self.ops.append(op)

    def rect(self, x, y, w, h):
        self.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], close=True, fill=1)

    # ---------- связи ----------
    @staticmethod
    def _unit(a, b):
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        return (b[0] - a[0]) / d, (b[1] - a[1]) / d

    def arrow(self, tip, ux, uy):
        for s in (1, -1):
            self.path([(tip[0] - 30 * ux - s * 15 * uy, tip[1] - 30 * uy + s * 15 * ux), tip])

    def triangle(self, tip, ux, uy):
        bx, by = tip[0] - 32 * ux, tip[1] - 32 * uy
        self.path([tip, (bx - 19 * uy, by + 19 * ux), (bx + 19 * uy, by - 19 * ux)], close=True, fill=1)

    def diamond(self, at, ux, uy, filled=True):
        mx, my = at[0] + 22 * ux, at[1] + 22 * uy
        self.path([at, (mx - 14 * uy, my + 14 * ux), (at[0] + 44 * ux, at[1] + 44 * uy),
                   (mx + 14 * uy, my - 14 * ux)], close=True, fill=0 if filled else 1)

    def assoc(self, pts, dashed=False):
        self.path(pts, dashed)
        self.arrow(pts[-1], *self._unit(pts[-2], pts[-1]))

    def depend(self, pts):
        self.assoc(pts, True)

    def realize(self, pts):
        u = self._unit(pts[-2], pts[-1])
        end = (pts[-1][0] - 30 * u[0], pts[-1][1] - 30 * u[1])
        self.path(pts[:-1] + [end], True)
        self.triangle(pts[-1], *u)

    def general(self, pts):
        u = self._unit(pts[-2], pts[-1])
        end = (pts[-1][0] - 30 * u[0], pts[-1][1] - 30 * u[1])
        self.path(pts[:-1] + [end])
        self.triangle(pts[-1], *u)

    def compose(self, pts):
        """Ромб композиции — у первой точки (у целого)."""
        self.path(pts)
        self.diamond(pts[0], *self._unit(pts[0], pts[1]))

    # ---------- элементы ----------
    def klass(self, x, y, w, name, attrs=(), ops=(), stereo=None, h=None):
        """Классификатор с тремя секциями. Возвращает (x, y, w, h)."""
        for s in list(attrs) + list(ops):
            need = self.width(s) + 40
            assert need <= w, f"{name}: '{s}' шире блока ({need:.0f} > {w})"
        head = 108 if stereo else 78
        ah = len(attrs) * LINE + 22 if attrs else 28
        oh = len(ops) * LINE + 22 if ops else 28
        h = max(h or 0, head + ah + oh)
        self.rect(x, y, w, h)
        if stereo:
            self.text(x + w / 2, y + 40, f"«{stereo}»", BODY, anchor="c")
            self.text(x + w / 2, y + 86, name, NAME, True, "c")
        else:
            self.text(x + w / 2, y + 53, name, NAME, True, "c")
        self.path([(x, y + head), (x + w, y + head)])
        self.path([(x, y + head + ah), (x + w, y + head + ah)])
        for i, s in enumerate(attrs):
            self.text(x + 22, y + head + 40 + i * LINE, s)
        for i, s in enumerate(ops):
            self.text(x + 22, y + head + ah + 40 + i * LINE, s)
        return x, y, w, h

    def comp_icon(self, x, y):
        self.rect(x, y, 40, 50)
        self.rect(x - 11, y + 10, 22, 11)
        self.rect(x - 11, y + 29, 22, 11)

    def component(self, x, y, w, h, name):
        self.rect(x, y, w, h)
        self.comp_icon(x + w - 62, y + 24)
        self.text(x + w / 2, y + h / 2 - 8, "«component»", 36, anchor="c")
        self.text(x + w / 2, y + h / 2 + 40, name, 42, True, "c")

    def port(self, x, y):
        self.rect(x - 9, y - 9, 18, 18)

    def lollipop(self, x, y, towards):
        """Шар в (x, y); дуга-гнездо обращена к стороне towards (l, r, u, d) — к потребителю."""
        mid = {"r": 0, "d": math.pi / 2, "l": math.pi, "u": -math.pi / 2}[towards]

        def op(c):
            c.set_line_width(LW)
            c.new_path()
            c.arc(x, y, 27, mid - math.pi / 2, mid + math.pi / 2)
            c.close_path()
            c.set_source_rgb(1, 1, 1)
            c.fill()
            c.new_path()
            c.arc(x, y, 17, 0, 2 * math.pi)
            c.fill_preserve()
            c.set_source_rgb(0, 0, 0)
            c.stroke()
            c.arc(x, y, 27, mid - math.pi / 2, mid + math.pi / 2)
            c.stroke()
        self.ops.append(op)

    def node3d(self, x, y, w, h, d=30):
        self.path([(x, y), (x + d, y - d), (x + w + d, y - d), (x + w, y)], close=True, fill=1)
        self.path([(x + w, y), (x + w + d, y - d), (x + w + d, y + h - d), (x + w, y + h)], close=True, fill=1)
        self.rect(x, y, w, h)

    def cylinder(self, x, y, w, h, ry=34):
        def op(c):
            c.set_line_width(LW)

            def ellipse(cy, a, b):
                c.save()
                c.translate(x + w / 2, cy)
                c.scale(w / 2, ry)
                c.arc(0, 0, 1, a, b)
                c.restore()
            c.new_path()
            ellipse(y + ry, math.pi, 2 * math.pi)
            ellipse(y + h - ry, 0, math.pi)
            c.close_path()
            c.set_source_rgb(1, 1, 1)
            c.fill_preserve()
            c.set_source_rgb(0, 0, 0)
            c.stroke()
            ellipse(y + ry, 0, math.pi)
            c.stroke()
        self.ops.append(op)

    # ---------- вывод ----------
    def _paint(self, surface, scale):
        c = cairo.Context(surface)
        c.set_source_rgb(1, 1, 1)
        c.paint()
        c.scale(scale, scale)
        c.set_source_rgb(0, 0, 0)
        for op in self.ops:
            op(c)

    def save(self, png: Path, pdf: Path):
        png.parent.mkdir(parents=True, exist_ok=True)
        pdf.parent.mkdir(parents=True, exist_ok=True)
        k = 840 / self.w
        s = cairo.PDFSurface(str(pdf), 840, self.h * k)
        self._paint(s, k)
        s.finish()
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.w, self.h)
        self._paint(s, 1)
        s.write_to_png(str(png))
