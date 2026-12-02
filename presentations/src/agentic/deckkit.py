"""Slide helpers for the Agentic AI decks: the course design system (deck_style.py)
plus code slides, flow diagrams and exercise slides. Code shown on slides is read
from the runnable files in each module's examples folder, and outputs from outputs/."""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # the shared deck_style.py

from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

import deck_style as ds
from deck_style import (BLUE, CONTENT_W, GRAY, INK, MARGIN, NAVY, PANEL, SKY, SLIDE_H, SLIDE_W, WHITE,
                        _blank, _box, _header, _para, _rect)
from pptx.dml.color import RGBColor

MONO = "Courier New"
CODE_BG = RGBColor(0xF5, 0xF7, 0xFB)
COMMENT = RGBColor(0x4B, 0x7A, 0x5A)
OUT_BG = RGBColor(0x0A, 0x25, 0x40)
OUT_INK = RGBColor(0xE6, 0xEE, 0xFB)
ORANGE = RGBColor(0xC2, 0x41, 0x0C)
ROOT = Path(__file__).resolve().parents[3]  # the repository root
# Speaker notes are for the lecturer. The decks in the repository carry none; with
# AGENTIC_INSTRUCTOR=1 the builder writes copies with notes into the git-ignored instructor/ folder.
INSTRUCTOR = os.environ.get("AGENTIC_INSTRUCTOR") == "1"
_NOTES_FILE = ROOT / "instructor" / "speaker-notes.json"  # lecturer's notes per slide title, kept out of git
NOTES = json.loads(_NOTES_FILE.read_text()) if INSTRUCTOR and _NOTES_FILE.exists() else {}
_base_para = ds._para


def _fit_title(tf, text, size, color, **kw):
    """Slide titles are set at 26 pt by the shared style; shrink long ones so they stay on one line."""
    if size == 26 and len(text) > 60:
        size = 22 if len(text) <= 72 else 20
    return _base_para(tf, text, size, color, **kw)


ds._para = _fit_title


class Deck:
    """One deck: thin wrappers that remember the module name and example folders."""

    def __init__(self, module_dir, course, footer):
        self.prs = ds.new_deck()
        self.dir = ROOT / module_dir
        self.course = course
        self.footer = footer

    # ---- passthroughs ------------------------------------------------------
    def title(self, kicker, title, subtitle):
        return ds.title_slide(self.prs, kicker, title, subtitle, course=self.course)

    def section(self, number, title, subtitle=""):
        return ds.section_slide(self.prs, number, title, subtitle)

    def bullets(self, title, bullets, kicker="", note=None, say=None):
        return self._say(ds.bullets_slide(self.prs, title, bullets, kicker, note), say)

    def two(self, title, left, right, kicker="", note=None, say=None):
        s = _blank(self.prs)
        _rect(s, 0, 0, SLIDE_W, SLIDE_H, WHITE)
        y = _header(s, kicker, title)
        col_w = Inches(5.9)
        rows = max(sum(1 + len(line) // 62 for line in side[1]) for side in (left, right))
        h = Inches(min(4.6, max(2.4, 0.95 + 0.43 * rows)))
        for i, (heading, lines) in enumerate((left, right)):
            x = MARGIN + i * (col_w + Inches(0.33))
            _rect(s, x, y, col_w, h, PANEL)
            _rect(s, x, y, col_w, Inches(0.06), BLUE if i else NAVY)
            hb = _box(s, x + Inches(0.25), y + Inches(0.2), col_w - Inches(0.5), Inches(0.4))
            _para(hb.text_frame, heading, 16, NAVY, bold=True, first=True)
            bb = _box(s, x + Inches(0.25), y + Inches(0.7), col_w - Inches(0.5), h - Inches(0.8))
            first = True
            for line in lines:
                _para(bb.text_frame, line, 14, INK, first=first, bullet=True, space_after=7)
                first = False
        if note:
            nb = _box(s, MARGIN, y + h + Inches(0.2), CONTENT_W, Inches(0.7))
            _para(nb.text_frame, note, 14, BLUE, first=True)
        return self._say(s, say)

    def table(self, title, headers, rows, kicker="", note=None, widths=None, say=None):
        return self._say(ds.table_slide(self.prs, title, headers, rows, kicker, note, widths), say)

    def quote(self, text, who):
        return ds.quote_slide(self.prs, text, who)

    def big(self, title, number, label, foot="", kicker=""):
        return ds.big_number_slide(self.prs, title, number, label, foot, kicker)

    def close(self, title, lines):
        return ds.close_slide(self.prs, title, lines, course=self.course)

    def save(self, name):
        path = (ROOT / "instructor" / "slides-with-notes" if INSTRUCTOR else self.dir / "slides") / name
        path.parent.mkdir(parents=True, exist_ok=True)
        ds.save_deck(self.prs, str(path), self.footer, author=self.course)
        return path

    def _say(self, slide, text):
        if INSTRUCTOR:
            title = next((sh.text_frame.text for sh in slide.shapes if sh.has_text_frame and sh.text_frame.text in NOTES), None)
            text = " ".join(t for t in (text, NOTES.get(title)) if t)
        if text and INSTRUCTOR:
            slide.notes_slide.notes_text_frame.text = text
        return slide

    # ---- files -------------------------------------------------------------
    def read(self, rel):
        text = (self.dir / rel).read_text().rstrip("\n")
        return text

    def out(self, name, max_lines=14, width=52, skip=0):
        width = min(width, 52)
        lines = [row for row in (self.dir / "captured" / name).read_text().rstrip("\n").splitlines()[skip:] if row.strip()]
        cut = [(row if len(row) <= width else row[: width - 3] + "...") for row in lines[:max_lines]]
        if len(lines) > max_lines:
            cut.append("...")
        return "\n".join(cut)

    # ---- code slide --------------------------------------------------------
    def code(self, title, file=None, text=None, kicker="", notes=(), output=None, output_label="What it prints",
             label=None, lines=None, say=None, wide=False):
        """Code on the left (from a runnable file), what to notice and real output on the right."""
        src = text if text is not None else self.read(file)
        rows = src.splitlines()
        if lines:
            rows = rows[lines[0] - 1: lines[1]]
        n = len(rows)
        longest = max(len(r) for r in rows)
        assert n <= 38, f"{file}: {n} lines do not fit on a slide"
        size = max(7.5, min(11, int(4.55 * 72 / (n * 1.2) * 2) / 2))
        s = _blank(self.prs)
        _rect(s, 0, 0, SLIDE_W, SLIDE_H, WHITE)
        y = _header(s, kicker, title)
        full = wide or (not notes and not output)
        code_w = CONTENT_W if full else Inches(7.35)
        chars = int(code_w / Inches(1) * 72 / (size * 0.6)) - 3
        assert longest <= chars, f"{file}: line of {longest} chars is wider than the panel ({chars})"
        h = Inches(4.85)
        _rect(s, MARGIN, y, code_w, h, CODE_BG)
        _rect(s, MARGIN, y, Inches(0.06), h, BLUE)
        name = label or (Path(file).name if file else "")
        if name:
            nb = _box(s, MARGIN + code_w - Inches(3.2), y + h + Inches(0.02), Inches(3.2), Inches(0.3))
            _para(nb.text_frame, name, 9, GRAY, first=True, align=PP_ALIGN.RIGHT)
        cb = _box(s, MARGIN + Inches(0.18), y + Inches(0.1), code_w - Inches(0.3), h - Inches(0.15))
        tf = cb.text_frame
        tf.word_wrap = False
        first = True
        for row in rows:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.space_after = Pt(0)
            p.line_spacing = 1.0
            ds._no_bullet(p)
            code_part, comment = _split_comment(row)
            for chunk, color in ((code_part, INK), (comment, COMMENT)):
                if chunk:
                    r = p.add_run()
                    r.text = chunk
                    r.font.name = MONO
                    r.font.size = Pt(size)
                    r.font.color.rgb = color
            if not row:
                r = p.add_run()
                r.text = " "
                r.font.name = MONO
                r.font.size = Pt(size)
        if not full:
            rx = MARGIN + code_w + Inches(0.3)
            rw = CONTENT_W - code_w - Inches(0.3)
            out_lines = output.splitlines() if output else []
            out_h = Inches(0.5 + 0.15 * max(len(out_lines), 1)) if output else 0
            out_h = min(out_h, Inches(3.0)) if output else 0
            if notes:
                hb = _box(s, rx, y - Inches(0.02), rw, Inches(0.35))
                _para(hb.text_frame, "What to notice", 13, NAVY, bold=True, first=True)
                bb = _box(s, rx, y + Inches(0.36), rw, h - out_h - Inches(0.5))
                first = True
                small = 11.5 if (len(notes) > 4 or output and len(out_lines) > 9) else 12.5
                for line in notes:
                    _para(bb.text_frame, line, small, INK, first=first, bullet=True, space_after=5)
                    first = False
            if output:
                oy = y + h - out_h
                _rect(s, rx, oy, rw, out_h, OUT_BG)
                lb = _box(s, rx + Inches(0.12), oy + Inches(0.05), rw - Inches(0.2), Inches(0.28))
                _para(lb.text_frame, output_label.upper(), 8.5, SKY, bold=True, first=True)
                ob = _box(s, rx + Inches(0.12), oy + Inches(0.32), rw - Inches(0.2), out_h - Inches(0.36))
                otf = ob.text_frame
                otf.word_wrap = False
                osize = 8
                first = True
                for line in out_lines:
                    p = otf.paragraphs[0] if first else otf.add_paragraph()
                    first = False
                    p.space_after = Pt(0)
                    ds._no_bullet(p)
                    r = p.add_run()
                    r.text = line or " "
                    r.font.name = MONO
                    r.font.size = Pt(osize)
                    r.font.color.rgb = OUT_INK
        auto = f"Runnable file: {name}. " if name else ""
        if output:
            auto += "The output on the slide was captured from a real run in December 2026; wording differs from run to run. "
        return self._say(s, auto + (say or ""))

    # ---- flow diagram ------------------------------------------------------
    def flow(self, title, steps, kicker="", note=None, loop=None, below=None, say=None):
        """steps: [(heading, sub)] drawn as boxes with arrows. loop=(from, to, label) draws a return arrow.
        below: optional list of bullets under the diagram."""
        s = _blank(self.prs)
        _rect(s, 0, 0, SLIDE_W, SLIDE_H, WHITE)
        y = _header(s, kicker, title)
        n = len(steps)
        gap = Inches(0.42)
        bw = int((CONTENT_W - gap * (n - 1)) / n)
        bh = Inches(1.45)
        top = y + Inches(0.25)
        centers = []
        for i, (head, sub) in enumerate(steps):
            left = MARGIN + i * (bw + gap)
            fill = NAVY if i == 0 else PANEL
            box = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, bw, bh)
            box.adjustments[0] = 0.08
            ds._fill(box, fill)
            hb = _box(s, left + Inches(0.12), top + Inches(0.12), bw - Inches(0.24), Inches(0.5))
            _para(hb.text_frame, head, 14, WHITE if i == 0 else NAVY, bold=True, first=True, space_after=2)
            sb = _box(s, left + Inches(0.12), top + Inches(0.6), bw - Inches(0.24), bh - Inches(0.65))
            _para(sb.text_frame, sub, 11, SKY if i == 0 else INK, first=True)
            centers.append(left + bw // 2)
            if i < n - 1:
                arrow = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, left + bw + Inches(0.07), top + bh // 2 - Inches(0.11),
                                           gap - Inches(0.14), Inches(0.22))
                ds._fill(arrow, BLUE)
        yy = top + bh + Inches(0.12)
        if loop:
            a, b, label = loop
            x1, x2 = centers[b], centers[a]
            bar_y = yy + Inches(0.32)
            _rect(s, x2 - Inches(0.02), yy, Inches(0.04), Inches(0.34), BLUE)
            _rect(s, x1, bar_y, x2 - x1, Inches(0.04), BLUE)
            up = s.shapes.add_shape(MSO_SHAPE.UP_ARROW, x1 - Inches(0.12), yy - Inches(0.04), Inches(0.24), Inches(0.4))
            ds._fill(up, BLUE)
            lb = _box(s, x1 + Inches(0.2), bar_y + Inches(0.04), x2 - x1 - Inches(0.4), Inches(0.35))
            _para(lb.text_frame, label, 11.5, BLUE, bold=True, first=True, align=PP_ALIGN.CENTER)
            yy = bar_y + Inches(0.5)
        if below:
            bb = _box(s, MARGIN, yy + Inches(0.1), CONTENT_W, Inches(6.5) - yy)
            first = True
            for line in below:
                _para(bb.text_frame, line, 14.5, INK, first=first, bullet=True, space_after=7)
                first = False
        if note:
            nb = _box(s, MARGIN, Inches(6.6), CONTENT_W, Inches(0.5))
            _para(nb.text_frame, note, 12, BLUE, first=True)
        return self._say(s, say)

    # ---- exercise ----------------------------------------------------------
    def exercise(self, title, tasks, minutes, done_when, kicker="Your turn", hint=None, say=None):
        s = _blank(self.prs)
        _rect(s, 0, 0, SLIDE_W, SLIDE_H, WHITE)
        y = _header(s, kicker, title)
        _rect(s, MARGIN, y, Inches(8.1), Inches(4.75), PANEL)
        bb = _box(s, MARGIN + Inches(0.3), y + Inches(0.2), Inches(7.5), Inches(4.4))
        first = True
        for i, task in enumerate(tasks, 1):
            _para(bb.text_frame, f"{i}.  {task}", 14, INK, first=first, space_after=10)
            first = False
        rx = MARGIN + Inches(8.4)
        rw = CONTENT_W - Inches(8.4)
        _rect(s, rx, y, rw, Inches(1.25), NAVY)
        tb = _box(s, rx + Inches(0.2), y + Inches(0.12), rw - Inches(0.4), Inches(1.0))
        _para(tb.text_frame, "TIME" if minutes else "WHEN", 10, SKY, bold=True, first=True, space_after=0)
        _para(tb.text_frame, f"{minutes} minutes" if minutes else "Before the next module", 24 if minutes else 17, WHITE, bold=True, space_after=0)
        db = _box(s, rx, y + Inches(1.45), rw, Inches(1.7))
        _para(db.text_frame, "You are done when", 13, NAVY, bold=True, first=True)
        _para(db.text_frame, done_when, 12.5, INK)
        if hint:
            hb = _box(s, rx, y + Inches(3.2), rw, Inches(1.5))
            _para(hb.text_frame, "Hint", 13, NAVY, bold=True, first=True)
            _para(hb.text_frame, hint, 12.5, GRAY)
        return self._say(s, say)


def _split_comment(row):
    """Split a line into (code, comment) at the first '#' that starts a comment."""
    stripped = row.lstrip()
    if stripped.startswith("#"):
        return "", row
    quote = None
    for i, ch in enumerate(row):
        if ch in "\"'":
            quote = None if quote == ch else (quote or ch)
        elif ch == "#" and quote is None and i > 0 and row[i - 1] == " ":
            return row[:i], row[i:]
    return row, ""


# ---- visual slides added in the second iteration ----------------------------
ORG = {  # organisation -> chip colour
    "Anthropic": RGBColor(0xB8, 0x5C, 0x38), "OpenAI": RGBColor(0x20, 0x2B, 0x38),
    "Google": RGBColor(0x1A, 0x73, 0xE8), "AWS": RGBColor(0xC2, 0x6A, 0x00),
    "Microsoft": RGBColor(0x0E, 0x7C, 0x86),
}


def _cards(self, title, cards, kicker="", note=None, say=None):
    """cards: [(tag, heading, text)] drawn as large numbered cards. tag is 1-2 characters."""
    s = _blank(self.prs)
    _rect(s, 0, 0, SLIDE_W, SLIDE_H, WHITE)
    y = _header(s, kicker, title)
    n = len(cards)
    gap = Inches(0.3)
    w = int((CONTENT_W - gap * (n - 1)) / n)
    h = Inches(3.9)
    for i, (tag, head, text) in enumerate(cards):
        x = MARGIN + i * (w + gap)
        _rect(s, x, y + Inches(0.1), w, h, PANEL)
        _rect(s, x, y + Inches(0.1), w, Inches(0.09), BLUE)
        dot = s.shapes.add_shape(MSO_SHAPE.OVAL, x + Inches(0.25), y + Inches(0.42), Inches(0.78), Inches(0.78))
        ds._fill(dot, NAVY)
        tf = dot.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        _para(tf, tag, 22, WHITE, bold=True, first=True, align=PP_ALIGN.CENTER, space_after=0)
        hb = _box(s, x + Inches(0.25), y + Inches(1.4), w - Inches(0.5), Inches(0.9))
        _para(hb.text_frame, head, 17, NAVY, bold=True, first=True, space_after=0)
        tb = _box(s, x + Inches(0.25), y + Inches(2.25), w - Inches(0.5), h - Inches(2.3))
        _para(tb.text_frame, text, 13, INK, first=True)
    if note:
        nb = _box(s, MARGIN, y + h + Inches(0.3), CONTENT_W, Inches(0.6))
        _para(nb.text_frame, note, 14, BLUE, first=True)
    return self._say(s, say)


def _sources(self, title, items, kicker="What the labs say", note=None, say=None):
    """items: [(org, document, year, takeaway)] - one colour-coded card per organisation."""
    s = _blank(self.prs)
    _rect(s, 0, 0, SLIDE_W, SLIDE_H, WHITE)
    y = _header(s, kicker, title)
    n = len(items)
    gap = Inches(0.22)
    w = int((CONTENT_W - gap * (n - 1)) / n)
    h = Inches(4.0)
    for i, (org, doc, year, take) in enumerate(items):
        x = MARGIN + i * (w + gap)
        color = ORG[org]
        _rect(s, x, y + Inches(0.1), w, h, PANEL)
        _rect(s, x, y + Inches(0.1), w, Inches(0.5), color)
        cb = _box(s, x + Inches(0.15), y + Inches(0.17), w - Inches(0.3), Inches(0.4))
        _para(cb.text_frame, org.upper(), 12, WHITE, bold=True, first=True, space_after=0)
        db = _box(s, x + Inches(0.15), y + Inches(0.75), w - Inches(0.3), Inches(1.25))
        _para(db.text_frame, doc, 13, NAVY, bold=True, first=True, space_after=2)
        _para(db.text_frame, year, 10.5, GRAY, space_after=0)
        _rect(s, x + Inches(0.15), y + Inches(2.05), Inches(0.5), Inches(0.03), color)
        tb = _box(s, x + Inches(0.15), y + Inches(2.15), w - Inches(0.3), h - Inches(2.2))
        _para(tb.text_frame, take, 11.5, INK, first=True)
    nb = _box(s, MARGIN, y + h + Inches(0.3), CONTENT_W, Inches(0.6))
    _para(nb.text_frame, note or "Titles as published by each organisation; search the title to find the full text.", 12.5, BLUE, first=True)
    return self._say(s, say)


Deck.cards = _cards
Deck.sources = _sources
