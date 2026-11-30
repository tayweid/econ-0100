# maniml F1_Animation.py EpisodeF1
# Storyboard: F1_Notes.md. All lesson choreography stays in construct().
# The consumer's problem on Exercise F1's numbers (Neville: 100 galleons, frogs at 2 on the horizontal axis, pasties
# at 4 on the vertical): income Y = 100, P_A = 2, P_B = 4, so the budget constraint runs from 25 of B to 50 of A.
# Preferences are u = A^0.6 B^0.4, never shown: the buyer spends 60% of income on A, so every optimal bundle is in
# whole numbers. Optimal bundle (30, 10); with P_A doubled to 4 (the exercise's blight) it is (15, 10); with 40 more
# income (the exercise's delivery surge) it is (42, 14).
# Built 2026-11-28 from the old scenes in _archive/2026-11-28_rebuild/03_Code_pt1.py (bundle e at 10 and 10 with more-is-better
# regions, the budget constraint Y = p_A q_A + p_B q_B with goods A and B) and the script in _archive/2026-11-28_rebuild/01_Notes.md.
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "seaborn==0.13.2",
# ]
#
# [tool.uv]
# exclude-newer = "2026-10-02T23:47:58Z"
# ///

from manim import *
import numpy as np
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), '../../_Assets'))
from style import *
from style import axes as style_axes

config.frame_rate = 15


class EpisodeF1(Scene):
    default_camera_config = {'fps': 15}

    def construct(self):
        self.camera.fps = 15
        BODY_TOP, BODY_BOTTOM = 2.4, -2.55
        BODY_MID = (BODY_TOP + BODY_BOTTOM) / 2
        DEFINITION_SCALE, DEFINITION_BOTTOM = 0.7443, 0.05
        NUMBER_SCALE, LABEL_SCALE, WORD_SCALE = 0.64, 0.60, 0.7
        NUMBER_OFFSET, LABEL_OFFSET = 0.32, 0.72           # an axis number and the symbol under it
        ROW_SCALE, ROW_GAP = 0.72, 0.30
        CURVE_WIDTH, GUIDE_WIDTH, DOT_RADIUS = 3, 2, 0.07
        ROLL_TIME = 2.4
        ORIGIN_POINT = np.array([-5.6, BODY_MID - 2.15, 0])
        DIVIDER_X, PANEL_X = 2.0, 4.47                    # PANEL_X: the middle of the area right of the divider at 0.95
        BUNDLE = INK                                      # the bundle's dot, guides and numbers (the budget line is red)

        # The model, as one-line functions.
        INCOME, PRICE_A, PRICE_B = 100, 2, 4
        SHARE_A = 0.6                                     # the share of income spent on A
        A_END, B_END = 80, 40                             # the axes
        NEW_PRICE_A, NEW_INCOME = 4, 140                  # the exercise's blight and its delivery surge
        income, price_a = ValueTracker(INCOME), ValueTracker(PRICE_A)
        a_intercept = lambda: income.get_value() / price_a.get_value()
        price_b = ValueTracker(PRICE_B)                    # moved only on its slider (3.i), and put back
        b_intercept = lambda: income.get_value() / price_b.get_value()
        on_budget = lambda a: (income.get_value() - price_a.get_value() * a) / price_b.get_value()
        level = lambda a, b: b * a ** 1.5                 # one number per indifference curve: B = level / A^1.5
        best_a = lambda: SHARE_A * income.get_value() / price_a.get_value()
        best_b = lambda: (1 - SHARE_A) * income.get_value() / PRICE_B
        E_BUNDLE = (20, 10)                               # bundle e (the old notes' e, 10 and 10, moved right so 'worse' has room)
        LOW, BEST, HIGH = level(*E_BUNDLE), level(30, 10), level(42, 14) * 1.35

        def redash(m, start, end, color):
            """Redraw a dashed guide between two points with dashes of the usual length. (Stretching one dashed line
            to a new length stretches its dashes too: long guides came out as a few long dashes and short ones as dots.)"""
            if np.linalg.norm(np.array(end) - np.array(start)) < 0.06:     # too short to dash: nothing to draw
                return m.become(Line(start, end, stroke_width=0))
            return m.become(DashedLine(start, end, color=color, stroke_width=GUIDE_WIDTH).set_z_index(4))

        # One line only (Taylor, 2026-11-30): keep every yellow line to about 70 characters so it never wraps.
        teaching = lambda text: Tex(text, color=DEFINITION).scale(DEFINITION_SCALE).set_x(0).to_edge(DOWN, buff=DEFINITION_BOTTOM)

        # ---- Exercise cards, as E4's: the handout's own words (Exercise/Exercise_F1.md) over a covered stage.
        EXERCISE_SCALE, EXERCISE_HEADING_Y, EXERCISE_LEFT = 0.95, 2.95, 1.5
        EXERCISE_CONTEXT_SCALE, EXERCISE_CONTEXT_TOP = 0.84, 2.25
        EXERCISE_SETUP_GAP, EXERCISE_ITEM_INDENT = 0.65, 0.8
        EXERCISE_QUESTION_GAP, EXERCISE_MARKER_GAP = 0.22, 0.18

        def card_in(name, setup, questions, extra=None, width='27em'):
            """Cover the lesson with one of the handout's questions, in its own words, and return what was shown. The
            hold that follows is written in construct itself, as a literal self.pause, and card_out uncovers.
            `setup` is the muted lead-in; `questions` are the white lines, lettered when there is more than one."""
            ground = Rectangle(width=config.frame_width, height=config.frame_height,
                               stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(100)
            label = Tex(rf'Exercise F1 \textbar{{}} {name}', color=DEFINITION).scale(EXERCISE_SCALE)
            label.to_edge(LEFT, buff=EXERCISE_LEFT).set_y(EXERCISE_HEADING_Y)
            context = Tex(r'\begin{minipage}{32em}\sffamily\raggedright ' + setup + r'\end{minipage}', color=CAPTION)
            context.scale(EXERCISE_CONTEXT_SCALE).to_edge(LEFT, buff=EXERCISE_LEFT).set_y(EXERCISE_CONTEXT_TOP, direction=UP)
            lines = VGroup(*[Tex(r'\begin{minipage}{' + width + r'}\raggedright ' + q + r'\end{minipage}', color=INK) for q in questions])
            lines.scale(EXERCISE_SCALE).arrange(DOWN, buff=EXERCISE_QUESTION_GAP, aligned_edge=LEFT)
            lettered = len(questions) > 1
            lines.to_edge(LEFT, buff=EXERCISE_LEFT + (EXERCISE_ITEM_INDENT if lettered else 0)).set_y(
                context.get_bottom()[1] - EXERCISE_SETUP_GAP, direction=UP)
            markers = VGroup(*[Tex(letter, color=INK).scale(EXERCISE_SCALE) for letter in ('a)', 'b)', 'c)', 'd)')[:len(questions)]]) \
                if lettered else VGroup()
            for marker, line in zip(markers, lines):
                marker.next_to(line, LEFT, buff=EXERCISE_MARKER_GAP, aligned_edge=UP)
            card = VGroup(label, context, lines, markers, *([extra] if extra is not None else [])).set_z_index(101)
            self.play(FadeIn(ground), run_time=0.4)
            self.play(FadeIn(card), run_time=0.4)
            return ground, card

        def card_out(shown):
            self.play(FadeOut(shown[1]), run_time=0.3)
            self.play(FadeOut(shown[0]), run_time=0.4)

        NEVILLE = (r'Neville works in the delivery industry and has 100 galleons to spend on pumpkin pasties '
                   r'which cost 4 galleons and chocolate frogs which cost 2 galleons.')

        # The handout's Warmup, shown twice (Taylor, 2026-11-30): as the warm-up before the bumper, and again after the
        # preference map has built the intuition for it.
        # In Taylor's words as he rewrote the question on the handout (2026-11-30).
        SHOES = (r'Neville only wears shoes in pairs. Show left shoes on the horizontal axis and right shoes on '
                 r'the vertical axis.')
        SHOES_QUESTIONS = [r'Plot bundle $x$: 3 left shoes; 3 right shoes.',
                           r'Plot bundle $y$: 5 left shoes; 3 right shoes.',
                           r'Does Neville prefer $y$ and $x$?',
                           r'Mark two more bundles he ranks equally with $x$.']

        def shoes_graph():
            """The handout's blank graph for the warm-up, right of the list: numbered axes from 0 to 6, unlabelled."""
            corner, side = np.array([3.3, -2.65, 0]), 3.2
            step = side / 6
            parts = VGroup(Line(corner, corner + RIGHT * (side + 0.3), color=CAPTION, stroke_width=2.5),
                           Line(corner, corner + UP * (side + 0.3), color=CAPTION, stroke_width=2.5))
            for n in range(1, 7):
                parts.add(Line(corner + RIGHT * n * step + DOWN * 0.06, corner + RIGHT * n * step + UP * 0.06, color=CAPTION, stroke_width=2.5),
                          Line(corner + UP * n * step + LEFT * 0.06, corner + UP * n * step + RIGHT * 0.06, color=CAPTION, stroke_width=2.5),
                          Tex(str(n), color=CAPTION).scale(0.6).move_to(corner + RIGHT * n * step + DOWN * 0.3),
                          Tex(str(n), color=CAPTION).scale(0.6).move_to(corner + UP * n * step + LEFT * 0.3))
            return parts

        # ---- 0.warmup · The warm-up, as E4's: the handout's Warmup before the bumper.
        shown = card_in('Warmup', SHOES, SHOES_QUESTIONS, extra=shoes_graph(), width='19em')
        self.pause('0.warmup')
        card_out(shown)

        # ---- 0.a · The shared bumper with the Part's line from _Parts.md.
        squares = bumper_raster(self)
        flicker(self, squares)
        episode = bumper_title(self, squares, 'F', 1)
        thesis = Tex(r'\textit{Buyers decisions shape the demand curve}', color=CAPTION).scale(0.9)
        thesis.next_to(episode, DOWN, buff=0.55)
        self.play(FadeIn(thesis))
        self.pause('0.a')
        self.play(FadeOut(squares), FadeOut(episode), FadeOut(thesis))
        self.clear()

        # ---- 1.a · The episode's line under the title (no yellow note on this card), and the three topics, each with its question beneath it
        # in the narrator's grey sans (Taylor, 2026-11-30). In the old notes' order.
        head = title("The Consumer's Problem")
        context = subtitle(head, 'People choose the best bundle available to them.')
        TOPIC_SCALE, QUESTION_SCALE, TOPIC_GAP, NUMBER_GAP = 1.0, 0.7, 0.72, 0.35
        topics = (('Indifference Curves', 'How do I rank my options?'), ('The Budget Constraint', 'What can I afford?'),
                  ('The Optimal Bundle', 'What do I choose?'))
        plan = VGroup()
        for k, (topic, question) in enumerate(topics, start=1):
            name = Tex(topic).scale(TOPIC_SCALE)
            asks = Tex(rf'\textsf{{{question}}}', color=CAPTION).scale(QUESTION_SCALE).next_to(name, DOWN, buff=0.14, aligned_edge=LEFT)
            number = Tex(rf'{k}.', color=CAPTION).scale(TOPIC_SCALE).next_to(name, LEFT, buff=NUMBER_GAP)
            first = lambda m: m.family_members_with_points()[0]      # sit the numeral on the topic's baseline
            number.shift(UP * (first(name).get_bottom()[1] - first(number).get_bottom()[1]))
            plan.add(VGroup(number, name, asks))
        plan.arrange(DOWN, buff=TOPIC_GAP, aligned_edge=LEFT)
        for row in plan:                                   # the names share a left edge; the numbers hang left of it
            row.shift(RIGHT * (plan[0][1].get_left()[0] - row[1].get_left()[0]))
        # A small stylized graph right of each topic, arriving with it: three indifference curves, a budget
        # constraint, and the two meeting at one bundle. Drawn in a unit square, with the episode's colours.
        ICON_W, ICON_H, ICON_GAP = 1.35, 0.95, 0.9

        def icon(*marks):
            corner = np.array([-ICON_W / 2, -ICON_H / 2, 0])
            spot = lambda x, y: corner + RIGHT * x * ICON_W + UP * y * ICON_H
            frame = VMobject(stroke_color=MUTED, stroke_width=2).set_points_as_corners([spot(0, 1), spot(0, 0), spot(1, 0)])
            return VGroup(frame, *[mark(spot) for mark in marks])

        def bend(k):                                       # an indifference curve y = k / x, kept inside the square
            return lambda spot: polyline([spot(x, k / x) for x in np.geomspace(k / 0.95, 0.97, 30)], color=INDIFFERENCE, width=2.5)

        budget_mark = lambda spot: Line(spot(0, 0.8), spot(0.8, 0), color=BUDGET, stroke_width=2.5)
        bundle_mark = lambda spot: Dot(spot(0.4, 0.4), radius=0.05, color=INK)
        icons = VGroup(icon(bend(0.07), bend(0.16), bend(0.3)), icon(budget_mark), icon(budget_mark, bend(0.16), bundle_mark))
        icon_x = max(row[1].get_right()[0] for row in plan) + ICON_GAP + ICON_W / 2
        for row, picture in zip(plan, icons):
            picture.move_to([icon_x, row.get_center()[1], 0])
            row.add(picture)
        plan.move_to([0, BODY_MID, 0])
        self.play(FadeIn(head), FadeIn(context))
        self.play(LaggedStart(*[FadeIn(row) for row in plan], lag_ratio=0.4))
        self.pause('1.a')
        self.play(FadeOut(plan), FadeOut(head), FadeOut(context))

        # ---- The graph: good A across, good B up. Everything on it reads the two trackers.
        # Two square graphs, each fixed where it is made and never moved or stretched afterwards (the viewer re-runs
        # code when you step back, and axes that an animation had moved came back out of step with what was drawn on
        # them). `mid` places things on the centred one, used for the preference map; `at` places things on the one
        # centred in the left half, used from the properties list to the end. The picture slides from one to the
        # other once (2.e), as a copy; the axes themselves stay put.
        GRAPH_SIDE = 4.6

        def square_axes(origin):
            axes_here = style_axes([0, A_END, 10], [0, B_END, 10], x_length=GRAPH_SIDE, y_length=GRAPH_SIDE)
            axes_here.shift(origin - axes_here.c2p(0, 0))
            # The axes are named A and B, with no caption beside them (Taylor, 2026-11-30).
            names = (MathTex('B', color=INK).scale(0.8).next_to(axes_here.c2p(0, B_END), LEFT, buff=0.23),
                     MathTex('A', color=INK).scale(0.8).next_to(axes_here.c2p(A_END, 0), RIGHT, buff=0.2))
            return axes_here, names

        ax, (b_word, a_word) = square_axes(ORIGIN_POINT)
        at = lambda a, b: ax.c2p(a, b)
        frame = VGroup(ax, b_word, a_word)
        mid_ax, mid_names = square_axes(np.array([-GRAPH_SIDE / 2, ORIGIN_POINT[1], 0]))
        mid = lambda a, b: mid_ax.c2p(a, b)
        mid_frame = VGroup(mid_ax, *mid_names)
        divider = Line([DIVIDER_X, 2.0, 0], [DIVIDER_X, -3.0, 0], color=MUTED, stroke_width=1.5)

        budget = Line(at(0, 25), at(50, 0), color=BUDGET, stroke_width=CURVE_WIDTH).set_z_index(5)
        budget.add_updater(lambda m: m.put_start_and_end_on(at(0, b_intercept()), at(a_intercept(), 0)))
        b_number = DecimalNumber(25, num_decimal_places=0, color=BUDGET_TEXT).scale(NUMBER_SCALE)
        b_number.add_updater(lambda m: m.set_value(round(b_intercept(), 4)).next_to(at(0, b_intercept()), LEFT, buff=0.2))
        a_number = DecimalNumber(50, num_decimal_places=0, color=BUDGET_TEXT).scale(NUMBER_SCALE)
        a_number.add_updater(lambda m: m.set_value(round(a_intercept(), 4)).move_to(at(a_intercept(), 0) + DOWN * NUMBER_OFFSET))
        b_dot = Dot(at(0, 25), radius=DOT_RADIUS, color=BUDGET).set_z_index(6)
        b_dot.add_updater(lambda m: m.move_to(at(0, b_intercept())))
        a_dot = Dot(at(50, 0), radius=DOT_RADIUS, color=BUDGET).set_z_index(6)
        a_dot.add_updater(lambda m: m.move_to(at(a_intercept(), 0)))
        budget_word = Tex(r'\textsf{budget constraint}', color=BUDGET_TEXT).scale(0.6)
        budget_word.add_updater(lambda m: m.next_to(at(a_intercept() / 2, b_intercept() / 2), UR, buff=0.12))
        affordable = Polygon(at(0, 0), at(0, 25), at(50, 0), stroke_width=0, fill_color=BUDGET, fill_opacity=0.14).set_z_index(-2)
        affordable.add_updater(lambda m: m.set_points_as_corners(
            [at(0, 0), at(0, b_intercept()), at(a_intercept(), 0), at(0, 0)]))
        budget_parts = [budget, b_number, a_number, b_dot, a_dot]

        def given(text, color=INK):
            return MathTex(text, color=color).scale(ROW_SCALE)

        def givens(y, p_a):
            rows = VGroup(given(rf'Y = {y}'), given(rf'P_A = {p_a}'), given(rf'P_B = {PRICE_B}'))
            rows.arrange(DOWN, buff=ROW_GAP, aligned_edge=LEFT).move_to([PANEL_X, 1.25, 0])
            return rows

        given_rows = givens(INCOME, PRICE_A)
        given_names = VGroup(*[Tex(rf'\textsf{{{t}}}', color=CAPTION).scale(0.55) for t in ('income', 'price of A', 'price of B')])
        for name, row in zip(given_names, given_rows):
            name.next_to(row, RIGHT, buff=0.35)
        VGroup(given_rows, given_names).to_corner(UR, buff=0.45)      # the income and prices list sits in the upper right corner

        # ---- Indifference curves: B = level / A^1.5, clipped to the axes.
        def curve_points(k, place=None):
            a_low = max((k / B_END) ** (2 / 3), 0.5)
            return [(place or at)(a, k / a ** 1.5) for a in np.geomspace(a_low, A_END, 90)]

        def indifference(k, color=INDIFFERENCE, width=CURVE_WIDTH, place=None):
            return polyline(curve_points(k, place), color=color, width=width)

        def bundle(a, b, name, direction=UR, place=None):
            dot = Dot((place or at)(a, b), radius=DOT_RADIUS, color=INK).set_z_index(8)
            word = Tex(name, color=INK).scale(WORD_SCALE).next_to(dot, direction, buff=0.08)
            return VGroup(dot, word)

        def reading(a, b, color, place=None):
            at_ = place or at
            """A bundle's dashed guides to both axes and its two numbers."""
            return VGroup(DashedLine(at_(a, b), at_(a, 0), color=color, stroke_width=GUIDE_WIDTH).set_z_index(4),
                          DashedLine(at_(a, b), at_(0, b), color=color, stroke_width=GUIDE_WIDTH).set_z_index(4),
                          Tex(str(a), color=color).scale(NUMBER_SCALE).move_to(at_(a, 0) + DOWN * NUMBER_OFFSET),
                          Tex(str(b), color=color).scale(NUMBER_SCALE).next_to(at_(0, b), LEFT, buff=0.2))

        def differences(start, end, place=None):
            at_ = place or at
            """Bars just outside both axes from one bundle's quantities to the other's: green and +n for more,
            red and -n for less."""
            drop, reach, cap = at_(0, 0)[1] - 0.64, at_(0, 0)[0] - 0.84, 0.07
            sign = lambda change: (EFFICIENT, EFFICIENT, '+') if change > 0 else (RED, RED_TEXT, '-')
            line, text, mark = sign(end[0] - start[0])
            across = VGroup(Line([at_(start[0], 0)[0], drop, 0], [at_(end[0], 0)[0], drop, 0], color=line, stroke_width=3),
                            *[Line([at_(a, 0)[0], drop - cap, 0], [at_(a, 0)[0], drop + cap, 0], color=line, stroke_width=3)
                              for a in (start[0], end[0])])
            across.add(MathTex(rf'{mark}{abs(end[0] - start[0])}', color=text).scale(NUMBER_SCALE).next_to(across[0], DOWN, buff=0.1))
            line, text, mark = sign(end[1] - start[1])
            up = VGroup(Line([reach, at_(0, start[1])[1], 0], [reach, at_(0, end[1])[1], 0], color=line, stroke_width=3),
                        *[Line([reach - cap, at_(0, b)[1], 0], [reach + cap, at_(0, b)[1], 0], color=line, stroke_width=3)
                          for b in (start[1], end[1])])
            up.add(MathTex(rf'{mark}{abs(end[1] - start[1])}', color=text).scale(NUMBER_SCALE).next_to(up[0], LEFT, buff=0.1))
            return VGroup(across, up)

        # On the centred graph, the same helpers.
        mid_bundle = lambda *args, **more: bundle(*args, place=mid, **more)
        mid_reading = lambda *args: reading(*args, place=mid)
        mid_differences = lambda *args: differences(*args, place=mid)
        mid_indifference = lambda *args, **more: indifference(*args, place=mid, **more)

        # ---- 2.a · The old notes' bundle e, here 20 of A and 10 of B (Exercise F1's Q5 uses the same bundle), read on
        # both axes.
        F_BUNDLE, D_BUNDLE = (30, 20), (10, 5)
        head = title('Preference Map')
        context = subtitle(head, 'How do I rank my options?')
        e = mid_bundle(*E_BUNDLE, 'x')                          # the reference bundle, called x on screen, yellow throughout
        e.set_color(FOCUS)
        e_reading = mid_reading(*E_BUNDLE, INK)
        e_guides, e_numbers = e_reading[:2], e_reading[2:]   # white, like any bundle's, until the two areas arrive
        note = teaching('Preferences are a ranking of bundles.')
        self.play(FadeIn(head), FadeIn(context), FadeIn(mid_frame), FadeIn(e), FadeIn(note))
        self.play(FadeIn(e_reading))
        self.pause('2.a')

        # ---- 2.b.f · A second bundle, f, with its own numbers.
        f = mid_bundle(*F_BUNDLE, 'y')                          # called y on screen
        f_reading = mid_reading(*F_BUNDLE, INK)
        self.remove(note)
        note = teaching('Compare x with another bundle, y.')
        self.play(FadeIn(f), FadeIn(f_reading), FadeIn(note))
        self.pause('2.b.f')

        # ---- 2.b.more · What f has that e does not: +10 just outside each axis.
        more = mid_differences(E_BUNDLE, F_BUNDLE)
        self.remove(note)
        note = teaching('Bundle y has more of both goods.')
        self.play(FadeIn(more), FadeIn(note))
        self.pause('2.b.more')

        # ---- 2.b.property · The property that ranks them, as the line only. (A numbered list of properties beside
        # the graph was built and dropped on 2026-11-30: Taylor does not want them enumerated here.)
        self.remove(note)
        note = teaching('More is better, so y is preferred to x.')
        self.play(FadeIn(note))
        self.pause('2.b.property')

        # ---- 2.b.better · Every bundle with more of both: the green area.
        # The dashed lines through x, in two pairs: outward from x along the green area's edges, and inward from x to
        # the axes. When they arrive (2.b.better) they replace x's short white guides, and all four stay until the sweep.
        dashed = lambda start, end: DashedLine(mid(*start), mid(*end), color=MUTED, stroke_width=GUIDE_WIDTH).set_z_index(-1)
        cross_out = VGroup(dashed(E_BUNDLE, (E_BUNDLE[0], B_END)), dashed(E_BUNDLE, (A_END, E_BUNDLE[1])))
        cross_in = VGroup(dashed(E_BUNDLE, (E_BUNDLE[0], 0)), dashed(E_BUNDLE, (0, E_BUNDLE[1])))
        cross = VGroup(cross_out, cross_in).set_z_index(-1)   # the group itself too, or it is drawn over x's dot
        better = Polygon(mid(*E_BUNDLE), mid(E_BUNDLE[0], B_END), mid(A_END, B_END), mid(A_END, E_BUNDLE[1]),
                         stroke_width=0, fill_color=EFFICIENT, fill_opacity=0.16).set_z_index(-2)
        worse = Polygon(mid(0, 0), mid(0, E_BUNDLE[1]), mid(*E_BUNDLE), mid(E_BUNDLE[0], 0),
                        stroke_width=0, fill_color=RED, fill_opacity=0.22).set_z_index(-2)
        better_word = Tex(r'\textsf{preferred to x}', color=EFFICIENT).scale(0.6).move_to(mid(52, 30))
        worse_word = Tex(r'\textsf{worse}', color=RED_TEXT).scale(0.55).move_to(mid(7.5, 1.9))   # under d, clear of the dashed edge
        self.remove(note)
        note = teaching('Every bundle with more of both goods is preferred to x.')
        self.play(FadeOut(f_reading), FadeOut(more), FadeOut(e_guides), Create(cross), FadeIn(note))
        self.play(FadeIn(better), FadeIn(better_word), FadeOut(f[1]), f[0].animate.set_color(EFFICIENT))
        self.pause('2.b.better')

        # ---- 2.b.d · A third bundle, d, with its numbers.
        d = mid_bundle(*D_BUNDLE, 'z')                          # called z on screen
        d_reading = mid_reading(*D_BUNDLE, INK)
        self.remove(note)
        note = teaching('Now compare x with a bundle z.')
        self.play(FadeIn(d), FadeIn(d_reading), FadeIn(note))
        self.pause('2.b.d')

        # ---- 2.b.less · What d lacks: -10 and -5.
        less = mid_differences(E_BUNDLE, D_BUNDLE)
        self.remove(note)
        note = teaching('Bundle z has less of both goods, so x is preferred to z.')
        self.play(FadeIn(less), FadeIn(note))
        self.pause('2.b.less')

        # ---- 2.b · Every bundle with less of both: the red area.
        self.remove(note)
        note = teaching('Every bundle with less of both goods is worse than x.')
        self.play(FadeOut(d_reading), FadeOut(less), FadeIn(note))
        self.play(FadeIn(worse), FadeIn(worse_word), FadeOut(d[1]), d[0].animate.set_color(RED))
        self.pause('2.b')

        # ---- The rest of the preference map (Taylor, 2026-11-30): what about the bundles more is better cannot
        # rank? Take one, compare it with x by its numbers and by what it gains and gives up, then drop all of that
        # and colour the point by the preferences. Do the same for one on the other side of x's curve. Then more
        # bundles fade in already coloured, and after a pause the indifference curve through x fades in between
        # the two colours. x's curve is B = LOW / A^1.5, the family used for the rest of the episode.
        as_good_as_x = lambda a: LOW / a ** 1.5
        rank = lambda a, b: b / as_good_as_x(a)            # above 1: preferred to x; below 1: worse
        PREFERRED, WORSE = EFFICIENT, RED
        FIRST, SECOND = (10, 36), (10, 22)                 # both give up A for more B; x's curve passes between them

        # ---- 2.c.ask · The two regions more is better says nothing about.
        unknown = VGroup(Tex('?', color=FOCUS).move_to(mid(9, 22)), Tex('?', color=FOCUS).move_to(mid(52, 5)))
        self.remove(note)
        note = teaching('What about the bundles out here?')
        self.play(FadeOut(e_numbers), FadeOut(better_word), FadeOut(worse_word), FadeOut(f[0]), FadeOut(d[0]),
                  FadeIn(unknown), FadeIn(note))
        self.pause('2.c.ask')

        # ---- 2.c.first, 2.c.second · A white bundle with its numbers, x's numbers, and the two differences. On the
        # next press everything extra leaves and the point takes its colour, with no hold of its own, and the
        # sequence moves straight on: to the second bundle, just across x's curve from the first, and then to the
        # scatter.
        # Written out step by step, with every object made before the first hold: the viewer re-runs the code between
        # two holds when you step back, and a list filled in as a loop goes round is not there to index on a replay
        # (that raised "list index out of range" on 2026-11-30).
        colour_of = lambda spot: PREFERRED if rank(*spot) > 1 else WORSE
        first_dot = Dot(mid(*FIRST), radius=DOT_RADIUS, color=INK).set_z_index(8)
        second_dot = Dot(mid(*SECOND), radius=DOT_RADIUS, color=INK).set_z_index(8)
        first_numbers, first_trade = mid_reading(*FIRST, INK), mid_differences(E_BUNDLE, FIRST)
        second_numbers, second_trade = mid_reading(*SECOND, INK), mid_differences(E_BUNDLE, SECOND)
        # The third bundle is on x's curve, between the first two: 10 of A and 28.3 of B, read as 28 on the axis.
        THIRD_A, THIRD_SHOWN = FIRST[0], int(round(as_good_as_x(FIRST[0])))
        third_dot = Dot(mid(THIRD_A, as_good_as_x(THIRD_A)), radius=DOT_RADIUS, color=INK).set_z_index(8)
        third_numbers, third_trade = mid_reading(THIRD_A, THIRD_SHOWN, INK), mid_differences(E_BUNDLE, (THIRD_A, THIRD_SHOWN))
        picked = VGroup(first_dot, second_dot, third_dot)

        self.remove(note)
        note = teaching('This point has more of B but less of A. Do we prefer it to x?')
        self.play(FadeOut(unknown[0]), FadeIn(first_dot), FadeIn(first_numbers), FadeIn(e_numbers))
        self.play(FadeIn(first_trade), FadeIn(note))
        self.pause('2.c.first')

        self.remove(note)
        note = teaching('This one has less of B than the first. Do we prefer it to x?')
        self.play(FadeOut(first_numbers), FadeOut(first_trade), first_dot.animate.set_color(colour_of(FIRST)),
                  FadeIn(second_dot), FadeIn(second_numbers))
        self.play(FadeIn(second_trade), FadeIn(note))
        self.pause('2.c.second')

        # ---- 2.c.third · One in between the two: exactly as good as x. It turns blue, the curve's colour, as the
        # scatter arrives.
        self.remove(note)
        note = teaching('This one is in between the two. Do we prefer it to x?')
        self.play(FadeOut(second_numbers), FadeOut(second_trade), second_dot.animate.set_color(colour_of(SECOND)),
                  FadeIn(third_dot), FadeIn(third_numbers))
        self.play(FadeIn(third_trade), FadeIn(note))
        self.pause('2.c.third')

        # ---- 2.c.scatter · More bundles fade in, each already in its colour. The scatter is fixed by its seed; no
        # bundle sits within a sixth of x's curve or on top of another. The two shaded areas stay until the map (2.e).
        rng = np.random.default_rng(12)
        # One more bundle exactly as good as x, in the lower right (the third worked bundle is the one in the upper
        # left), and three placed by hand under the curve there, where it runs too close to the axis for the random
        # scatter to land.
        level_spots = [(40, as_good_as_x(40))]
        under_spots = [(33, 1.7), (47, 1.1), (58, 0.9)]
        spots, fixed = [], [E_BUNDLE, FIRST, SECOND, (THIRD_A, as_good_as_x(THIRD_A)), *level_spots, *under_spots]
        while len(spots) < 44:
            a, b = rng.uniform(3, 77), rng.uniform(2, 38)
            clear = all(np.linalg.norm(mid(a, b) - mid(*other)) > 0.34 for other in spots + fixed)
            if clear and abs(rank(a, b) - 1) > 1 / 6:
                spots.append((a, b))
        spots.sort(key=lambda spot: np.dot(mid(*spot), RIGHT + DOWN))   # they fade in from the upper left to the lower right
        spots += level_spots + under_spots
        spots.sort(key=lambda spot: np.dot(mid(*spot), RIGHT + DOWN))
        shade = lambda a, b: INDIFFERENCE if abs(rank(a, b) - 1) < 1e-6 else PREFERRED if rank(a, b) > 1 else WORSE
        crowd = VGroup(*[Dot(mid(a, b), radius=DOT_RADIUS * 0.85, color=shade(a, b)) for a, b in spots]).set_z_index(7)
        picked.set_z_index(8)                              # on the groups too, so the curve is drawn under every point
        e.set_z_index(9)
        self.remove(note)
        note = teaching('Every other bundle is preferred to x, worse than x, or just as good.')
        self.play(FadeOut(third_numbers), FadeOut(third_trade), FadeOut(e_numbers), FadeOut(unknown[1]),
                  third_dot.animate.set_color(INDIFFERENCE), FadeIn(note))
        self.play(LaggedStart(*[FadeIn(dot) for dot in crowd], lag_ratio=0.7), run_time=7.0)   # one by one
        self.pause('2.c.scatter')

        # ---- 2.d · The indifference curve through x fades in between the two colours.
        # The title becomes Indifference Curve and its definition is the subtitle; there is no yellow line on this hold.
        low_curve = mid_indifference(LOW).set_z_index(1)
        curve_head = title('Indifference Curve')
        curve_context = subtitle(curve_head, 'The bundles a buyer is indifferent between.')
        self.remove(note)
        self.play(FadeOut(head), FadeOut(context), FadeOut(e[1]), run_time=0.4)     # x's name leaves too
        self.play(FadeIn(curve_head), FadeIn(curve_context), FadeIn(low_curve), run_time=1.6)
        head, context = curve_head, curve_context
        self.pause('2.d')

        # ---- The properties of indifference curves, listed right of a divider, each with its own picture (Taylor,
        # 2026-11-30). The list carries the words, so only the last hold has a yellow line. The graph first slides left
        # so that the graph and the list are centred together; everything below is made after that move, because `at`
        # follows the axes.
        #   1. three well separated bundles, each on its own curve;
        #   2. more curves, green further out than x's and red further in, fainter near x's and stronger far from it;
        #   3. everything else leaves: x and one other bundle on x's curve, with what is given up and gained;
        #   4. a dashed curve crossing x's curve at x, with one bundle on it preferred to x and one worse.
        SLIDE = at(0, 0) - mid(0, 0)
        self.play(FadeOut(crowd), FadeOut(picked), FadeOut(better), FadeOut(worse), FadeOut(cross))
        travelling = mid_frame.copy()
        self.remove(mid_frame)
        self.add(travelling)
        self.play(VGroup(travelling, e[0], low_curve).animate.shift(SLIDE), run_time=1.0)
        self.remove(travelling)
        self.add(frame)

        DIVIDER_AT = 0.95                                  # the one divider, from here to the end of the episode
        LIST_LEFT, LIST_TOP, LIST_STEP = DIVIDER_AT + 0.45, 1.55, 0.66
        list_divider = Line([DIVIDER_AT, 2.0, 0], [DIVIDER_AT, -3.0, 0], color=MUTED, stroke_width=1.5)
        list_name = Tex(r'\textsf{Properties}', color=CAPTION).scale(0.7).move_to([LIST_LEFT, LIST_TOP, 0], aligned_edge=LEFT)
        properties = VGroup(*[Tex(text).scale(0.72) for text in (
            r'1.\ \ Every bundle is on one.', r'2.\ \ Further out is preferred.',
            r'3.\ \ They slope downward.', r'4.\ \ They cannot cross.')])
        for k, item in enumerate(properties):              # equal steps between baselines, whatever the letters' tails do
            item.move_to([LIST_LEFT, 0, 0], aligned_edge=LEFT)
            item.shift(UP * (LIST_TOP - 0.75 - k * LIST_STEP - item.family_members_with_points()[0].get_bottom()[1]))

        curve_at = lambda ratio, color=INDIFFERENCE, opacity=1.0: indifference(LOW * ratio, color=color).set_stroke(opacity=opacity).set_z_index(1)
        INNER, OUTER = 0.3, 3.0                            # the two curves of property 1, well clear of x's
        inner_curve, outer_curve = curve_at(INNER), curve_at(OUTER)
        on_curve = lambda ratio, a: Dot(at(a, LOW * ratio / a ** 1.5), radius=DOT_RADIUS, color=INK).set_z_index(8)
        inner_dot, outer_dot = on_curve(INNER, 9), on_curve(OUTER, 38)
        # Property 2's family: each ratio with its strength, strongest furthest from x's curve.
        worse_curves = VGroup(curve_at(0.6, WORSE, 0.35), curve_at(0.12, WORSE, 1.0))
        better_curves = VGroup(curve_at(1.7, PREFERRED, 0.35), curve_at(5.3, PREFERRED, 1.0))
        # Property 3: x and one other bundle on its curve, read on the axes, with the differences outside them.
        slope_dot = Dot(at(THIRD_A, as_good_as_x(THIRD_A)), radius=DOT_RADIUS, color=INK).set_z_index(8)
        slope_marks = VGroup(reading(THIRD_A, THIRD_SHOWN, INK), reading(*E_BUNDLE, INK), differences(E_BUNDLE, (THIRD_A, THIRD_SHOWN)))

        # Property 4: a flatter curve through x, above x's curve to its right and below it to its left, in even dashes.
        def even_dashes(points, dash=0.14, gap=0.10):
            """Dashes of one length along a path, measured on screen (a dashed path sampled by quantity bunches up)."""
            points = np.array(points)
            along = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(points, axis=0), axis=1))])
            where = lambda d: np.array([np.interp(d, along, points[:, k]) for k in range(3)])
            starts = np.arange(0, along[-1] - dash, dash + gap)
            return VGroup(*[polyline([where(d) for d in np.linspace(start, start + dash, 5)], color=CAPTION, width=CURVE_WIDTH)
                            for start in starts])

        CROSS_POWER = 0.6
        crossing_at = lambda a: E_BUNDLE[1] * (E_BUNDLE[0] / a) ** CROSS_POWER
        crossing = even_dashes([at(a, crossing_at(a)) for a in np.geomspace(4, A_END, 200)]).set_z_index(1)
        crossing_better = Dot(at(44, crossing_at(44)), radius=DOT_RADIUS, color=PREFERRED).set_z_index(8)
        crossing_worse = Dot(at(8, crossing_at(8)), radius=DOT_RADIUS, color=WORSE).set_z_index(8)

        # ---- 2.e · Property 1: three well separated bundles, each on its own indifference curve.
        self.play(Create(list_divider), FadeIn(list_name))
        self.play(FadeIn(inner_dot), FadeIn(outer_dot))
        self.play(Create(inner_curve), Create(outer_curve), FadeIn(properties[0]), run_time=1.4)
        self.pause('2.e')

        # ---- 2.e.further · Property 2: the curves take their colours and more arrive, stronger the further from x's.
        self.play(FadeOut(inner_dot), FadeOut(outer_dot),
                  inner_curve.animate.set_stroke(color=WORSE, opacity=0.65), outer_curve.animate.set_stroke(color=PREFERRED, opacity=0.65),
                  FadeIn(worse_curves), FadeIn(better_curves), FadeIn(properties[1]), run_time=1.4)
        self.pause('2.e.further')

        # ---- 2.e.slope · Property 3: everything else leaves. x and one other bundle on its curve: less of A, more of B.
        self.play(FadeOut(inner_curve), FadeOut(outer_curve), FadeOut(worse_curves), FadeOut(better_curves))
        self.play(FadeIn(slope_dot), FadeIn(slope_marks), FadeIn(properties[2]))
        self.pause('2.e.slope')

        # ---- 2.f · Property 4: a second curve through x would hold a bundle preferred to x and one worse than x.
        note = teaching('One is preferred to x and one is worse: they cannot be equally good.')
        self.play(FadeOut(slope_dot), FadeOut(slope_marks))
        self.play(Create(crossing), FadeIn(properties[3]), run_time=1.4)
        self.play(FadeIn(crossing_better, scale=2), FadeIn(crossing_worse, scale=2), FadeIn(note))
        self.pause('2.f')

        # ---- 2.f.exercise · The handout's Warmup (Taylor's idea, Claude's wording, marked in the handout): an
        # indifference curve with a different shape.
        shown = card_in('Warmup', SHOES, SHOES_QUESTIONS, extra=shoes_graph(), width='19em')
        self.pause('2.f.exercise')
        card_out(shown)

        self.play(*[FadeOut(m) for m in [e[0], low_curve, crossing, crossing_better, crossing_worse, list_name,
                                         properties, head, context, note]])
        divider = list_divider                             # the same divider carries on into the budget constraint

        # ---- 3.a · The budget constraint's givens: income and two prices.
        head = title('The Budget Constraint')
        context = subtitle(head, 'What can I afford?')
        note = teaching('You have an income to spend on two goods, each with a price.')
        self.play(FadeIn(head), FadeIn(context))           # same graph, same size, same divider as the preference map
        self.play(LaggedStart(*[FadeIn(VGroup(row, name)) for row, name in zip(given_rows, given_names)], lag_ratio=0.3), FadeIn(note))
        self.pause('3.a')

        # ---- The two ends of the budget constraint, one good at a time (Taylor, 2026-11-30). First spend only on B:
        # the spending line P_B B = Y; the income moves under the price, B = Y / P_B; the numbers fly in from the
        # givens above; it is solved; and the answer flies over to the B axis. Then the same for A. The full
        # equation comes later, with the line (3.d). Every object is made here, before the first hold.
        piece = lambda text, color=INK: MathTex(text, color=color).scale(ROW_SCALE)
        first_glyphs = lambda mob, count: VGroup(*mob.family_members_with_points()[:count])
        last_glyphs = lambda mob, count: VGroup(*mob.family_members_with_points()[-count:])

        def ratio(good, top_text, bottom_text, y, color=INK):
            """One row of the form good = top / bottom, as named pieces."""
            top, bottom = piece(top_text, color), piece(bottom_text, color)
            bar = Line(LEFT, RIGHT, color=INK, stroke_width=2).set_width(0.72)
            VGroup(top, bar, bottom).arrange(DOWN, buff=0.1)
            left = VGroup(piece(good), piece('=')).arrange(RIGHT, buff=0.14).next_to(bar, LEFT, buff=0.16)
            VGroup(left, top, bar, bottom).move_to([PANEL_X, y, 0])
            return dict(left=left, top=top, bar=bar, bottom=bottom)

        def one_good(good, price, price_text, answer):
            """The four rows for spending everything on one good. Each row stays as the next is written under it,
            so the algebra leaves its whole track on the panel."""
            all_on = VGroup(piece(price), piece(r'\cdot'), piece(good), piece('='), piece('Y')).arrange(RIGHT, buff=0.14)
            all_on.move_to([PANEL_X, 0.3, 0])
            symbols, numbers = ratio(good, 'Y', price, -0.5), ratio(good, '100', price_text, -1.5, BUDGET_TEXT)
            solved = VGroup(piece(good), piece('='), piece(answer, BUDGET_TEXT)).arrange(RIGHT, buff=0.14)
            solved.move_to([PANEL_X, -2.35, 0]).align_to(numbers['left'], LEFT)
            everything = VGroup(all_on, *symbols.values(), *numbers.values(), solved)
            return dict(all_on=all_on, symbols=symbols, numbers=numbers, solved=solved, everything=everything)

        b_rows = one_good('B', 'P_B', '4', '25')
        a_rows = one_good('A', 'P_A', '2', '50')           # A's end is reached by tracing the line; its algebra comes after (3.f)
        income_letter, income_number = first_glyphs(given_rows[0], 1), last_glyphs(given_rows[0], 3)
        price_b_letter, price_b_number = first_glyphs(given_rows[2], 2), last_glyphs(given_rows[2], 1)
        price_a_letter, price_a_number = first_glyphs(given_rows[1], 2), last_glyphs(given_rows[1], 1)
        for m in budget_parts:
            m.update()
        b_landing = Tex('25', color=BUDGET_TEXT).scale(NUMBER_SCALE).move_to(b_number)
        a_landing = Tex('50', color=BUDGET_TEXT).scale(NUMBER_SCALE).move_to(at(50, 0) + DOWN * NUMBER_OFFSET)

        # One good's rows, a step at a time. Each step only plays; the holds between them are written out in construct
        # as literal self.pause lines (holds inside a helper are not reliable in the viewer). Nothing is collected
        # here: every object was made above, so stepping back replays cleanly.
        def spend_all(rows, price_letter, axis_word, opening):
            """Row 1: price times quantity is the income, its letters arriving from where they already are on screen."""
            all_on = rows['all_on']
            self.play(TransformFromCopy(price_letter, all_on[0]), TransformFromCopy(axis_word, all_on[2]),
                      TransformFromCopy(income_letter, all_on[4]), FadeIn(all_on[1]), FadeIn(all_on[3]), FadeIn(opening), run_time=1.4)

        def divide(rows, opening):
            """Row 2: the income moves under the price."""
            all_on, symbols = rows['all_on'], rows['symbols']
            self.remove(opening)
            self.play(TransformFromCopy(all_on[2], symbols['left'][0]), TransformFromCopy(all_on[3], symbols['left'][1]),
                      TransformFromCopy(all_on[4], symbols['top']), TransformFromCopy(all_on[0], symbols['bottom']),
                      FadeIn(symbols['bar']), run_time=1.4)

        def income_in(rows):
            """Row 3 begins: the same row again, with the income flown in from the list."""
            symbols, numbers = rows['symbols'], rows['numbers']
            self.play(TransformFromCopy(symbols['left'], numbers['left']), TransformFromCopy(symbols['bar'], numbers['bar']),
                      TransformFromCopy(income_number, numbers['top']), run_time=1.4)

        def price_in(rows, price_number):
            self.play(TransformFromCopy(price_number, rows['numbers']['bottom']), run_time=1.4)

        def solve(rows):
            """Row 4: solved."""
            numbers, solved = rows['numbers'], rows['solved']
            self.play(TransformFromCopy(numbers['left'], VGroup(solved[0], solved[1])), FadeIn(solved[2]))

        def land(rows, landing, dot, number):
            """The answer flies over to its axis."""
            self.play(TransformFromCopy(rows['solved'][2], landing), FadeIn(dot), run_time=1.4)
            self.remove(landing)
            self.add(number)

        # The full equation, for 3.d, shown only after both ends are found: this buyer's numbers on one line, with a
        # bracket above each number naming what it is (P_A, P_B, Y). `filled` is the line; `equation` is the brackets.
        counted = lambda value, color=INK: DecimalNumber(value, num_decimal_places=0, color=color).scale(ROW_SCALE)
        filled = VGroup(counted(PRICE_A, BUDGET_TEXT), piece('A'), piece('+'), counted(PRICE_B, BUDGET_TEXT), piece('B'), piece('='),
                        counted(INCOME, BUDGET_TEXT))
        filled.arrange(RIGHT, buff=0.12).move_to([PANEL_X, -1.9, 0])
        filled[0].add_updater(lambda m: m.set_value(round(price_a.get_value(), 4)))      # the numbers follow the sliders
        filled[3].add_updater(lambda m: m.set_value(round(price_b.get_value(), 4)))
        filled[6].add_updater(lambda m: m.set_value(round(income.get_value(), 4)))
        filled[1].next_to(filled[0], RIGHT, buff=0.05)     # 2A and 4B read as products
        filled[4].next_to(filled[3], RIGHT, buff=0.05)

        def bracket_over(part, name):
            left, right, y = part.get_left()[0] - 0.05, part.get_right()[0] + 0.05, filled.get_top()[1] + 0.14
            mark = VMobject(stroke_color=CAPTION, stroke_width=2).set_points_as_corners(
                [[left, y, 0], [left, y + 0.1, 0], [right, y + 0.1, 0], [right, y, 0]])
            return VGroup(mark, MathTex(name, color=CAPTION).scale(0.6).next_to(mark, UP, buff=0.1))

        equation = VGroup(bracket_over(filled[0], 'P_A'), bracket_over(filled[3], 'P_B'), bracket_over(filled[6], 'Y'))

        # ---- 3.b.all … 3.b · Everything on B, a hold after every step.
        self.remove(note)
        note = teaching('Suppose all of the income is spent on B.')
        spend_all(b_rows, price_b_letter, b_word, note)
        self.pause('3.b.all')
        divide(b_rows, note)
        self.pause('3.b.divide')
        income_in(b_rows)                                  # the two numbers fly in on one press
        price_in(b_rows, price_b_number)
        self.pause('3.b.price')
        solve(b_rows)
        self.pause('3.b.solved')
        land(b_rows, b_landing, b_dot, b_number)
        self.pause('3.b')

        # ---- From the B end to a second bundle (Taylor, 2026-11-30): spend some on A, and spend what is left on B.
        # Buy 10 of A, shown on the horizontal axis; start the budget equation with B left blank; ask how much is
        # left for B and solve, every number flying in from where it already is and every row staying on the panel;
        # put that bundle on the graph, join it to the B end and show the two changes; then the whole line. No slope.
        # Everything is made here, before the first hold, under names no earlier section uses (the viewer keeps one
        # set of names for the whole episode, so a reused name would break an earlier section on a replay).
        BOUGHT_A, LEFT_B = 10, 20                          # 10 of A costs 20, leaving 80, which is 20 of B
        ten = Tex(str(BOUGHT_A), color=INK).scale(NUMBER_SCALE).move_to(at(BOUGHT_A, 0) + DOWN * NUMBER_OFFSET)
        ten_mark = Line(at(BOUGHT_A, 0) + DOWN * 0.08, at(BOUGHT_A, 0) + UP * 0.08, color=INK, stroke_width=3)
        blank = lambda: Rectangle(width=0.34, height=0.34, color=CAPTION, stroke_width=2)

        def line_of(parts, y):
            """A row of the equation from text pieces; None stands for the blank where B's quantity goes."""
            row = VGroup(*[blank() if part is None else piece(*part) if isinstance(part, tuple) else piece(part) for part in parts])
            return row.arrange(RIGHT, buff=0.14).move_to([PANEL_X, y, 0])

        red = lambda text: (text, BUDGET_TEXT)
        spend = line_of([red('2'), r'\times', '10', '+', red('4'), r'\times', None, '=', red('100')], 0.45)
        spent = line_of(['20', '+', red('4'), r'\times', None, '=', red('100')], -0.3)
        left_over = line_of([red('4'), r'\times', None, '=', '80'], -1.05)
        found = line_of(['B', '=', str(LEFT_B)], -1.8)
        bought_rows = VGroup(spend, spent, left_over, found)
        bought_dot = Dot(at(BOUGHT_A, LEFT_B), radius=DOT_RADIUS, color=BUDGET).set_z_index(8)     # red, a point on the budget
        bought_guides = VGroup(DashedLine(at(BOUGHT_A, LEFT_B), at(BOUGHT_A, 0), color=INK, stroke_width=GUIDE_WIDTH),
                               DashedLine(at(BOUGHT_A, LEFT_B), at(0, LEFT_B), color=INK, stroke_width=GUIDE_WIDTH)).set_z_index(4)
        twenty = Tex(str(LEFT_B), color=INK).scale(NUMBER_SCALE).next_to(at(0, LEFT_B), LEFT, buff=0.2)
        twenty_mark = Line(at(0, LEFT_B) + LEFT * 0.08, at(0, LEFT_B) + RIGHT * 0.08, color=INK, stroke_width=3)   # a tick, as at 10
        first_piece = Line(at(0, 25), at(BOUGHT_A, LEFT_B), color=BUDGET, stroke_width=CURVE_WIDTH).set_z_index(5)
        bought_trade = differences((0, 25), (BOUGHT_A, LEFT_B))    # +10 under the A axis, -5 beside the B axis
        # The slope, on the graph's side, as one line: the ratio of the two changes and what it equals in prices,
        # with no derivation (Taylor, 2026-11-30). Its numbers fly in from the bars and its letters from the list.
        slope_top, slope_bottom = piece('-5', RED_TEXT), piece('10', EFFICIENT)
        slope_bar = Line(LEFT, RIGHT, color=INK, stroke_width=2).set_width(0.6)
        VGroup(slope_top, slope_bar, slope_bottom).arrange(DOWN, buff=0.1)
        slope_name = piece(r'\text{slope} =').next_to(slope_bar, LEFT, buff=0.16)
        price_top, price_bottom = piece('P_A'), piece('P_B')
        price_bar = Line(LEFT, RIGHT, color=INK, stroke_width=2).set_width(0.6)
        VGroup(price_top, price_bar, price_bottom).arrange(DOWN, buff=0.1).next_to(slope_bar, RIGHT, buff=0.75)
        price_link = piece('= -').next_to(price_bar, LEFT, buff=0.14)
        slope = VGroup(slope_name, slope_top, slope_bar, slope_bottom, price_link, price_top, price_bar, price_bottom).move_to(at(46, 27))

        # The walk along the line (3.d.move, 3.d): one tracker for the quantity of A, in the scene, and everything on
        # the graph reading it. At 10 these look exactly like the still marks above, which they replace.
        walk = ValueTracker(BOUGHT_A)
        self.add(walk)
        walk_a = walk.get_value
        walk_b = lambda: 25 - walk_a() * PRICE_A / PRICE_B
        WALK_DROP, WALK_REACH, WALK_CAP = at(0, 0)[1] - 0.64, at(0, 0)[0] - 0.84, 0.07
        walk_dot = Dot(radius=DOT_RADIUS, color=BUDGET).set_z_index(8)
        walk_dot.add_updater(lambda m: m.move_to(at(walk_a(), walk_b())))
        walk_line = Line(at(0, 25), at(BOUGHT_A, LEFT_B), color=BUDGET, stroke_width=CURVE_WIDTH).set_z_index(5)
        walk_line.add_updater(lambda m: m.put_start_and_end_on(at(0, 25), at(walk_a(), walk_b())))
        walk_guides = VGroup(DashedLine(UP, DOWN, color=INK, stroke_width=GUIDE_WIDTH), DashedLine(UP, DOWN, color=INK, stroke_width=GUIDE_WIDTH)).set_z_index(4)
        walk_guides[0].add_updater(lambda m: redash(m, at(walk_a(), walk_b()), at(walk_a(), 0) + DOWN * 1e-4, INK))
        walk_guides[1].add_updater(lambda m: redash(m, at(walk_a(), walk_b()), at(0, walk_b()) + LEFT * 1e-4, INK))
        walk_a_number = DecimalNumber(BOUGHT_A, num_decimal_places=0, color=INK).scale(NUMBER_SCALE)
        walk_a_number.add_updater(lambda m: m.set_value(round(walk_a(), 4)).move_to(at(walk_a(), 0) + DOWN * NUMBER_OFFSET))
        walk_b_number = DecimalNumber(LEFT_B, num_decimal_places=0, color=INK).scale(NUMBER_SCALE)
        walk_b_number.add_updater(lambda m: m.set_value(round(walk_b(), 4)).next_to(at(0, walk_b()), LEFT, buff=0.2))
        gain_bar = VMobject(stroke_color=EFFICIENT, stroke_width=3)
        gain_bar.add_updater(lambda m: m.set_points_as_corners([
            [at(0, 0)[0], WALK_DROP + WALK_CAP, 0], [at(0, 0)[0], WALK_DROP - WALK_CAP, 0], [at(0, 0)[0], WALK_DROP, 0],
            [at(walk_a(), 0)[0], WALK_DROP, 0], [at(walk_a(), 0)[0], WALK_DROP + WALK_CAP, 0], [at(walk_a(), 0)[0], WALK_DROP - WALK_CAP, 0]]))
        gain_number = DecimalNumber(BOUGHT_A, num_decimal_places=0, color=EFFICIENT).scale(NUMBER_SCALE)
        gain_number.add_updater(lambda m: m.set_value(round(walk_a(), 4)).move_to([(at(0, 0)[0] + at(walk_a(), 0)[0]) / 2 + 0.08, WALK_DROP - 0.3, 0]))
        gain_sign = MathTex('+', color=EFFICIENT).scale(NUMBER_SCALE)
        gain_sign.add_updater(lambda m: m.next_to(gain_number, LEFT, buff=0.04))
        loss_bar = VMobject(stroke_color=RED, stroke_width=3)
        loss_bar.add_updater(lambda m: m.set_points_as_corners([
            [WALK_REACH - WALK_CAP, at(0, 25)[1], 0], [WALK_REACH + WALK_CAP, at(0, 25)[1], 0], [WALK_REACH, at(0, 25)[1], 0],
            [WALK_REACH, at(0, walk_b())[1], 0], [WALK_REACH - WALK_CAP, at(0, walk_b())[1], 0], [WALK_REACH + WALK_CAP, at(0, walk_b())[1], 0]]))
        loss_number = DecimalNumber(5, num_decimal_places=0, color=RED_TEXT).scale(NUMBER_SCALE)
        loss_number.add_updater(lambda m: m.set_value(round(25 - walk_b(), 4)).move_to([WALK_REACH - 0.34, (at(0, 25)[1] + at(0, walk_b())[1]) / 2, 0]))
        loss_sign = MathTex('-', color=RED_TEXT).scale(NUMBER_SCALE)
        loss_sign.add_updater(lambda m: m.next_to(loss_number, LEFT, buff=0.04))
        walk_bars = [gain_bar, gain_number, gain_sign, loss_bar, loss_number, loss_sign]
        # The two expenditures, in the math area, counting as the point moves: price times quantity for each good.
        def outlay(price_text, quantity, total, words, y):
            quantity_number, total_number = counted(0), counted(0)
            row = VGroup(piece(price_text, BUDGET_TEXT), piece(r'\times'), quantity_number, piece('='), total_number)
            quantity_number.set_value(99), total_number.set_value(100)        # laid out at its widest
            row.arrange(RIGHT, buff=0.14).move_to([PANEL_X, y, 0])
            quantity_number.add_updater(lambda m: m.set_value(round(quantity(), 4)))
            total_number.add_updater(lambda m: m.set_value(round(total(), 4)))
            name = Tex(rf'\textsf{{{words}}}', color=CAPTION).scale(0.5).next_to(row, DOWN, buff=0.14)
            return row, name

        outlay_a, outlay_a_name = outlay('2', walk_a, lambda: PRICE_A * walk_a(), 'spent on A', 0.75)
        outlay_b, outlay_b_name = outlay('4', walk_b, lambda: PRICE_B * walk_b(), 'spent on B', -0.45)
        outlays = VGroup(outlay_a, outlay_a_name, outlay_b, outlay_b_name)
        for row in (outlay_a, outlay_b):
            row[2].update(), row[4].update()
        walk_marks = [walk_guides, walk_a_number, walk_b_number, *walk_bars]
        for m in [walk_dot, walk_line, *walk_marks]:
            m.update()

        # ---- 3.c.buy · Spend some of the income on A: 10 of it, marked on the horizontal axis.
        note = teaching('Now spend some of the income on A.')
        self.play(FadeOut(b_rows['everything']), FadeIn(note))
        self.play(FadeIn(ten_mark), FadeIn(ten))
        self.pause('3.c.buy')

        # ---- 3.c.equation · The budget equation begins, with B's quantity left blank. Each number flies in from
        # where it already is: the prices and the income from the list, the 10 from the axis.
        self.remove(note)
        note = teaching('How much is left to spend on B?')
        self.play(TransformFromCopy(price_a_number, spend[0]), FadeIn(spend[1]), TransformFromCopy(ten, spend[2]), run_time=1.4)
        self.play(FadeIn(spend[3]), TransformFromCopy(price_b_number, spend[4]), FadeIn(spend[5]), FadeIn(spend[6]), run_time=1.2)
        self.play(FadeIn(spend[7]), TransformFromCopy(income_number, spend[8]), FadeIn(note), run_time=1.2)
        self.pause('3.c.equation')

        # ---- 3.c.spent · What the 10 of A cost.
        self.remove(note)
        self.play(TransformFromCopy(VGroup(spend[0], spend[1], spend[2]), spent[0]),
                  *[TransformFromCopy(spend[k + 2], spent[k]) for k in range(1, 7)], run_time=1.4)
        self.pause('3.c.spent')

        # ---- 3.c.left · What is left over for B.
        self.play(TransformFromCopy(VGroup(spent[0], spent[6]), left_over[4]),
                  *[TransformFromCopy(spent[k + 2], left_over[k]) for k in range(0, 4)], run_time=1.4)
        self.pause('3.c.left')

        # ---- 3.c.solved · Solved: the blank is B.
        self.play(TransformFromCopy(left_over[2], found[0]), TransformFromCopy(left_over[3], found[1]),
                  TransformFromCopy(VGroup(left_over[4], left_over[0]), found[2]), run_time=1.4)
        self.pause('3.c.solved')

        # ---- 3.c · That bundle on the graph: the 20 flies to the B axis and the point lands.
        self.play(TransformFromCopy(found[2], twenty), FadeIn(twenty_mark), run_time=1.4)
        self.play(Create(bought_guides), FadeIn(bought_dot))
        self.pause('3.c')

        # ---- 3.c.changes · Join it to the B end and show the two changes on the graph: more of A in green under
        # the axis, less of B in red beside it. Then the one slope line: the ratio of the changes, and the prices.
        note = teaching('More of A means less of B.')
        self.play(Create(first_piece), FadeIn(note))
        self.play(FadeIn(bought_trade))
        self.play(FadeIn(slope_name), FadeIn(slope_bar), TransformFromCopy(bought_trade[1][-1], slope_top),
                  TransformFromCopy(bought_trade[0][-1], slope_bottom), run_time=1.4)
        self.play(FadeIn(price_link), FadeIn(price_bar), TransformFromCopy(price_a_letter, price_top),
                  TransformFromCopy(price_b_letter, price_bottom), run_time=1.4)
        self.pause('3.c.changes')

        # ---- 3.d.move · Toward the whole line: the point moves on a little, the budget constraint is drawn behind
        # it, and the green and red differences grow with it. The still marks are swapped for the live ones first.
        self.remove(note, first_piece, bought_dot, bought_guides, bought_trade, ten, twenty)
        self.add(walk_line, walk_dot, *walk_marks)
        self.play(FadeOut(bought_rows), FadeOut(slope), FadeOut(ten_mark), FadeOut(twenty_mark), run_time=0.6)
        self.play(FadeIn(outlays))                         # what is spent on each good, counting with the point
        note = teaching('Buy more of A, and there is less left for B.')
        self.play(walk.animate.set_value(30), FadeIn(note), run_time=3.0, rate_func=smooth)
        self.pause('3.d.move')

        # ---- 3.d · The green and red differences fade; the point keeps its dashed guides and its two axis numbers
        # as it traces the rest of the budget constraint down to the A axis. There its A number is the 50, which turns
        # into the red intercept, and its B number, now zero, goes away with the guides. Then the full equation.
        self.remove(note)
        note = teaching('The budget constraint is every bundle that costs exactly your income.')
        budget_word.update()
        for m in walk_bars:
            m.clear_updaters()
        self.play(*[FadeOut(m) for m in walk_bars])
        self.play(walk.animate.set_value(50), run_time=2.4, rate_func=smooth)
        for m in (walk_line, walk_dot, walk_guides[0], walk_guides[1], walk_a_number, walk_b_number):
            m.clear_updaters()
        self.remove(walk_line, walk_dot)
        self.add(budget, a_dot)
        self.play(FadeOut(walk_guides), FadeOut(walk_b_number), FadeOut(walk_a_number), FadeIn(a_number), FadeIn(note))
        self.play(FadeIn(budget_word))
        self.pause('3.d.line')

        # ---- 3.d · The budget constraint as the sum of the two expenditures: each one flies down into the equation,
        # price and good, and the two totals into the income. Then its numbers are named.
        # Still copies do the flying. (A counting number as either end of a transform crashed the viewer on
        # 2026-11-30: "operands could not be broadcast together".) Each lands where its piece of the equation is, and
        # the real pieces then take their places.
        for m in (filled[0], filled[3], filled[6]):
            m.update()
        flying = [(piece('2', BUDGET_TEXT).move_to(outlay_a[0]), filled[0]), (piece('A').move_to(outlay_a[2]), filled[1]),
                  (piece('4', BUDGET_TEXT).move_to(outlay_b[0]), filled[3]), (piece('B').move_to(outlay_b[2]), filled[4])]
        self.add(*[mover for mover, _ in flying])
        self.play(*[mover.animate.move_to(target) for mover, target in flying], FadeIn(filled[2]), run_time=1.6)
        self.remove(*[mover for mover, _ in flying])
        self.add(filled[0], filled[1], filled[3], filled[4])
        total_a, total_b = piece('100', BUDGET_TEXT).move_to(outlay_a[4]), piece('0', BUDGET_TEXT).move_to(outlay_b[4])
        self.add(total_a, total_b)
        self.play(FadeIn(filled[5]), total_a.animate.move_to(filled[6]), total_b.animate.move_to(filled[6]).set_opacity(0), run_time=1.4)
        self.remove(total_a, total_b)
        self.add(filled[6])
        self.play(FadeIn(equation))
        self.pause('3.d')

        # ---- 3.e · The choice set: on or inside the line.
        self.remove(note)
        note = teaching('Any bundle on or inside the line is affordable: the choice set.')
        affordable.update()
        for row in (outlay_a, outlay_b):
            row[2].clear_updaters(), row[4].clear_updaters()
        self.play(FadeOut(outlays), FadeIn(affordable), FadeIn(note))
        self.pause('3.e')

        def ghost_budget():
            """The budget constraint as it stands, in grey, with its two intercept numbers: what stays behind when the
            line moves."""
            line = Line(at(0, b_intercept()), at(a_intercept(), 0), color=MUTED, stroke_width=2).set_z_index(-1)
            up = Tex(str(int(round(b_intercept()))), color=CAPTION).scale(NUMBER_SCALE).next_to(at(0, b_intercept()), LEFT, buff=0.2)
            across = Tex(str(int(round(a_intercept()))), color=CAPTION).scale(NUMBER_SCALE).move_to(at(a_intercept(), 0) + DOWN * NUMBER_OFFSET)
            return VGroup(line, up, across).set_z_index(-1)

        # ---- The changes (Taylor, 2026-11-30): the equation moves over to the graph side to leave the math area
        # free, and the list in the corner becomes three horizontal sliders centred in that area, one for each
        # number. Each number sits above its slider as "Y = 100" and travels along it with the knob.
        SLIDER_HALF = 1.7

        def slider(symbol, tracker, low, high, words, y):
            left, right = np.array([PANEL_X - SLIDER_HALF, y, 0]), np.array([PANEL_X + SLIDER_HALF, y, 0])
            track = Line(left, right, color=MUTED, stroke_width=3)
            # A bar closes the left end at zero; an arrowhead on the right shows the scale carries on.
            caps = VGroup(Line(left + DOWN * 0.08, left + UP * 0.08, color=MUTED, stroke_width=3),
                          Polygon(right + RIGHT * 0.2, right + UP * 0.09, right + DOWN * 0.09, color=MUTED, stroke_width=0,
                                  fill_color=MUTED, fill_opacity=1))
            where = lambda: left + (right - left) * (tracker.get_value() - low) / (high - low)
            start_mark = Dot(where(), radius=0.085, color=MUTED).set_z_index(4)       # stays where the value began
            knob = Dot(where(), radius=0.085, color=INK).set_z_index(5)
            knob.add_updater(lambda m: m.move_to(where()))
            letter, number = piece(symbol + ' =', BUDGET_TEXT), counted(tracker.get_value(), BUDGET_TEXT)     # the red of the equation's numbers
            label = VGroup(letter, number)

            def follow(m):
                number.set_value(round(tracker.get_value(), 4))
                number.next_to(letter, RIGHT, buff=0.12).set_y(letter.family_members_with_points()[0].get_center()[1])
                m.move_to(where() + UP * 0.42)
            label.add_updater(follow)
            follow(label)
            name = Tex(rf'\textsf{{{words}}}', color=CAPTION).scale(0.5).next_to(track, DOWN, buff=0.16)
            name.align_to(track, LEFT)                         # the words start at zero
            return dict(track=VGroup(track, caps, name, start_mark), knob=knob, label=label)

        income_slider = slider('Y', income, 0, 200, 'income', 0.85)
        price_a_slider = slider('P_A', price_a, 0, 8, 'price of A', -0.55)
        price_b_slider = slider('P_B', price_b, 0, 8, 'price of B', -1.95)
        all_sliders = (income_slider, price_a_slider, price_b_slider)
        slider_parts = VGroup(*[part for one in all_sliders for part in one.values()])
        NEW_PRICE_B = 5

        # ---- 3.f.all … 3.f · The equation crosses to the graph side, and with the math area free, the A end is worked
        # the way the B end was: the spending line with its letters flown in, the income under the price, the numbers
        # from the list, the answer, and the answer flown to the 50 already on the A axis.
        self.remove(note)
        self.play(FadeOut(budget_word), FadeOut(affordable), VGroup(filled, equation).animate.move_to(at(52, 31)), run_time=1.2)
        note = teaching('And if all of the income is spent on A?')
        spend_all(a_rows, price_a_letter, a_word, note)
        self.pause('3.f.all')
        divide(a_rows, note)
        self.pause('3.f.divide')
        income_in(a_rows)
        price_in(a_rows, price_a_number)
        self.pause('3.f.price')
        solve(a_rows)
        self.pause('3.f.solved')
        self.play(TransformFromCopy(a_rows['solved'][2], a_landing), run_time=1.4)
        self.remove(a_landing)                             # the 50 was already on the axis
        self.pause('3.f')

        # ---- 3.f.exercise · The handout's Q1, once the whole budget constraint and both intercepts are on the board
        # (moved here 2026-11-30: each card comes right after its idea, not a beat before).
        shown = card_in('Q1', NEVILLE,
                      [r'Set up Neville'"'"r's budget constraint with pumpkin pasties on the vertical axis and '
                       r'chocolate frogs on the horizontal axis. Clearly label the axes and intercepts.'])
        self.pause('3.f.exercise')
        card_out(shown)

        # ---- 3.g.sliders · A's rows leave, and the list comes down onto its sliders.
        self.play(FadeOut(a_rows['everything']))
        self.play(*[row.animate.move_to(one['label']).set_color(BUDGET_TEXT) for row, one in zip(given_rows, all_sliders)], FadeOut(given_names),     # turning red on the way
                 
                  *[FadeIn(one['track']) for one in all_sliders], *[FadeIn(one['knob']) for one in all_sliders], run_time=1.4)
        self.remove(*given_rows)
        self.add(*[one['label'] for one in all_sliders])
        self.pause('3.g.sliders')

        # ---- 3.g · Income rises to 140: a parallel shift. Then back.
        ghost = ghost_budget()
        self.add(ghost)
        self.play(income.animate.set_value(NEW_INCOME), run_time=ROLL_TIME, rate_func=smooth)
        note = teaching('More income shifts the budget constraint out, parallel to itself.')
        self.play(FadeIn(note))
        self.pause('3.g')
        self.remove(note)
        self.play(income.animate.set_value(INCOME), run_time=1.4, rate_func=smooth)

        # ---- 3.h · The price of A doubles: the line pivots around the B intercept. Then back.
        self.play(price_a.animate.set_value(NEW_PRICE_A), run_time=ROLL_TIME, rate_func=smooth)
        note = teaching('A higher price of A pivots the budget constraint in.')
        self.play(FadeIn(note))
        self.pause('3.h')
        self.remove(note)
        self.play(price_a.animate.set_value(PRICE_A), run_time=1.4, rate_func=smooth)

        # ---- 3.i · The price of B rises: the line pivots around the A intercept. Then back.
        self.play(price_b.animate.set_value(NEW_PRICE_B), run_time=ROLL_TIME, rate_func=smooth)
        note = teaching('A higher price of B pivots it in the other way.')
        self.play(FadeIn(note))
        self.pause('3.i')
        self.remove(note)
        self.play(price_b.animate.set_value(PRICE_B), run_time=1.4, rate_func=smooth)
        for m in (filled[0], filled[3], filled[6], *[one['knob'] for one in all_sliders], *[one['label'] for one in all_sliders]):
            m.clear_updaters()
        # The budget constraint stays on the board: it rides across with the axes into the next section (Taylor,
        # 2026-11-30). Its intercept dots and numbers leave with the maths side.
        self.play(*[FadeOut(m) for m in [ghost, b_dot, a_dot, b_number, a_number, slider_parts, filled, equation, divider, head, context]])
        # The knobs and labels were also added on their own, so they are taken off by name as well.
        self.remove(*[one['knob'] for one in all_sliders], *[one['label'] for one in all_sliders])

        def optimum_marks(place):
            """The optimal bundle's dashed guides, its two numbers and their names, on the graph `place` draws on."""
            marks = VGroup(DashedLine(UP, DOWN, color=BUNDLE, stroke_width=GUIDE_WIDTH),
                           DashedLine(UP, DOWN, color=BUNDLE, stroke_width=GUIDE_WIDTH)).set_z_index(4)
            marks[0].add_updater(lambda m: redash(m, place(best_a(), best_b()), place(best_a(), 0) + DOWN * 1e-4, BUNDLE))
            marks[1].add_updater(lambda m: redash(m, place(best_a(), best_b()), place(0, best_b()) + LEFT * 1e-4, BUNDLE))
            a_number = DecimalNumber(30, num_decimal_places=0, color=BUNDLE).scale(NUMBER_SCALE)
            a_number.add_updater(lambda m: m.set_value(round(best_a(), 4)).move_to(place(best_a(), 0) + DOWN * NUMBER_OFFSET))
            b_number = DecimalNumber(10, num_decimal_places=0, color=BUNDLE).scale(NUMBER_SCALE)
            b_number.add_updater(lambda m: m.set_value(round(best_b(), 4)).next_to(place(0, best_b()), LEFT, buff=0.2))
            a_word = MathTex('q_A^*', color=BUNDLE).scale(LABEL_SCALE)
            a_word.add_updater(lambda m: m.move_to(place(best_a(), 0) + DOWN * LABEL_OFFSET))
            b_word = MathTex('q_B^*', color=BUNDLE).scale(LABEL_SCALE)
            b_word.add_updater(lambda m: m.next_to(b_number, LEFT, buff=0.14))
            parts = [*marks, a_number, b_number, a_word, b_word]
            for m in parts:
                m.update()
            return marks, a_number, b_number, a_word, b_word, parts

        # ---- 4.a · The consumer's problem: the budget constraint alone. The argument (Taylor, 2026-11-29): pick a
        # bundle on the budget constraint, find the indifference curve through it, and there is a lens of bundles
        # between the curve and the budget constraint that are affordable and preferred. Pick one of those and do the
        # same. The lens closes at the tangency.
        head = title("The Consumer's Problem")
        context = subtitle(head, 'What do I choose?')
        note = teaching('Which bundle in the choice set is the best one?')
        # The graph moves to the centre for this section (Taylor, 2026-11-30): a copy of the left-half axes slides
        # across, the centred axes take over, and everything in the section is placed on them with `mid`. The budget
        # constraint does not change here, so it is drawn still.
        mid_budget = Line(mid(0, 25), mid(50, 0), color=BUDGET, stroke_width=CURVE_WIDTH).set_z_index(5)
        # No intercept dots or numbers in this section (Taylor, 2026-11-30): the bundle is the subject.
        # A still copy of the line takes the live one's place and slides with the axes; the centred one is swapped
        # in where it lands.
        crossing_budget = Line(at(0, 25), at(50, 0), color=BUDGET, stroke_width=CURVE_WIDTH).set_z_index(5)
        travelling = frame.copy()
        self.remove(frame, budget)
        self.add(travelling, crossing_budget)
        self.play(travelling.animate.shift(-SLIDE), crossing_budget.animate.shift(-SLIDE), FadeIn(head), FadeIn(context), run_time=1.0)
        self.remove(travelling, crossing_budget)
        self.add(mid_frame, mid_budget)
        self.play(FadeIn(note))
        self.pause('4.a')

        # ---- 4.b · Pick any bundle on the budget constraint: 6 of A and 22 of B, read on both axes. Every pick is at
        # whole numbers (even quantities of A), 8 of A further along each time: 6, 14, 22, then the optimum at 30.
        PICKS = (6, 14, 22, 30)
        spot = ValueTracker(PICKS[0])
        spot_b = lambda: on_budget(spot.get_value())
        spot_level = lambda: level(spot.get_value(), spot_b())
        choice = Dot(mid(PICKS[0], on_budget(PICKS[0])), radius=DOT_RADIUS + 0.01, color=BUNDLE).set_z_index(9)
        choice.add_updater(lambda m: m.move_to(mid(spot.get_value(), spot_b())))
        spot_guides = VGroup(DashedLine(UP, DOWN, color=BUNDLE, stroke_width=GUIDE_WIDTH),
                             DashedLine(UP, DOWN, color=BUNDLE, stroke_width=GUIDE_WIDTH)).set_z_index(4)
        spot_guides[0].add_updater(lambda m: redash(m, mid(spot.get_value(), spot_b()), mid(spot.get_value(), 0) + DOWN * 1e-4, BUNDLE))
        spot_guides[1].add_updater(lambda m: redash(m, mid(spot.get_value(), spot_b()), mid(0, spot_b()) + LEFT * 1e-4, BUNDLE))
        spot_a_number = DecimalNumber(PICKS[0], num_decimal_places=0, color=BUNDLE).scale(NUMBER_SCALE)
        spot_a_number.add_updater(lambda m: m.set_value(round(spot.get_value(), 4)).move_to(mid(spot.get_value(), 0) + DOWN * NUMBER_OFFSET))
        spot_b_number = DecimalNumber(22, num_decimal_places=0, color=BUNDLE).scale(NUMBER_SCALE)
        spot_b_number.add_updater(lambda m: m.set_value(round(spot_b(), 4)).next_to(mid(0, spot_b()), LEFT, buff=0.2))
        spot_parts = [*spot_guides, spot_a_number, spot_b_number]
        for m in spot_parts:
            m.update()
        self.remove(note)
        note = teaching('Is this arbitrary point on the budget constraint the best?')
        self.play(FadeIn(choice, scale=2.5), FadeIn(note))
        self.play(*[FadeIn(m) for m in spot_parts])
        self.pause('4.b')

        # ---- 4.c · The indifference curve that runs through it.
        live_curve = mid_indifference(spot_level(), width=CURVE_WIDTH + 1).set_z_index(4)
        live_curve.add_updater(lambda m: m.set_points_as_corners(curve_points(spot_level(), mid)))
        self.remove(note)
        note = teaching('There is an indifference curve that runs through it.')
        self.play(Create(live_curve), FadeIn(note), run_time=1.4)
        self.pause('4.c')

        # ---- 4.d · The lens: between the curve and the budget constraint, every bundle is affordable and preferred.
        def other_crossing():
            """Where the bundle's indifference curve meets the budget constraint a second time."""
            a0, k, top = spot.get_value(), spot_level(), best_a()
            low, high = (top, a_intercept() - 1e-6) if a0 < top else (1e-6, top)
            for _ in range(40):
                mid = (low + high) / 2
                above = level(mid, on_budget(mid)) > k
                if (a0 < top) == above:
                    low = mid
                else:
                    high = mid
            return (low + high) / 2

        def lens_points():
            a0, a1, k = spot.get_value(), other_crossing(), spot_level()
            if abs(a1 - a0) < 0.05:
                return [mid(a0, spot_b())] * 3
            return [mid(a, k / a ** 1.5) for a in np.linspace(a0, a1, 50)] + [mid(a0, spot_b())]

        lens = Polygon(*lens_points(), stroke_width=0, fill_color=EFFICIENT, fill_opacity=0.32).set_z_index(1)
        lens.add_updater(lambda m: m.set_points_as_corners(lens_points()))
        self.remove(note)
        note = teaching('Every bundle in this lens is affordable and preferred to our pick.')
        self.play(FadeIn(lens), FadeIn(note))
        self.pause('4.d')

        # ---- 4.e, 4.f, 4.g · Pick another bundle in the lens and compare the two (Taylor, 2026-11-30). Two curves are
        # in play at a time: the chosen bundle's in blue and the yellow candidate's in light grey. When the chosen
        # bundle moves to the candidate it leaves a thin blue curve and a blue dot behind, and each one left behind fades
        # further as the bundle moves on, so the curves furthest from the best one are the weakest. Two picks with
        # holds (14, then 22), and then the rest of the way to the tangency as one animation. The steps are written
        # out, not looped: every hold is its own line, and everything left behind is made here before the first hold.
        GAIN_DROP, LOSS_REACH, CAP = 0.64, 0.84, 0.07
        NEAR, FAR, FARTHEST = 0.75, 0.42, 0.2
        shadows = VGroup(*[mid_indifference(level(a, on_budget(a)), color=INDIFFERENCE, width=2) for a in PICKS[:-1]]).set_z_index(-1)
        shadow_dots = VGroup(*[Dot(mid(a, on_budget(a)), radius=DOT_RADIUS, color=INDIFFERENCE) for a in PICKS[:-1]]).set_z_index(7)

        def lens_pick(old_a, pick):
            """The yellow candidate at `pick` with its guides and numbers, the green and red differences from the
            chosen bundle at `old_a`, and the candidate's indifference curve in light grey."""
            old_b, new_b = int(round(on_budget(old_a))), int(round(on_budget(pick)))
            candidate = Dot(mid(pick, new_b), radius=DOT_RADIUS + 0.01, color=FOCUS).set_z_index(10)
            candidate_guides = VGroup(DashedLine(mid(pick, new_b), mid(pick, 0), color=FOCUS, stroke_width=GUIDE_WIDTH),
                                      DashedLine(mid(pick, new_b), mid(0, new_b), color=FOCUS, stroke_width=GUIDE_WIDTH)).set_z_index(4)
            candidate_numbers = VGroup(
                Tex(str(pick), color=FOCUS).scale(NUMBER_SCALE).move_to(mid(pick, 0) + DOWN * NUMBER_OFFSET),
                Tex(str(new_b), color=FOCUS).scale(NUMBER_SCALE).next_to(mid(0, new_b), LEFT, buff=0.2))
            gain_y, loss_x = mid(0, 0)[1] - GAIN_DROP, mid(0, 0)[0] - LOSS_REACH
            gain = VGroup(Line([mid(old_a, 0)[0], gain_y, 0], [mid(pick, 0)[0], gain_y, 0], color=EFFICIENT, stroke_width=3),
                          *[Line([mid(a, 0)[0], gain_y - CAP, 0], [mid(a, 0)[0], gain_y + CAP, 0], color=EFFICIENT, stroke_width=3)
                            for a in (old_a, pick)])
            gain_word = MathTex(rf'+{pick - old_a}', color=EFFICIENT).scale(NUMBER_SCALE).next_to(gain[0], DOWN, buff=0.1)
            loss = VGroup(Line([loss_x, mid(0, old_b)[1], 0], [loss_x, mid(0, new_b)[1], 0], color=RED, stroke_width=3),
                          *[Line([loss_x - CAP, mid(0, b)[1], 0], [loss_x + CAP, mid(0, b)[1], 0], color=RED, stroke_width=3)
                            for b in (old_b, new_b)])
            loss_word = MathTex(rf'-{old_b - new_b}', color=RED_TEXT).scale(NUMBER_SCALE).next_to(loss[0], LEFT, buff=0.1)
            curve = mid_indifference(level(pick, new_b), color=CAPTION, width=CURVE_WIDTH).set_z_index(3)
            return [candidate, candidate_guides, candidate_numbers], [gain, gain_word, loss, loss_word], curve

        # ---- 4.e · First pick in the lens: 14 of A. The bundle and its two differences arrive on one hold.
        one_candidate, one_compare, one_curve = lens_pick(PICKS[0], PICKS[1])
        self.remove(note)
        note = teaching('Do we prefer this new point on the lens?')
        self.play(*[FadeIn(m) for m in one_candidate], FadeIn(note))
        self.play(*[FadeIn(m) for m in one_compare])
        self.pause('4.e.compare')

        self.remove(note)
        note = teaching('Its indifference curve is further out, so this bundle is preferred.')
        self.play(Create(one_curve), FadeIn(note), run_time=1.4)
        self.pause('4.e.curve')

        # The chosen bundle moves to it, its blue curve with it; a thin blue curve and a blue dot stay where it was.
        self.remove(note)
        shadows[0].set_stroke(opacity=NEAR)
        shadow_dots[0].set_opacity(NEAR)
        self.add(shadows[0], shadow_dots[0])
        self.play(spot.animate.set_value(PICKS[1]), *[FadeOut(m) for m in one_candidate + one_compare + [one_curve]],
                  run_time=2.0, rate_func=smooth)
        note = teaching('Make it the chosen bundle and do the same again.')
        self.play(FadeIn(note))
        self.pause('4.e')

        # ---- 4.f · Second pick: 22 of A. The same three holds; the first curve left behind fades further.
        two_candidate, two_compare, two_curve = lens_pick(PICKS[1], PICKS[2])
        self.remove(note)
        note = teaching('Pick again in the lens, and compare.')
        self.play(*[FadeIn(m) for m in two_candidate], FadeIn(note))
        self.play(*[FadeIn(m) for m in two_compare])
        self.pause('4.f.compare')

        self.remove(note)
        note = teaching('Its indifference curve is further out again.')
        self.play(Create(two_curve), FadeIn(note), run_time=1.4)
        self.pause('4.f.curve')

        self.remove(note)
        shadows[1].set_stroke(opacity=NEAR)
        shadow_dots[1].set_opacity(NEAR)
        self.add(shadows[1], shadow_dots[1])
        self.play(spot.animate.set_value(PICKS[2]), *[FadeOut(m) for m in two_candidate + two_compare + [two_curve]],
                  shadows[0].animate.set_stroke(opacity=FAR), shadow_dots[0].animate.set_opacity(FAR),
                  run_time=2.0, rate_func=smooth)
        note = teaching('Each new curve is further out, and each lens is smaller.')
        self.play(FadeIn(note))
        self.pause('4.f')

        # ---- 4.g.tangent · The rest of the way in one animation: the bundle slides along the budget constraint until
        # the lens closes, and the curves left behind are weaker the further they are from the last one.
        self.remove(note)
        shadows[2].set_stroke(opacity=NEAR)
        shadow_dots[2].set_opacity(NEAR)
        self.add(shadows[2], shadow_dots[2])
        self.play(spot.animate.set_value(PICKS[3]),
                  shadows[0].animate.set_stroke(opacity=FARTHEST), shadow_dots[0].animate.set_opacity(FARTHEST),
                  shadows[1].animate.set_stroke(opacity=FAR), shadow_dots[1].animate.set_opacity(FAR),
                  run_time=3.0, rate_func=smooth)
        lens.clear_updaters()
        self.remove(lens)
        note = teaching('The lens closes where the curve just touches the budget constraint.')
        self.play(FadeIn(note))
        self.pause('4.g.tangent')

        # ---- 4.g · The optimal bundle, named on both axes. Its guides and numbers take over from the chosen bundle's.
        best_marks, best_a_number, best_b_number, best_a_word, best_b_word, best_parts = optimum_marks(mid)
        for m in spot_parts:
            m.clear_updaters()
        self.remove(note, *spot_parts)
        self.add(*best_marks, best_a_number, best_b_number)
        note = teaching('That is the optimal bundle: no affordable bundle is preferred to it.')
        self.play(FadeIn(best_a_word), FadeIn(best_b_word), FadeOut(shadows), FadeOut(shadow_dots), FadeIn(note))
        self.pause('4.g')

        # ---- 4.g.exercise · The handout's Q2.
        shown = card_in('Q2', NEVILLE,
                      [r'Drawing the highest indifference curve Neville can achieve, given the budget constraint in '
                       r'Q1. Label the solution to his Consumer'"'"r's Problem.'])
        self.pause('4.g.exercise')
        card_out(shown)

        # ---- 5.a.price · The price change on its own first (Taylor, 2026-11-30): one graph, still in the centre. The
        # price of A doubles, the budget constraint pivots in from a grey copy of where it was, and the optimal bundle
        # and its curve follow. Then the price goes back, and only after that does the second graph arrive and the
        # same change run again.
        for m in (live_curve, choice):
            m.clear_updaters()
        live_curve.add_updater(lambda m: m.set_points_as_corners(curve_points(level(best_a(), best_b()), mid)))
        choice.add_updater(lambda m: m.move_to(mid(best_a(), best_b())))
        mid_budget.add_updater(lambda m: m.put_start_and_end_on(mid(0, b_intercept()), mid(a_intercept(), 0)))
        # What stays behind (Taylor, 2026-11-30): the original budget constraint in grey, and on it the original
        # bundle, its dashed guides and its indifference curve. The moving bundle traces its path from there; the
        # trace is drawn from where the bundle is on each frame, so it is right after a jump to any hold.
        # Fixed numbers, not readings of the live optimum, so the marks are right from any hold.
        ORIGINAL_A, ORIGINAL_B = SHARE_A * INCOME / PRICE_A, (1 - SHARE_A) * INCOME / PRICE_B
        mid_ghost = VGroup(
            Line(mid(0, 25), mid(50, 0), color=MUTED, stroke_width=2),
            mid_indifference(level(ORIGINAL_A, ORIGINAL_B), color=MUTED, width=2),
            DashedLine(mid(ORIGINAL_A, ORIGINAL_B), mid(ORIGINAL_A, 0), color=CAPTION, stroke_width=GUIDE_WIDTH),
            DashedLine(mid(ORIGINAL_A, ORIGINAL_B), mid(0, ORIGINAL_B), color=CAPTION, stroke_width=GUIDE_WIDTH),
            Tex('30', color=CAPTION).scale(NUMBER_SCALE).move_to(mid(ORIGINAL_A, 0) + DOWN * NUMBER_OFFSET)).set_z_index(-1)
        mid_ghost_dot = Dot(mid(ORIGINAL_A, ORIGINAL_B), radius=DOT_RADIUS, color=CAPTION).set_z_index(7)
        # The bundle's own indifference curve drops to a blue halfway to grey (Taylor, 2026-11-30), so the
        # full blue is free for the line that traces out demand in the next scene.
        SOFT_BLUE = interpolate_color(ManimColor(INDIFFERENCE), ManimColor(CAPTION), 0.35)
        # No traced line in this first pass (Taylor, 2026-11-30): only what the price change does. Once the bundle has
        # moved, a red bracket under the axis spans the old and the new quantity of A, below the q_A^* label.
        NEW_A = SHARE_A * INCOME / NEW_PRICE_A
        drop_y = mid(0, 0)[1] - 1.07
        drop = VGroup(Line([mid(NEW_A, 0)[0], drop_y, 0], [mid(ORIGINAL_A, 0)[0], drop_y, 0], color=RED, stroke_width=3),
                      *[Line([mid(a, 0)[0], drop_y - 0.07, 0], [mid(a, 0)[0], drop_y + 0.07, 0], color=RED, stroke_width=3)
                        for a in (NEW_A, ORIGINAL_A)])
        drop_word = MathTex(rf'-{int(round(ORIGINAL_A - NEW_A))}', color=RED_TEXT).scale(NUMBER_SCALE).next_to(drop[0], RIGHT, buff=0.14)
        self.remove(note, head, context)
        head = title('Demand')
        context = subtitle(head, 'Change the price of A and follow the optimal bundle.')
        self.add(mid_ghost, mid_ghost_dot)
        self.play(FadeIn(head), FadeIn(context), live_curve.animate.set_stroke(color=SOFT_BLUE))
        self.play(price_a.animate.set_value(NEW_PRICE_A), run_time=ROLL_TIME, rate_func=smooth)
        note = teaching('The price of A doubles, and the buyer chooses less of A.')
        self.play(FadeIn(drop), FadeIn(drop_word), FadeIn(note))
        self.pause('5.a.price')

        # ---- 5.a.price.exercise · The handout's Q3, right after the price change it asks about.
        shown = card_in('Q3',
                      r'Surprisingly an unusual fungus blight in Columbia causes the price of chocolate frogs to double '
                      r'right before the winter holiday season.',
                      [r'On the graph, draw Neville'"'"r's budget constraint and optimal bundle from Q2, then the effect of the blight '
                       r'on his budget constraint. Show on the horizontal axis what happens to his optimal quantity of '
                       r'chocolate frogs.'])
        self.pause('5.a.price.exercise')
        card_out(shown)
        self.remove(note, drop, drop_word)
        self.play(price_a.animate.set_value(PRICE_A), run_time=1.4, rate_func=smooth)
        mid_budget.clear_updaters()
        self.remove(mid_ghost, mid_ghost_dot)

        # ---- The second graph, right of the divider: the optimal quantity of A against whatever is being changed.
        # The finished picture slides back to the left half, where the second graph has room beside it: a copy of the
        # centred axes travels with the still marks, and the fixed left-half axes, the live budget constraint and a
        # fresh set of optimum marks take over. Only then do the bundle and its curve start following the optimum.
        for m in (live_curve, choice, *best_parts):
            m.clear_updaters()
        travelling = mid_frame.copy()
        self.remove(mid_frame)
        self.add(travelling)
        self.play(VGroup(travelling, mid_budget, choice, live_curve, *best_parts).animate.shift(SLIDE), run_time=1.0)
        self.remove(travelling, mid_budget, *best_parts)
        for m in budget_parts:
            m.update()
        best_marks, best_a_number, best_b_number, best_a_word, best_b_word, best_parts = optimum_marks(at)
        # Only the line comes back: no intercept dots or red numbers from here on (Taylor, 2026-11-30).
        self.add(frame, budget, *best_parts)
        live_curve.add_updater(lambda m: m.set_points_as_corners(curve_points(level(best_a(), best_b()))))
        choice.add_updater(lambda m: m.move_to(at(best_a(), best_b())))
        SIDE_ORIGIN = np.array([3.35, BODY_MID - 1.75, 0])
        SIDE_W, SIDE_H, SIDE_Q = 3.6, 3.1, 60

        def side_graph(top, name, caption, good='A'):
            sx = style_axes([0, SIDE_Q, 10], [0, top, top / 7], x_length=SIDE_W, y_length=SIDE_H)
            sx.shift(SIDE_ORIGIN - sx.c2p(0, 0))
            words = VGroup(MathTex(name, color=INK).scale(0.7).next_to(sx.c2p(0, top), LEFT, buff=0.2),
                           Tex(rf'\textsf{{{caption}}}', color=CAPTION).scale(0.5).next_to(sx.c2p(0, top), RIGHT, buff=0.18),
                           MathTex(rf'q_{good}^*', color=INK).scale(0.7).next_to(sx.c2p(SIDE_Q, 0), RIGHT, buff=0.15))
            return sx, words

        def side_marks(sx, value, places=0):
            """The live point on the second graph with its guides and two rounded readings."""
            dot = Dot(radius=DOT_RADIUS, color=BUNDLE).set_z_index(9)
            dot.add_updater(lambda m: m.move_to(sx.c2p(best_a(), value())))
            drops = VGroup(DashedLine(UP, DOWN, color=BUNDLE, stroke_width=GUIDE_WIDTH), DashedLine(UP, DOWN, color=BUNDLE, stroke_width=GUIDE_WIDTH))
            drops[0].add_updater(lambda m: redash(m, sx.c2p(best_a(), value()), sx.c2p(best_a(), 0) + DOWN * 1e-4, BUNDLE))
            drops[1].add_updater(lambda m: redash(m, sx.c2p(best_a(), value()), sx.c2p(0, value()) + LEFT * 1e-4, BUNDLE))
            across = DecimalNumber(30, num_decimal_places=0, color=BUNDLE).scale(0.55)
            across.add_updater(lambda m: m.set_value(round(best_a(), 4)).next_to(sx.c2p(best_a(), 0), DOWN, buff=0.14))
            up = DecimalNumber(2, num_decimal_places=places, color=BUNDLE).scale(0.55)
            up.add_updater(lambda m: m.set_value(round(value(), 4)).next_to(sx.c2p(0, value()), LEFT, buff=0.14))
            parts = [dot, *drops, across, up]
            for m in parts:
                m.update()
            return parts

        def span(point_at, low, high, color):
            """A line drawn as the thing moves: the path of `point_at(v)` for every v from `low` to `high`, two
            trackers that the plays widen as the price or the income sweeps. The line is rebuilt from the trackers on
            every frame and remembers nothing itself, so it is right after a jump to any hold. (Until 2026-11-30 the
            line collected the points it had passed through; jumping between holds in the viewer left a stray
            chord across the curve.)"""
            line = VMobject(stroke_color=color, stroke_width=CURVE_WIDTH + 1).set_z_index(6)

            def draw(m):
                a, b = low.get_value(), high.get_value()
                values = np.linspace(a, b, 60) if b - a > 1e-6 else [a, a + 1e-6]
                m.set_points_as_corners([point_at(v) for v in values])
            line.add_updater(draw)
            draw(line)
            return line

        def sweep(tracker, target, low, high, run_time):
            """Roll the price or the income to `target`; the span's ends follow wherever it goes past them."""
            start, low_start, high_start = tracker.get_value(), low.get_value(), high.get_value()
            value = lambda alpha: start + (target - start) * smooth(alpha)
            self.play(UpdateFromAlphaFunc(tracker, lambda m, alpha: m.set_value(value(alpha))),
                      UpdateFromAlphaFunc(low, lambda m, alpha: m.set_value(min(low_start, value(alpha)))),
                      UpdateFromAlphaFunc(high, lambda m, alpha: m.set_value(max(high_start, value(alpha)))),
                      run_time=run_time, rate_func=linear)

        # ---- 5.a · Demand: at a price of 2 the optimal quantity is 30. That is one point on a second graph.
        demand_ax, demand_words = side_graph(7, 'P_A', 'price of A')
        demand_marks = side_marks(demand_ax, lambda: price_a.get_value(), places=1)   # the sweep ends at 1.5
        note = teaching('Put the price of A and the optimal quantity of A on a second graph.')
        # The indifference curve is already the soft blue: full blue is kept for the line being traced, so it reads
        # as the demand curve's colour on both graphs.
        self.play(GrowFromEdge(divider, UP), FadeIn(demand_ax), FadeIn(demand_words), FadeIn(note))
        self.play(*[FadeIn(m) for m in demand_marks])
        self.pause('5.a')

        # ---- 5.b · The price doubles again, now with the second graph. Two lines are drawn as it moves: the bundle's path on the left, the point's on the right.
        price_low, price_high = ValueTracker(PRICE_A), ValueTracker(PRICE_A)
        self.add(price_low, price_high)
        quantity_at_price = lambda price: SHARE_A * income.get_value() / price
        bundle_path = span(lambda price: at(quantity_at_price(price), best_b()), price_low, price_high, DEMAND)
        demand_curve = span(lambda price: demand_ax.c2p(quantity_at_price(price), price), price_low, price_high, DEMAND)
        self.remove(note)
        self.add(bundle_path, demand_curve)
        sweep(price_a, NEW_PRICE_A, price_low, price_high, 3.0)
        note = teaching('Price and quantity demanded of A trace a curve on the second graph.')
        self.play(FadeIn(note))
        self.pause('5.b')

        # ---- 5.c · Every price: up to 6, then all the way down to 1.5. The traced line on the right is demand.
        self.remove(note)
        sweep(price_a, 6, price_low, price_high, 1.6)
        sweep(price_a, 1.5, price_low, price_high, 5.0)
        demand_word = Tex('D', color=INK).scale(0.65).next_to(demand_ax.c2p(40, 1.5), UR, buff=0.08)
        note = teaching("Traced out over every price, that is the buyer's demand curve.")
        self.play(FadeIn(demand_word), FadeIn(note))
        self.pause('5.c')

        # ---- 5.d · Back to a price of 2. The second graph now has income on its vertical axis. One move (Taylor,
        # 2026-11-30): the demand graph, its title and its line fade out while the income graph, title and line fade
        # in, and the price rolls back underneath, all in a single play.
        for m in (bundle_path, demand_curve, *demand_marks):
            m.clear_updaters()
        leaving = [note, head, context, bundle_path, demand_curve, demand_word, demand_ax, demand_words, *demand_marks]
        engel_ax, engel_words = side_graph(175, 'Y', 'income')
        engel_marks = side_marks(engel_ax, lambda: income.get_value())
        head = title('Income')
        context = subtitle(head, 'Change income and follow the optimal bundle.')
        note = teaching('Now hold the prices fixed, and put income on the second graph.')
        self.play(*[FadeOut(m) for m in leaving], price_a.animate.set_value(PRICE_A),
                  FadeIn(head), FadeIn(context), FadeIn(engel_ax), FadeIn(engel_words), *[FadeIn(m) for m in engel_marks], FadeIn(note),
                  run_time=1.6, rate_func=smooth)
        self.pause('5.d')

        # ---- 5.e · Income rises by 40: more of both, and again two lines are drawn as it moves.
        income_low, income_high = ValueTracker(INCOME), ValueTracker(INCOME)
        self.add(income_low, income_high)
        bundle_at_income = lambda y: (SHARE_A * y / price_a.get_value(), (1 - SHARE_A) * y / PRICE_B)
        bundle_path = span(lambda y: at(*bundle_at_income(y)), income_low, income_high, TOTAL)
        engel_curve = span(lambda y: engel_ax.c2p(bundle_at_income(y)[0], y), income_low, income_high, TOTAL)
        self.remove(note)
        self.add(bundle_path, engel_curve)
        sweep(income, NEW_INCOME, income_low, income_high, 3.0)
        note = teaching('Income rises, and the buyer chooses more of both.')
        self.play(FadeIn(note))
        self.pause('5.e')

        # ---- 5.e.exercise · The handout's Q4, right after the income change it asks about.
        shown = card_in('Q4',
                      r'The holiday season saw an increase in demand for deliveries (his chosen career), leading him to '
                      r'earn an extra 40 galleons.',
                      [r'Use a graph to show what happened to Neville'"'"r's optimal consumption bundle in response to the surge '
                       r'during the holiday season. Both are normal goods, meaning demand increases with income.'])
        self.pause('5.e.exercise')
        card_out(shown)

        # ---- 5.f · Every income, down to 40 and back: the traced line on the right is the Engel curve.
        self.remove(note)
        sweep(income, 40, income_low, income_high, 4.0)
        sweep(income, INCOME, income_low, income_high, 2.4)
        engel_word = Tex(r'\textsf{Engel curve}', color=TOTAL).scale(0.55).next_to(engel_ax.c2p(42, 140), UP, buff=0.12)
        note = teaching('Traced out over every income, that is the Engel curve.')
        self.play(FadeIn(engel_word), FadeIn(note))
        self.pause('5.f')

        # ---- 5.g · Normal and inferior goods (Taylor, 2026-11-30). First the name for what the Engel curve just
        # showed: more income, more of A.
        self.remove(note)
        normal_word = Tex(r'\textsf{normal good}', color=CAPTION).scale(0.62).move_to(engel_ax.c2p(SIDE_Q / 2, 175) + UP * 0.55)
        note = teaching('More income, more of A: that makes A a normal good.')
        self.play(FadeIn(normal_word), FadeIn(note))
        self.pause('5.g')

        # ---- 5.h · The consumer's problem graph slides off the left edge and the Engel graph slides into the left
        # half; a second Engel graph arrives on the right for a different good, C. Still copies do the sliding: the
        # live marks and the axes they measure from are taken off the stage untouched, so a jump back to an earlier
        # hold finds them where they were.
        OVER = LEFT * 8.55
        left_still = VGroup(frame.copy(), *[m.copy() for m in (budget, live_curve, choice, bundle_path, divider, *best_parts)])
        normal_still = VGroup(*[m.copy() for m in (engel_ax, engel_words, engel_curve, engel_word, normal_word, *engel_marks)])
        for m in (*left_still, *normal_still):
            m.clear_updaters()
        self.remove(note, frame, budget, live_curve, choice, bundle_path, divider, *best_parts,
                    engel_ax, engel_words, engel_curve, engel_word, normal_word, *engel_marks)
        self.add(left_still, normal_still)

        other_ax, other_words = side_graph(175, 'Y', 'income', good='C')
        VGroup(other_ax, other_words).shift(LEFT * 1.85)
        other_divider = Line([0.2, 2.0, 0], [0.2, -3.0, 0], color=MUTED, stroke_width=1.5)
        inferior_word = Tex(r'\textsf{inferior good}', color=CAPTION).scale(0.62).move_to(other_ax.c2p(SIDE_Q / 2, 175) + UP * 0.55)
        other_income = ValueTracker(40)
        other_low, other_high = ValueTracker(40), ValueTracker(40)
        self.add(other_income, other_low, other_high)
        other_quantity = lambda y: 48 - 0.2 * y              # less of C at every higher income: 40 at 40, 20 at 140
        other_at = lambda: other_ax.c2p(other_quantity(other_income.get_value()), other_income.get_value())
        other_dot = Dot(radius=DOT_RADIUS, color=BUNDLE).set_z_index(9)
        other_dot.add_updater(lambda m: m.move_to(other_at()))
        other_drops = VGroup(DashedLine(UP, DOWN, color=BUNDLE, stroke_width=GUIDE_WIDTH), DashedLine(UP, DOWN, color=BUNDLE, stroke_width=GUIDE_WIDTH))
        other_drops[0].add_updater(lambda m: redash(m, other_at(), other_ax.c2p(other_quantity(other_income.get_value()), 0) + DOWN * 1e-4, BUNDLE))
        other_drops[1].add_updater(lambda m: redash(m, other_at(), other_ax.c2p(0, other_income.get_value()) + LEFT * 1e-4, BUNDLE))
        other_across = DecimalNumber(40, num_decimal_places=0, color=BUNDLE).scale(0.55)
        other_across.add_updater(lambda m: m.set_value(round(other_quantity(other_income.get_value()), 4)).next_to(
            other_ax.c2p(other_quantity(other_income.get_value()), 0), DOWN, buff=0.14))
        other_up = DecimalNumber(40, num_decimal_places=0, color=BUNDLE).scale(0.55)
        other_up.add_updater(lambda m: m.set_value(round(other_income.get_value(), 4)).next_to(other_ax.c2p(0, other_income.get_value()), LEFT, buff=0.14))
        other_marks = [other_dot, *other_drops, other_across, other_up]
        for m in other_marks:
            m.update()
        self.play(left_still.animate.shift(OVER), normal_still.animate.shift(OVER), run_time=1.4)
        self.remove(left_still)
        note = teaching('Now a different good, C, on its own graph.')
        self.play(FadeIn(other_divider), FadeIn(other_ax), FadeIn(other_words), FadeIn(inferior_word), FadeIn(note))
        self.play(*[FadeIn(m) for m in other_marks])
        self.pause('5.h')

        # ---- 5.i · Income rises and the buyer chooses less of C: its Engel curve slopes the other way.
        other_curve = span(lambda y: other_ax.c2p(other_quantity(y), y), other_low, other_high, TOTAL)
        self.remove(note)
        # Its label fades in as the trace starts, to the right of where the line will run.
        other_word = Tex(r'\textsf{Engel curve}', color=TOTAL).scale(0.55).next_to(other_ax.c2p(27, 112), RIGHT, buff=0.12)
        self.add(other_curve)
        self.play(FadeIn(other_word), run_time=0.5)
        sweep(other_income, 140, other_low, other_high, 4.0)
        note = teaching('More income, less of C: that makes C an inferior good.')
        self.play(FadeIn(note))
        self.pause('5.i')

        # ---- 6.a · Next time.
        self.remove(note)
        note = teaching('Next: where does income come from?')
        self.play(FadeIn(note))
        self.pause('6.a')
