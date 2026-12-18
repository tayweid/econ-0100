"""Graphs for handouts and solution guides, drawn with matplotlib.

Each block has one figures notebook (Part_B/B1_Demand/B1_Figures.ipynb). A cell
draws one graph and saves it beside the handout that shows it:

    graph(28, 14, xlabel='$Q$', ylabel='$P$', xticks=[4, 14, 24], yticks=[5, 10, 12])
    shade([(0, 12), (0, 5), (14, 5)])
    seg(0, 12, 24, 0, label='$D$', at=(20, 2))
    pt(14, 5, color=RED)
    lbl(1.5, 9, 'CS')
    save('Exercise/figures/Exercise_B1_sols_1.svg')

Positions are in the graph's own units (quantities and prices). Sizes are in
points, so a graph prints at the size it is drawn. Things are drawn in the
order they are written: a later line sits on top of an earlier one.
"""
from math import sqrt
from pathlib import Path

import matplotlib.pyplot as plt

RED = '#b3261e'         # the solution color
BRIGHT_RED = '#ff4136'
BLUE = '#0074d9'
GRAY = '#aaaaaa'
BLACK = 'black'

DASHES = {None: 'solid', 'dotted': (0, (1, 2.5)), 'dashed': (0, (3, 3))}
EDGE = 2                # blank points around the whole picture

plt.rcParams.update({
    'font.family': 'cmr10',            # Computer Modern, as in the handouts
    'mathtext.fontset': 'cm',
    'axes.formatter.use_mathtext': True,
    'svg.fonttype': 'path',            # letters saved as shapes: no font needed to view
    'svg.hashsalt': 'econ0100',        # the same graph saves as the same file every time
})

_sheet = None           # the sheet of panels being filled, if any


def luma(n):
    """A gray from 0 (black) to 255 (white)."""
    return f'#{n:02x}{n:02x}{n:02x}'


def sheet(columns, rows, w, h, gutter=4):
    """Start one picture holding a grid of graphs, each w by h points.

    The graph() calls that follow fill it left to right, top to bottom.
    """
    global _sheet
    W = columns * w + (columns - 1) * gutter + 2 * EDGE
    H = rows * h + (rows - 1) * gutter + 2 * EDGE
    _sheet = dict(fig=plt.figure(figsize=(W / 72, H / 72)), columns=columns, w=w, h=h, gutter=gutter, n=0, W=W, H=H)


def graph(xmax, ymax, xlabel='', ylabel='', w=200, h=140, xticks=(), yticks=(), m=26, text=1):
    """Start a graph: axes from 0 to xmax and 0 to ymax in a w by h point box.

    m is the margin around the plot area. text scales every label, for a
    graph shown smaller or larger than it is drawn.
    """
    if _sheet:
        fig, W, H = _sheet['fig'], _sheet['W'], _sheet['H']
        row, col = divmod(_sheet['n'], _sheet['columns'])
        _sheet['n'] += 1
        left = EDGE + col * (w + _sheet['gutter'])
        bottom = H - EDGE - h - row * (h + _sheet['gutter'])
    else:
        W, H = w + 2 * EDGE, h + 2 * EDGE
        fig = plt.figure(figsize=(W / 72, H / 72))
        left = bottom = EDGE
    ax = fig.add_axes([(left + m) / W, (bottom + m) / H, (w - 2 * m) / W, (h - 2 * m) / H])
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.axis('off')
    ax.text_scale = text
    ax.layer = 1

    # the two axes, each running 10 points past its last value
    over_x = 10 * xmax / (w - 2 * m)
    over_y = 10 * ymax / (h - 2 * m)
    line = dict(color='black', lw=0.8, clip_on=False, solid_capstyle='butt', zorder=1)
    ax.plot([0, xmax + over_x], [0, 0], **line)
    ax.plot([0, 0], [0, ymax + over_y], **line)
    ax.plot(xticks, [0] * len(xticks), '|', ms=4, mew=0.8, color='black', clip_on=False, zorder=1)
    ax.plot([0] * len(yticks), yticks, '_', ms=4, mew=0.8, color='black', clip_on=False, zorder=1)

    def note(s, x, y, dx, dy, size, ha, va):
        ax.annotate(s, (x, y), xytext=(dx, dy), textcoords='offset points',
                    fontsize=size * text, ha=ha, va=va, annotation_clip=False, zorder=1)

    note(xlabel, xmax, 0, 13, 0, 9, 'left', 'center')
    note(ylabel, 0, ymax, -4, 24, 9, 'left', 'top')
    for t in xticks:
        note(f'{t:g}', t, 0, 0, -5, 8, 'center', 'top')
    for t in yticks:
        note(f'{t:g}', 0, t, -5, 0, 8, 'right', 'center')
    return ax


def _next():
    """The current graph, and the layer its next mark is drawn on."""
    ax = plt.gca()
    ax.layer += 1
    return ax, ax.layer


def _label(s, x, y, color, dx=4, dy=5):
    ax, z = _next()
    ax.annotate(s, (x, y), xytext=(dx, dy), textcoords='offset points', color=color,
                fontsize=8 * ax.text_scale, ha='left', va='top', annotation_clip=False, zorder=z)


def seg(x1, y1, x2, y2, color=BLACK, dash=None, label=None, at=None):
    """A straight line from (x1, y1) to (x2, y2). The label sits at `at`, or at the middle."""
    ax, z = _next()
    ax.plot([x1, x2], [y1, y2], color=color, lw=1.2, ls=DASHES[dash], clip_on=False,
            solid_capstyle='butt', dash_capstyle='butt', zorder=z)
    if label:
        _label(label, *(at or ((x1 + x2) / 2, (y1 + y2) / 2)), color)


def fcurve(f, x0, x1, n=48, color=BLACK, label=None, at=None):
    """A smooth curve y = f(x) from x0 to x1. The label sits at `at`, or at the right end."""
    ax, z = _next()
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    ax.plot(xs, [f(x) for x in xs], color=color, lw=1.2, clip_on=False,
            solid_capstyle='butt', solid_joinstyle='round', zorder=z)
    if label:
        _label(label, *(at or (x1, f(x1))), color)


def dcurve(f, x0, x1, color=BLACK):
    """A dashed curve y = f(x) from x0 to x1."""
    ax, z = _next()
    n = 40
    for i in range(0, n, 2):
        a = x0 + (x1 - x0) * i / n
        b = x0 + (x1 - x0) * (i + 1) / n
        ax.plot([a, b], [f(a), f(b)], color=color, lw=1, clip_on=False, solid_capstyle='butt', zorder=z)


def vlines(xs, y0, y1, lw=0.3, color=luma(205)):
    """Thin vertical grid lines at each x in xs, from y0 up to y1."""
    ax, z = _next()
    for x in xs:
        ax.plot([x, x], [y0, y1], color=color, lw=lw, clip_on=False, solid_capstyle='butt', zorder=z)


def hlines(ys, x0, x1, lw=0.3, color=luma(205)):
    """Thin horizontal grid lines at each y in ys, from x0 across to x1."""
    ax, z = _next()
    for y in ys:
        ax.plot([x0, x1], [y, y], color=color, lw=lw, clip_on=False, solid_capstyle='butt', zorder=z)


def pt(x, y, color=BLACK, label=None, dx=5, dy=11):
    """A dot at (x, y). The label starts dx points right and dy points up."""
    ax, z = _next()
    ax.plot([x], [y], 'o', color=color, ms=5, mew=0, clip_on=False, zorder=z)
    if label:
        _label(label, x, y, color, dx, dy)


def shade(points, color=RED):
    """A shaded region with corners at `points`, such as a surplus triangle."""
    ax, z = _next()
    ax.fill(*zip(*points), color=color, alpha=0.22, lw=0, clip_on=False, zorder=z)


def lbl(x, y, s, color=RED):
    """A small label whose top-left corner is at (x, y)."""
    _label(s, x, y, color, 0, 0)


def save(path):
    """Save the picture and close it. An .svg stays sharp at any print size."""
    global _sheet
    _sheet = None
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(path, transparent=True, metadata={'Date': None})
    plt.close()
