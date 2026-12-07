"""Design system and slide builders for the Agentic AI decks (Modules 5 and 6).

A dark editorial look: bold Arial headlines, one electric accent, large numbers, and a chapter
tracker on every slide. Code shown on slides is read from the runnable files in each module's
examples folder, and output boxes from the captured/ folder.
"""
import json
import os
import tempfile
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[3]  # the repository root
# Speaker notes are for the lecturer. The decks in the repository carry none; with
# AGENTIC_INSTRUCTOR=1 the builder writes copies with notes into the git-ignored instructor/ folder.
INSTRUCTOR = os.environ.get("AGENTIC_INSTRUCTOR") == "1"
_NOTES_FILE = ROOT / "instructor" / "speaker-notes.json"  # lecturer's notes per slide title, kept out of git
NOTES = json.loads(_NOTES_FILE.read_text()) if INSTRUCTOR and _NOTES_FILE.exists() else {}


def _rgb(hex_):
    return RGBColor.from_string(hex_)


# ---------------------------------------------------------------- tokens
BG = _rgb("0E1320")        # page
PANEL = _rgb("19213A")     # cards and panels
PANEL2 = _rgb("222C4A")    # raised panel, table header
LINE = _rgb("33405F")      # hairlines
TEXT = _rgb("EEF1F7")      # body
MUTED = _rgb("9BA7C0")     # secondary text
ACCENT = _rgb("5B8CFF")    # electric blue
HOT = _rgb("FF7A59")       # coral: warnings, contrast
SUN = _rgb("FFD166")       # yellow: highlights, callouts
MINT = _rgb("5ED6A8")      # green: positives, comments in code
CODE_BG = _rgb("080B14")
WHITE = _rgb("FFFFFF")
HEAD, SANS, MONO = "Arial", "Arial", "Courier New"  # headlines and body in Arial; code stays monospaced
ORG = {"Anthropic": _rgb("D97757"), "OpenAI": _rgb("9BA7C0"), "Google": _rgb("5B8CFF"),
       "AWS": _rgb("FFB347"), "Microsoft": _rgb("5ED6A8")}

SLIDE_W, SLIDE_H = Inches(13.333), Inches(7.5)
MARGIN = Inches(0.65)
CONTENT_W = Inches(12.03)
TOP = Inches(2.05)          # where content starts under the header
BOTTOM = Inches(6.85)


# ---------------------------------------------------------------- primitives
def _fill(shape, color, line=None):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        shape.line.width = Pt(1)
    shape.shadow.inherit = False


def _rect(slide, x, y, w, h, color, line=None, rounded=False):
    kind = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(kind, int(x), int(y), int(w), int(h))
    if rounded:
        shp.adjustments[0] = 0.06
    _fill(shp, color, line)
    return shp


def _box(slide, x, y, w, h, wrap=True, anchor=None):
    box = slide.shapes.add_textbox(int(x), int(y), int(w), int(h))
    tf = box.text_frame
    tf.word_wrap = wrap
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    if anchor:
        tf.vertical_anchor = anchor
    return box


def _para(tf, text, size, color=TEXT, bold=False, first=False, align=PP_ALIGN.LEFT, after=6,
          font=SANS, italic=False, spacing=None, heading=False):
    p = tf.paragraphs[0] if first else tf.add_paragraph()
    p.alignment = align
    p.space_after = Pt(after)
    if spacing:
        p.line_spacing = spacing
    pPr = p._p.get_or_add_pPr()
    pPr.append(pPr.makeelement(qn("a:buNone"), {}))
    run = p.add_run()
    run.text = text
    f = run.font
    kw_head = heading and size >= 14  # headlines are set bold
    f.name, f.size, f.bold, f.italic = font, Pt(size), bold or kw_head, italic
    f.color.rgb = color
    return p


def _text(slide, x, y, w, h, text, size, color=TEXT, **kw):
    anchor = kw.pop("anchor", None)
    box = _box(slide, x, y, w, h, anchor=anchor)
    _para(box.text_frame, text, size, color, first=True, **kw)
    return box


def _bullets(slide, x, y, w, h, lines, size=14, color=TEXT, mark=ACCENT, after=8):
    """Lines with a small square marker; (text, [subs]) tuples add muted sub-lines."""
    box = _box(slide, x, y, w, h)
    tf = box.text_frame
    first = True
    for item in lines:
        text, subs = item if isinstance(item, tuple) else (item, [])
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(after)
        pPr = p._p.get_or_add_pPr()
        pPr.set("indent", "-228600")
        pPr.set("marL", "228600")
        clr = pPr.makeelement(qn("a:buClr"), {})
        clr.append(pPr.makeelement(qn("a:srgbClr"), {"val": str(mark)}))
        pPr.append(clr)
        pPr.append(pPr.makeelement(qn("a:buFont"), {"typeface": "Arial"}))
        pPr.append(pPr.makeelement(qn("a:buChar"), {"char": "■"}))
        run = p.add_run()
        run.text = text
        run.font.name, run.font.size = SANS, Pt(size)
        run.font.color.rgb = color
        for sub in subs:
            sp = tf.add_paragraph()
            sp.space_after = Pt(after - 2)
            spr = sp._p.get_or_add_pPr()
            spr.set("marL", "228600")
            spr.append(spr.makeelement(qn("a:buNone"), {}))
            r = sp.add_run()
            r.text = sub
            r.font.name, r.font.size = SANS, Pt(size - 2)
            r.font.color.rgb = MUTED
    return box


def _split_comment(row):
    """Split a line of code into (code, comment) at the first '#' that starts a comment."""
    if row.lstrip().startswith("#"):
        return "", row
    quote = None
    for i, ch in enumerate(row):
        if ch in "\"'":
            quote = None if quote == ch else (quote or ch)
        elif ch == "#" and quote is None and i > 0 and row[i - 1] == " ":
            return row[:i], row[i:]
    return row, ""


def _mono(slide, x, y, w, h, rows, size, color=TEXT, comments=True):
    box = _box(slide, x, y, w, h, wrap=False)
    tf = box.text_frame
    first = True
    for row in rows:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(0)
        pPr = p._p.get_or_add_pPr()
        pPr.append(pPr.makeelement(qn("a:buNone"), {}))
        code, comment = _split_comment(row) if comments else (row, "")
        for chunk, col in ((code, color), (comment, MINT)):
            if chunk:
                r = p.add_run()
                r.text = chunk
                r.font.name, r.font.size = MONO, Pt(size)
                r.font.color.rgb = col
        if not row:
            r = p.add_run()
            r.text = " "
            r.font.name, r.font.size = MONO, Pt(size)
    return box


class Deck:
    """One class deck. Chapters come from agenda(); every slide shows where we are."""

    def __init__(self, module_dir, course, footer):
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = SLIDE_W, SLIDE_H
        self.dir = ROOT / module_dir
        self.course = course
        self.footer = footer
        self.chapters = []
        self.current = 0          # chapter number, 0 before the first chapter
        self._tmp = Path(tempfile.mkdtemp())

    # ---- chrome ------------------------------------------------------------
    def _slide(self):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        _rect(s, 0, 0, SLIDE_W, SLIDE_H, BG)
        return s

    def _say(self, slide, text):
        if INSTRUCTOR:
            title = next((sh.text_frame.text for sh in slide.shapes if sh.has_text_frame and sh.text_frame.text in NOTES), None)
            text = " ".join(t for t in (text, NOTES.get(title)) if t)
            if text:
                slide.notes_slide.notes_text_frame.text = text
        return slide

    def _header(self, s, kicker, title):
        """Chapter tracker, kicker, serif action title. Returns the y where content starts."""
        x = MARGIN
        for i, (name, _desc, _mins) in enumerate(self.chapters, 1):
            on = i == self.current
            label = f"{i:02d}  {name.upper()}"
            w = Inches(0.24 + 0.092 * len(label))
            _text(s, x, Inches(0.36), w, Inches(0.25), label, 8.5, TEXT if on else LINE, bold=on)
            if on:
                _rect(s, x, Inches(0.61), w - Inches(0.2), Inches(0.035), ACCENT)
            x += w
        _text(s, SLIDE_W - MARGIN - Inches(4), Inches(0.36), Inches(4), Inches(0.25), self.footer.upper(), 8.5, MUTED,
              align=PP_ALIGN.RIGHT)
        if kicker:
            _text(s, MARGIN, Inches(0.86), CONTENT_W, Inches(0.28), kicker.upper(), 10.5, ACCENT, bold=True)
        size = 28 if len(title) <= 56 else 24 if len(title) <= 70 else 21
        _text(s, MARGIN, Inches(1.12), CONTENT_W, Inches(0.8), title, size, WHITE, heading=True)
        return TOP

    def _note(self, s, text, y=None):
        """A callout strip at the bottom of the content area."""
        y = Inches(6.28) if y is None else y
        _rect(s, MARGIN, y, Inches(0.06), Inches(0.46), SUN)
        _text(s, MARGIN + Inches(0.2), y, CONTENT_W - Inches(0.2), Inches(0.46), text, 12.5, SUN, anchor=MSO_ANCHOR.MIDDLE)

    def save(self, name):
        for idx, slide in enumerate(self.prs.slides, start=1):
            if idx == 1:
                continue
            _text(slide, MARGIN, Inches(7.08), Inches(8), Inches(0.25), self.course, 8.5, LINE)
            _text(slide, SLIDE_W - MARGIN - Inches(1), Inches(7.08), Inches(1), Inches(0.25), f"{idx:02d}", 8.5, MUTED,
                  align=PP_ALIGN.RIGHT)
        cp = self.prs.core_properties
        cp.author = cp.last_modified_by = self.course
        cp.title, cp.comments = self.footer, ""
        path = (ROOT / "instructor" / "slides-with-notes" if INSTRUCTOR else self.dir / "slides") / name
        path.parent.mkdir(parents=True, exist_ok=True)
        self.prs.save(str(path))
        return path

    # ---- files -------------------------------------------------------------
    def read(self, rel):
        return (self.dir / rel).read_text().rstrip("\n")

    def out(self, name, max_lines=14, width=52, skip=0):
        width = min(width, 52)
        lines = [row for row in (self.dir / "captured" / name).read_text().rstrip("\n").splitlines()[skip:] if row.strip()]
        cut = [(row if len(row) <= width else row[: width - 3] + "...") for row in lines[:max_lines]]
        if len(lines) > max_lines:
            cut.append("...")
        return "\n".join(cut)

    # ---- opening and closing -----------------------------------------------
    def title(self, kicker, title, subtitle):
        s = self._slide()
        _rect(s, 0, 0, Inches(0.22), SLIDE_H, ACCENT)
        number = kicker.split("Class ")[-1].split(" ")[0] if "Class " in kicker else ""
        _text(s, Inches(8.6), Inches(0.5), Inches(4.3), Inches(4.6), number.zfill(2), 240, PANEL2, bold=True, heading=True,
              align=PP_ALIGN.RIGHT)
        _text(s, Inches(1.0), Inches(1.55), Inches(9), Inches(0.35), kicker.upper(), 13, ACCENT, bold=True)
        _text(s, Inches(1.0), Inches(2.05), Inches(9.6), Inches(2.4), title, 50 if len(title) <= 30 else 42, WHITE, heading=True,
              spacing=0.95)
        _rect(s, Inches(1.0), Inches(4.75), Inches(1.2), Inches(0.05), SUN)
        _text(s, Inches(1.0), Inches(4.95), Inches(8.6), Inches(1.2), subtitle, 17, MUTED)
        _text(s, Inches(1.0), Inches(6.7), Inches(9), Inches(0.3), self.course.upper(), 10, MUTED, bold=True)
        return s

    def agenda(self, chapters):
        """chapters: [(name, one-line description, minutes)]. Registers them for the tracker."""
        self.chapters = list(chapters)
        s = self._slide()
        self._header(s, "Agenda", "Four parts, about ninety minutes")
        row_h = Inches(1.02)
        for i, (name, desc, mins) in enumerate(self.chapters):
            y = TOP + Inches(0.1) + i * (row_h + Inches(0.1))
            _rect(s, MARGIN, y, CONTENT_W, row_h, PANEL)
            _rect(s, MARGIN, y, Inches(0.08), row_h, (ACCENT, MINT, SUN, HOT)[i % 4])
            _text(s, MARGIN + Inches(0.35), y, Inches(1.3), row_h, f"{i + 1:02d}", 40, WHITE, heading=True, anchor=MSO_ANCHOR.MIDDLE)
            _text(s, MARGIN + Inches(1.7), y + Inches(0.16), Inches(8.2), Inches(0.4), name, 19, WHITE, bold=True)
            _text(s, MARGIN + Inches(1.7), y + Inches(0.55), Inches(8.4), Inches(0.4), desc, 13, MUTED)
            _text(s, MARGIN + CONTENT_W - Inches(2.0), y, Inches(1.75), row_h, f"{mins} min", 15, MUTED, align=PP_ALIGN.RIGHT,
                  anchor=MSO_ANCHOR.MIDDLE)
        return s

    def section(self, number, title, subtitle=""):
        """Chapter divider: giant number, the chapter's question, and the agenda with this chapter lit."""
        self.current = int(number)
        s = self._slide()
        color = (ACCENT, MINT, SUN, HOT)[(self.current - 1) % 4]
        _rect(s, 0, 0, Inches(0.22), SLIDE_H, color)
        _text(s, Inches(0.95), Inches(0.9), Inches(5), Inches(2.6), f"{self.current:02d}", 150, color, bold=True, heading=True)
        _text(s, Inches(1.0), Inches(3.75), Inches(7.6), Inches(1.6), title, 38, WHITE, heading=True, spacing=0.95)
        if subtitle:
            _text(s, Inches(1.0), Inches(5.45), Inches(7.4), Inches(0.9), subtitle, 16, MUTED)
        x = Inches(9.3)
        _text(s, x, Inches(1.35), Inches(3.4), Inches(0.3), "TODAY", 10, MUTED, bold=True)
        for i, (name, _d, _m) in enumerate(self.chapters, 1):
            y = Inches(1.75) + (i - 1) * Inches(0.62)
            on = i == self.current
            _rect(s, x, y + Inches(0.5), Inches(3.4), Inches(0.012), LINE)
            _text(s, x, y, Inches(0.6), Inches(0.45), f"{i:02d}", 13, color if on else LINE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
            _text(s, x + Inches(0.6), y, Inches(2.8), Inches(0.45), name, 14, WHITE if on else LINE, bold=on, anchor=MSO_ANCHOR.MIDDLE)
        return s

    def close(self, title, lines):
        s = self._slide()
        _rect(s, 0, 0, Inches(0.22), SLIDE_H, SUN)
        _text(s, Inches(1.0), Inches(0.9), Inches(8), Inches(0.3), "KEY TAKEAWAYS", 11, SUN, bold=True)
        _text(s, Inches(1.0), Inches(1.25), Inches(11.3), Inches(1.0), title, 36, WHITE, heading=True)
        last = lines[-1] if lines[-1].lower().startswith(("next class", "module 6")) else None
        body = lines[:-1] if last else lines
        for i, line in enumerate(body):
            y = Inches(2.55) + i * Inches(0.82)
            _text(s, Inches(1.0), y, Inches(0.8), Inches(0.6), f"{i + 1:02d}", 22, SUN, heading=True, anchor=MSO_ANCHOR.MIDDLE)
            _text(s, Inches(1.85), y, Inches(10.4), Inches(0.6), line, 17, TEXT, anchor=MSO_ANCHOR.MIDDLE)
            _rect(s, Inches(1.0), y + Inches(0.7), Inches(11.3), Inches(0.012), LINE)
        if last:
            _rect(s, Inches(1.0), Inches(6.15), Inches(11.3), Inches(0.62), PANEL)
            _text(s, Inches(1.25), Inches(6.15), Inches(10.9), Inches(0.62), last, 14, ACCENT, bold=True, anchor=MSO_ANCHOR.MIDDLE)
        return s

    def quote(self, text, who):
        s = self._slide()
        self._header(s, "", "")
        _text(s, Inches(0.9), Inches(1.0), Inches(2), Inches(2), "“", 160, ACCENT, heading=True)
        _text(s, Inches(1.6), Inches(2.3), Inches(10.4), Inches(2.9), text, 32 if len(text) < 110 else 25, WHITE, heading=True,
              italic=True, spacing=1.05)
        _rect(s, Inches(1.6), Inches(5.45), Inches(0.9), Inches(0.04), SUN)
        _text(s, Inches(1.6), Inches(5.6), Inches(10.4), Inches(0.8), who, 14, MUTED)
        return s

    # ---- text slides -------------------------------------------------------
    def bullets(self, title, bullets, kicker="", note=None, say=None):
        s = self._slide()
        y = self._header(s, kicker, title)
        _rect(s, MARGIN, y + Inches(0.05), Inches(0.05), Inches(3.9), LINE)
        _bullets(s, MARGIN + Inches(0.35), y + Inches(0.05), CONTENT_W - Inches(0.6), Inches(4.1), bullets, size=17, after=11)
        if note:
            self._note(s, note)
        return self._say(s, say)

    def two(self, title, left, right, kicker="", note=None, say=None):
        s = self._slide()
        y = self._header(s, kicker, title)
        col_w = Inches(5.88)
        rows = max(sum(1 + len(line) // 58 for line in side[1]) for side in (left, right))
        h = Inches(min(4.05, max(2.3, 0.95 + 0.44 * rows)))
        for i, (heading, lines) in enumerate((left, right)):
            x = MARGIN + i * (col_w + Inches(0.27))
            color = HOT if i == 0 else MINT
            _rect(s, x, y, col_w, h, PANEL)
            _rect(s, x, y, col_w, Inches(0.07), color)
            _text(s, x + Inches(0.3), y + Inches(0.24), col_w - Inches(0.6), Inches(0.4), heading, 17, color, bold=True)
            _bullets(s, x + Inches(0.3), y + Inches(0.78), col_w - Inches(0.6), h - Inches(0.9), lines, size=14, mark=color, after=7)
        if note:
            self._note(s, note, y + h + Inches(0.22))
        return self._say(s, say)

    def table(self, title, headers, rows, kicker="", note=None, widths=None, say=None):
        s = self._slide()
        y = self._header(s, kicker, title)
        widths = widths or [1] * len(headers)
        total = sum(widths)
        xs, x = [], MARGIN
        for wgt in widths:
            xs.append(x)
            x += int(CONTENT_W * wgt / total)
        xs.append(MARGIN + CONTENT_W)
        avail = (Inches(6.15) if note else BOTTOM) - y - Inches(0.5)
        row_h = min(Inches(0.72), int(avail / max(len(rows), 1)))
        _rect(s, MARGIN, y, CONTENT_W, Inches(0.46), PANEL2)
        for c, head in enumerate(headers):
            _text(s, xs[c] + Inches(0.15), y, xs[c + 1] - xs[c] - Inches(0.2), Inches(0.46), head.upper(), 10, ACCENT, bold=True,
                  anchor=MSO_ANCHOR.MIDDLE)
        for r, row in enumerate(rows):
            ry = y + Inches(0.5) + r * row_h
            if r % 2 == 0:
                _rect(s, MARGIN, ry, CONTENT_W, row_h - Inches(0.04), PANEL)
            for c, val in enumerate(row):
                first = c == 0
                _text(s, xs[c] + Inches(0.15), ry, xs[c + 1] - xs[c] - Inches(0.25), row_h - Inches(0.04), str(val),
                      13 if first else 12.5, WHITE if first else TEXT, bold=first, anchor=MSO_ANCHOR.MIDDLE)
        if note:
            self._note(s, note)
        return self._say(s, say)

    def big(self, title, number, label, foot="", kicker=""):
        return self.stats(title, [(number, label, foot)], kicker=kicker)

    # ---- visual slides -----------------------------------------------------
    def cards(self, title, cards, kicker="", note=None, say=None):
        """cards: [(tag, heading, text)] - numbered idea cards."""
        s = self._slide()
        y = self._header(s, kicker, title)
        n = len(cards)
        gap = Inches(0.25)
        w = int((CONTENT_W - gap * (n - 1)) / n)
        h = Inches(3.85)
        colors = (ACCENT, MINT, SUN, HOT, ACCENT)
        for i, (tag, head, text) in enumerate(cards):
            x = MARGIN + i * (w + gap)
            _rect(s, x, y, w, h, PANEL)
            _rect(s, x, y, w, Inches(0.07), colors[i % 5])
            _text(s, x + Inches(0.28), y + Inches(0.25), w - Inches(0.5), Inches(1.0), str(tag).zfill(2) if str(tag).isdigit() else tag,
                  44, colors[i % 5], heading=True)
            _text(s, x + Inches(0.28), y + Inches(1.35), w - Inches(0.5), Inches(0.9), head, 18 if n <= 3 else 15.5, WHITE, bold=True)
            _text(s, x + Inches(0.28), y + Inches(2.2 if n <= 3 else 2.1), w - Inches(0.5), h - Inches(2.3), text, 13.5 if n <= 3 else 12, MUTED)
        if note:
            self._note(s, note, y + h + Inches(0.25))
        return self._say(s, say)

    def stats(self, title, items, kicker="By the numbers", note=None, say=None):
        """items: [(number, what it measures, source)] - large serif numbers."""
        s = self._slide()
        y = self._header(s, kicker, title)
        n = len(items)
        gap = Inches(0.25)
        w = int((CONTENT_W - gap * (n - 1)) / n)
        h = Inches(3.85)
        colors = (ACCENT, SUN, HOT, MINT)
        for i, (number, label, source) in enumerate(items):
            x = MARGIN + i * (w + gap)
            _rect(s, x, y, w, h, PANEL)
            size = 66 if len(number) <= 5 else 52 if len(number) <= 8 else 40
            _text(s, x + Inches(0.3), y + Inches(0.3), w - Inches(0.5), Inches(1.5), number, size, colors[i % 4], heading=True,
                  anchor=MSO_ANCHOR.BOTTOM)
            _rect(s, x + Inches(0.3), y + Inches(1.95), Inches(0.7), Inches(0.04), colors[i % 4])
            _text(s, x + Inches(0.3), y + Inches(2.1), w - Inches(0.55), Inches(1.2), label, 14, TEXT)
            _text(s, x + Inches(0.3), y + h - Inches(0.45), w - Inches(0.55), Inches(0.3), source.upper(), 8.5, MUTED, bold=True)
        if note:
            self._note(s, note, y + h + Inches(0.25))
        return self._say(s, say)

    def timeline(self, title, events, kicker="How we got here", note=None, say=None):
        """events: [(when, heading, text)] on a horizontal line; the last one is highlighted."""
        s = self._slide()
        y = self._header(s, kicker, title)
        n = len(events)
        w = int(CONTENT_W / n)
        y = y + Inches(0.35)
        line_y = y + Inches(1.05)
        _rect(s, MARGIN, line_y, CONTENT_W, Inches(0.03), LINE)
        for i, (when, head, text) in enumerate(events):
            x = MARGIN + i * w
            last = i == n - 1
            color = SUN if last else ACCENT
            _text(s, x, y + Inches(0.1), w - Inches(0.15), Inches(0.8), when, 27, color, heading=True, anchor=MSO_ANCHOR.BOTTOM)
            dot = s.shapes.add_shape(MSO_SHAPE.OVAL, int(x), int(line_y - Inches(0.08)), int(Inches(0.19)), int(Inches(0.19)))
            _fill(dot, color)
            _text(s, x, line_y + Inches(0.3), w - Inches(0.2), Inches(0.7), head, 15.5 if n <= 5 else 14.5, WHITE, bold=True)
            _text(s, x, line_y + Inches(1.05), w - Inches(0.25), Inches(2.2), text, 13.5 if n <= 5 else 12.5, MUTED)
        if note:
            self._note(s, note)
        return self._say(s, say)

    def ladder(self, title, steps, kicker="", note=None, mark=None, say=None):
        """steps: [(name, text)] drawn as rising steps. mark = index of the step to highlight."""
        s = self._slide()
        y = self._header(s, kicker, title)
        n = len(steps)
        gap = Inches(0.12)
        w = int((CONTENT_W - gap * (n - 1)) / n)
        base = Inches(6.05) if note else Inches(6.4)
        min_h, max_h = Inches(1.75), base - y
        for i, (name, text) in enumerate(steps):
            h = int(min_h + (max_h - min_h) * i / max(n - 1, 1))
            x = MARGIN + i * (w + gap)
            on = mark is not None and i == mark
            _rect(s, x, base - h, w, h, PANEL2 if on else PANEL)
            _rect(s, x, base - h, w, Inches(0.07), SUN if on else ACCENT)
            _text(s, x + Inches(0.2), base - h + Inches(0.2), w - Inches(0.35), Inches(0.5), f"{i + 1:02d}", 20, SUN if on else ACCENT,
                  heading=True)
            _text(s, x + Inches(0.2), base - h + Inches(0.68), w - Inches(0.35), Inches(0.5), name, 14.5, WHITE, bold=True)
            _text(s, x + Inches(0.2), base - h + Inches(1.1), w - Inches(0.35), h - Inches(1.15), text, 12.5 if n <= 3 else 11.5, MUTED)
        if note:
            self._note(s, note)
        return self._say(s, say)

    def matrix(self, title, x_axis, y_axis, cells, kicker="A way to decide", note=None, say=None):
        """A two-by-two. x_axis/y_axis: (label, low, high). cells: [(name, text)] in reading order:
        top-left, top-right, bottom-left, bottom-right. The first cell tagged with '*' is highlighted."""
        s = self._slide()
        y = self._header(s, kicker, title)
        left = MARGIN + Inches(1.5)
        gw, gh = Inches(9.4), (Inches(5.6) if note else Inches(6.15)) - y
        cw, ch = int(gw / 2) - Inches(0.06), int(gh / 2) - Inches(0.06)
        _text(s, MARGIN, y, Inches(1.35), Inches(0.5), y_axis[0].upper(), 9.5, ACCENT, bold=True)
        _text(s, MARGIN, y + Inches(0.5), Inches(1.35), Inches(0.5), y_axis[2], 11, MUTED)
        _text(s, MARGIN, y + gh - Inches(0.6), Inches(1.35), Inches(0.5), y_axis[1], 11, MUTED)
        for k, (name, text) in enumerate(cells):
            cx = left + (k % 2) * (cw + Inches(0.12))
            cy = y + (k // 2) * (ch + Inches(0.12))
            star = name.startswith("*")
            _rect(s, cx, cy, cw, ch, PANEL2 if star else PANEL)
            _rect(s, cx, cy, Inches(0.07), ch, SUN if star else LINE)
            _text(s, cx + Inches(0.3), cy + Inches(0.18), cw - Inches(0.5), Inches(0.4), name.lstrip("*"), 16, SUN if star else WHITE,
                  bold=True)
            _text(s, cx + Inches(0.3), cy + Inches(0.62), cw - Inches(0.5), ch - Inches(0.7), text, 13, TEXT if star else MUTED)
        ax_y = y + gh + Inches(0.08)
        _text(s, left, ax_y, Inches(3), Inches(0.3), x_axis[1], 11, MUTED)
        _text(s, left + gw - Inches(3), ax_y, Inches(3), Inches(0.3), x_axis[2], 11, MUTED, align=PP_ALIGN.RIGHT)
        _text(s, left + Inches(3), ax_y, gw - Inches(6), Inches(0.3), x_axis[0].upper(), 9.5, ACCENT, bold=True, align=PP_ALIGN.CENTER)
        if note:
            self._note(s, note)
        return self._say(s, say)

    def cases(self, title, cases, kicker="In the real world", note=None, say=None):
        """cases: [(who and when, headline, what happened, lesson)]."""
        s = self._slide()
        y = self._header(s, kicker, title)
        n = len(cases)
        gap = Inches(0.25)
        w = int((CONTENT_W - gap * (n - 1)) / n)
        h = Inches(4.0)
        for i, (who, headline, what, lesson) in enumerate(cases):
            x = MARGIN + i * (w + gap)
            _rect(s, x, y, w, h, PANEL)
            _text(s, x + Inches(0.28), y + Inches(0.22), w - Inches(0.5), Inches(0.3), who.upper(), 9.5, HOT, bold=True)
            _text(s, x + Inches(0.28), y + Inches(0.55), w - Inches(0.5), Inches(1.0), headline, 19, WHITE, heading=True)
            _text(s, x + Inches(0.28), y + Inches(1.62), w - Inches(0.5), Inches(1.4), what, 12, MUTED)
            _rect(s, x, y + h - Inches(0.95), w, Inches(0.95), PANEL2)
            _text(s, x + Inches(0.28), y + h - Inches(0.9), w - Inches(0.5), Inches(0.25), "LESSON", 8.5, SUN, bold=True)
            _text(s, x + Inches(0.28), y + h - Inches(0.64), w - Inches(0.5), Inches(0.6), lesson, 12, TEXT)
        if note:
            self._note(s, note, y + h + Inches(0.2))
        return self._say(s, say)

    def sources(self, title, items, kicker="What the labs say", note=None, say=None):
        """items: [(organisation, document, year, takeaway)] - one colour-coded card each."""
        s = self._slide()
        y = self._header(s, kicker, title)
        n = len(items)
        gap = Inches(0.18)
        w = int((CONTENT_W - gap * (n - 1)) / n)
        h = Inches(3.95)
        for i, (org, doc, year, take) in enumerate(items):
            x = MARGIN + i * (w + gap)
            color = ORG[org]
            _rect(s, x, y, w, h, PANEL)
            _rect(s, x, y, w, Inches(0.07), color)
            _text(s, x + Inches(0.2), y + Inches(0.22), w - Inches(0.35), Inches(0.3), org.upper(), 10.5, color, bold=True)
            _text(s, x + Inches(0.2), y + Inches(0.58), w - Inches(0.35), Inches(1.0), doc, 14, WHITE, heading=True)
            _text(s, x + Inches(0.2), y + Inches(1.62), w - Inches(0.35), Inches(0.25), year.upper(), 8.5, MUTED, bold=True)
            _rect(s, x + Inches(0.2), y + Inches(1.95), Inches(0.5), Inches(0.03), color)
            _text(s, x + Inches(0.2), y + Inches(2.1), w - Inches(0.35), h - Inches(2.15), take, 11.5, TEXT)
        self._note(s, note or "Titles as published by each organisation: search the title to read the original.", y + h + Inches(0.22))
        return self._say(s, say)

    def flow(self, title, steps, kicker="", note=None, loop=None, below=None, say=None):
        """steps: [(heading, sub)] as numbered boxes with arrows. loop=(from, to, label) draws a return arrow."""
        s = self._slide()
        y = self._header(s, kicker, title)
        n = len(steps)
        gap = Inches(0.42)
        bw = int((CONTENT_W - gap * (n - 1)) / n)
        bh = Inches(1.55)
        top = y + Inches(0.05)
        centers = []
        for i, (head, sub) in enumerate(steps):
            x = MARGIN + i * (bw + gap)
            _rect(s, x, top, bw, bh, PANEL2 if i == 0 else PANEL)
            _rect(s, x, top, bw, Inches(0.07), SUN if i == 0 else ACCENT)
            _text(s, x + Inches(0.18), top + Inches(0.2), bw - Inches(0.3), Inches(0.4), head, 14.5, WHITE, bold=True)
            _text(s, x + Inches(0.18), top + Inches(0.66), bw - Inches(0.3), bh - Inches(0.7), sub, 11, MUTED)
            centers.append(x + bw // 2)
            if i < n - 1:
                arrow = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, int(x + bw + Inches(0.08)), int(top + bh // 2 - Inches(0.1)),
                                           int(gap - Inches(0.16)), int(Inches(0.2)))
                _fill(arrow, ACCENT)
        yy = top + bh + Inches(0.1)
        if loop:
            a, b, label = loop
            x1, x2 = centers[b], centers[a]
            bar_y = yy + Inches(0.3)
            _rect(s, x2 - Inches(0.015), yy, Inches(0.03), Inches(0.32), SUN)
            _rect(s, x1, bar_y, x2 - x1, Inches(0.03), SUN)
            up = s.shapes.add_shape(MSO_SHAPE.UP_ARROW, int(x1 - Inches(0.1)), int(yy - Inches(0.02)), int(Inches(0.2)), int(Inches(0.36)))
            _fill(up, SUN)
            _text(s, x1 + Inches(0.2), bar_y + Inches(0.06), x2 - x1 - Inches(0.4), Inches(0.3), label, 11.5, SUN, bold=True,
                  align=PP_ALIGN.CENTER)
            yy = bar_y + Inches(0.5)
        if below:
            _bullets(s, MARGIN, yy + Inches(0.2), CONTENT_W, Inches(6.2) - yy, below, size=14.5, after=8)
        if note:
            self._note(s, note)
        return self._say(s, say)

    def video(self, title, video_id, watch_for, credit, minutes, kicker="Watch", say=None):
        """An online video (YouTube) embedded in the slide, with what to watch for beside it."""
        s = self._slide()
        y = self._header(s, kicker, title)
        vw, vh = Inches(7.3), Inches(4.1)
        poster = self._poster(video_id, credit, minutes)
        pic = s.shapes.add_picture(str(poster), int(MARGIN), int(y), int(vw), int(vh))
        url = f"https://www.youtube.com/embed/{video_id}?feature=oembed"
        rid = s.part.relate_to(url, RT.VIDEO, is_external=True)
        nv = pic._element.nvPicPr
        c_nv = nv.cNvPr
        c_nv.set("name", "Online Media")
        c_nv.set("title", credit)
        click = c_nv.makeelement(qn("a:hlinkClick"), {qn("r:id"): "", "action": "ppaction://media"})
        c_nv.append(click)
        nv.nvPr.append(nv.nvPr.makeelement(qn("a:videoFile"), {qn("r:link"): rid}))
        link = _box(s, MARGIN, y + vh + Inches(0.1), vw, Inches(0.3))
        p = link.text_frame.paragraphs[0]
        r = p.add_run()
        r.text = f"If the video does not play: youtu.be/{video_id}"
        r.font.name, r.font.size = SANS, Pt(11)
        r.font.color.rgb = MUTED
        r.hyperlink.address = f"https://youtu.be/{video_id}"
        rx = MARGIN + vw + Inches(0.4)
        rw = CONTENT_W - vw - Inches(0.4)
        _text(s, rx, y, rw, Inches(0.3), "WHILE YOU WATCH", 10, SUN, bold=True)
        _bullets(s, rx, y + Inches(0.42), rw, Inches(3.2), watch_for, size=14, mark=SUN, after=10)
        _text(s, rx, y + vh - Inches(0.55), rw, Inches(0.6), f"{credit}\nAbout {minutes} minutes", 11, MUTED)
        return self._say(s, say)

    def _poster(self, video_id, credit, minutes):
        """The still frame shown before the video plays: drawn here, no downloaded image."""
        from PIL import Image, ImageDraw, ImageFont
        w, h = 1460, 820
        img = Image.new("RGB", (w, h), (8, 11, 20))
        d = ImageDraw.Draw(img)
        for i in range(0, w, 73):
            d.line([(i, 0), (i, h)], fill=(18, 24, 42), width=1)
        for j in range(0, h, 73):
            d.line([(0, j), (w, j)], fill=(18, 24, 42), width=1)
        cx, cy, r = w // 2, h // 2 - 30, 92
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(91, 140, 255))
        d.polygon([(cx - 30, cy - 46), (cx - 30, cy + 46), (cx + 52, cy)], fill=(255, 255, 255))
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 34)
            small = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 24)
        except OSError:
            font = small = ImageFont.load_default()
        d.text((cx, cy + r + 60), credit, fill=(238, 241, 247), font=font, anchor="mm")
        d.text((cx, cy + r + 110), f"Click to play  -  about {minutes} min  -  needs an internet connection", fill=(155, 167, 192),
               font=small, anchor="mm")
        path = self._tmp / f"{video_id}.png"
        img.save(path)
        return path

    # ---- code --------------------------------------------------------------
    def code(self, title, file=None, text=None, kicker="", notes=(), output=None, output_label="What it prints",
             label=None, lines=None, say=None, wide=False):
        """Code on the left (from a runnable file), numbered notes and the real output on the right."""
        src = text if text is not None else self.read(file)
        rows = src.splitlines()
        if lines:
            rows = rows[lines[0] - 1: lines[1]]
        n = len(rows)
        longest = max(len(r) for r in rows)
        assert n <= 38, f"{file}: {n} lines do not fit on a slide"
        size = max(7.5, min(11, int(4.4 * 72 / (n * 1.2) * 2) / 2))
        s = self._slide()
        y = self._header(s, kicker, title)
        full = wide or (not notes and not output)
        code_w = CONTENT_W if full else Inches(7.3)
        chars = int(code_w / Inches(1) * 72 / (size * 0.6)) - 2
        assert longest <= chars, f"{file}: line of {longest} chars is wider than the panel ({chars})"
        h = Inches(4.75)
        name = label or (Path(file).name if file else "")
        _rect(s, MARGIN, y, code_w, h, CODE_BG, line=LINE)
        _rect(s, MARGIN, y, code_w, Inches(0.3), PANEL2)
        for k, col in enumerate((HOT, SUN, MINT)):
            dot = s.shapes.add_shape(MSO_SHAPE.OVAL, int(MARGIN + Inches(0.14 + 0.2 * k)), int(y + Inches(0.09)), int(Inches(0.12)),
                                     int(Inches(0.12)))
            _fill(dot, col)
        _text(s, MARGIN + Inches(0.9), y, code_w - Inches(1.1), Inches(0.3), name, 9, MUTED, anchor=MSO_ANCHOR.MIDDLE)
        _mono(s, MARGIN + Inches(0.14), y + Inches(0.42), code_w - Inches(0.2), h - Inches(0.5), rows, size)
        if not full:
            rx = MARGIN + code_w + Inches(0.35)
            rw = CONTENT_W - code_w - Inches(0.35)
            out_lines = output.splitlines() if output else []
            out_h = min(Inches(0.48 + 0.15 * max(len(out_lines), 1)), Inches(2.85)) if output else 0
            if notes:
                _text(s, rx, y, rw, Inches(0.3), "WHAT TO NOTICE", 10, SUN, bold=True)
                small = 11.5 if (len(notes) > 4 or len(out_lines) > 9) else 12.5
                _bullets(s, rx, y + Inches(0.4), rw, h - out_h - Inches(0.5), notes, size=small, mark=SUN, after=5)
            if output:
                oy = y + h - out_h
                _rect(s, rx, oy, rw, out_h, CODE_BG, line=ACCENT)
                _text(s, rx + Inches(0.14), oy + Inches(0.07), rw - Inches(0.2), Inches(0.25), "$ " + output_label.upper(), 8.5, ACCENT,
                      bold=True, font=MONO)
                _mono(s, rx + Inches(0.14), oy + Inches(0.36), rw - Inches(0.2), out_h - Inches(0.4), out_lines, 8, color=TEXT,
                      comments=False)
        auto = f"Runnable file: {name}. " if name else ""
        if output:
            auto += "The output on the slide was captured from a real run in December 2026; wording differs from run to run. "
        return self._say(s, auto + (say or ""))

    # ---- recap of an example ----------------------------------------------
    def recap(self, title, steps, like, why, words=(), kicker="In plain words", say=None):
        """The slide after an example: what happened step by step, an everyday comparison, why it matters,
        and the new words. Written for someone who has never programmed."""
        assert 2 <= len(steps) <= 4 and all(len(t) <= 190 for t in steps), f"{title}: 2 to 4 steps of at most 190 characters"
        assert len(like) <= 185 and len(why) <= 185, f"{title}: comparison and reason must fit their panels"
        assert len(words) <= 3 and all(len(a) + len(b) <= 78 for a, b in words), f"{title}: at most 3 short word definitions"
        s = self._slide()
        y = self._header(s, kicker, "What you just saw: " + title)
        lw = Inches(7.3)
        h = Inches(4.75)
        _rect(s, MARGIN, y, lw, h, PANEL)
        _text(s, MARGIN + Inches(0.3), y + Inches(0.2), lw, Inches(0.3), "STEP BY STEP", 10, ACCENT, bold=True)
        step = int((h - Inches(0.75)) / len(steps))
        for i, line in enumerate(steps):
            ty = y + Inches(0.6) + i * step
            dot = s.shapes.add_shape(MSO_SHAPE.OVAL, int(MARGIN + Inches(0.3)), int(ty + step // 2 - Inches(0.2)), int(Inches(0.4)),
                                     int(Inches(0.4)))
            _fill(dot, ACCENT)
            _text(s, MARGIN + Inches(0.3), ty + step // 2 - Inches(0.2), Inches(0.4), Inches(0.4), str(i + 1), 13, WHITE, bold=True,
                  align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
            _text(s, MARGIN + Inches(0.95), ty, lw - Inches(1.2), step, line, 13.5, TEXT, anchor=MSO_ANCHOR.MIDDLE)
        rx = MARGIN + lw + Inches(0.35)
        rw = CONTENT_W - lw - Inches(0.35)
        gap = Inches(0.15)
        wh = Inches(0.5 + 0.36 * len(words)) if words else 0
        ph = int((h - wh - gap * (2 if words else 1)) / 2)
        for k, (label, body, col) in enumerate((("THINK OF IT AS", like, SUN), ("WHY IT MATTERS", why, MINT))):
            py = y + k * (ph + gap)
            _rect(s, rx, py, rw, ph, PANEL2)
            _rect(s, rx, py, Inches(0.07), ph, col)
            _text(s, rx + Inches(0.28), py + Inches(0.14), rw - Inches(0.4), Inches(0.25), label, 9.5, col, bold=True)
            _text(s, rx + Inches(0.28), py + Inches(0.44), rw - Inches(0.45), ph - Inches(0.5), body, 12.5 if len(words) > 1 else 14, TEXT)
        if words:
            wy = y + 2 * (ph + gap)
            _text(s, rx, wy + Inches(0.02), rw, Inches(0.25), "NEW WORDS", 9.5, ACCENT, bold=True)
            box = _box(s, rx, wy + Inches(0.32), rw, wh - Inches(0.32))
            for k, (term, meaning) in enumerate(words):
                p = box.text_frame.paragraphs[0] if k == 0 else box.text_frame.add_paragraph()
                p.space_after = Pt(3)
                for part, col, bold in ((term, WHITE, True), ("  " + meaning, MUTED, False)):
                    r = p.add_run()
                    r.text = part
                    r.font.name, r.font.size, r.font.bold = SANS, Pt(11), bold
                    r.font.color.rgb = col
        return self._say(s, say)

    # ---- exercise ----------------------------------------------------------
    def exercise(self, title, tasks, minutes, done_when, kicker="Your turn", hint=None, say=None):
        s = self._slide()
        y = self._header(s, kicker, title)
        lw = Inches(8.0)
        h = Inches(4.75)
        _rect(s, MARGIN, y, lw, h, PANEL)
        step = int((h - Inches(0.3)) / len(tasks))
        for i, task in enumerate(tasks):
            ty = y + Inches(0.15) + i * step
            box = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, int(MARGIN + Inches(0.3)), int(ty + Inches(0.12)), int(Inches(0.24)),
                                     int(Inches(0.24)))
            _fill(box, PANEL, line=ACCENT)
            _text(s, MARGIN + Inches(0.75), ty, lw - Inches(1.0), step, task, 13.5, TEXT, anchor=MSO_ANCHOR.MIDDLE)
        rx = MARGIN + lw + Inches(0.3)
        rw = CONTENT_W - lw - Inches(0.3)
        _rect(s, rx, y, rw, Inches(1.2), PANEL2)
        _rect(s, rx, y, Inches(0.07), Inches(1.2), HOT)
        _text(s, rx + Inches(0.28), y + Inches(0.15), rw - Inches(0.4), Inches(0.25), "TIME" if minutes else "WHEN", 9.5, HOT, bold=True)
        _text(s, rx + Inches(0.28), y + Inches(0.42), rw - Inches(0.4), Inches(0.7), f"{minutes} minutes" if minutes else "Before the next module",
              28 if minutes else 18, WHITE, heading=True)
        _text(s, rx, y + Inches(1.45), rw, Inches(0.25), "YOU ARE DONE WHEN", 9.5, MINT, bold=True)
        _text(s, rx, y + Inches(1.75), rw, Inches(1.4), done_when, 12.5, TEXT)
        if hint:
            _text(s, rx, y + Inches(3.3), rw, Inches(0.25), "HINT", 9.5, SUN, bold=True)
            _text(s, rx, y + Inches(3.6), rw, Inches(1.1), hint, 12.5, MUTED)
        return self._say(s, say)


def _part(self, title, kind, path, does, numbers, minutes, kicker="Required part of this class", note=None, say=None):
    """A notebook or lab that belongs to the class: what you do in it, and the numbers it produces.
    numbers: [(number, label)]."""
    s = self._slide()
    y = self._header(s, kicker, title)
    lw = Inches(7.2)
    h = Inches(4.0)
    _rect(s, MARGIN, y, lw, h, PANEL)
    _rect(s, MARGIN, y, Inches(0.07), h, MINT)
    _text(s, MARGIN + Inches(0.35), y + Inches(0.25), lw - Inches(0.6), Inches(0.3), f"{kind.upper()}  -  ABOUT {minutes} MINUTES", 10, MINT,
          bold=True)
    _text(s, MARGIN + Inches(0.35), y + Inches(0.6), lw - Inches(0.6), Inches(0.35), path, 10.5, MUTED, font=MONO)
    _bullets(s, MARGIN + Inches(0.35), y + Inches(1.15), lw - Inches(0.7), h - Inches(1.3), does, size=14, mark=MINT, after=9)
    rx = MARGIN + lw + Inches(0.3)
    rw = CONTENT_W - lw - Inches(0.3)
    th = int((h - Inches(0.2) * (len(numbers) - 1)) / len(numbers))
    colors = (ACCENT, SUN, HOT)
    for i, (number, label) in enumerate(numbers):
        ty = y + i * (th + Inches(0.2))
        _rect(s, rx, ty, rw, th, PANEL)
        _text(s, rx + Inches(0.25), ty, Inches(2.0), th, number, 30 if len(number) <= 6 else 22, colors[i % 3], heading=True,
              anchor=MSO_ANCHOR.MIDDLE)
        _text(s, rx + Inches(2.3), ty, rw - Inches(2.45), th, label, 12, TEXT, anchor=MSO_ANCHOR.MIDDLE)
    self._note(s, note or "Numbers are from the recorded run in the notebook; a live run costs a little and varies.", y + h + Inches(0.22))
    return self._say(s, say)


Deck.part = _part
