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
        DIVIDER_X, PANEL_X = 2.0, 4.6
        BUNDLE = INK                                      # the bundle's dot, guides and numbers (the budget line is red)

        # The model, as one-line functions.
        INCOME, PRICE_A, PRICE_B = 100, 2, 4
        SHARE_A = 0.6                                     # the share of income spent on A
        A_END, B_END = 80, 40                             # the axes
        NEW_PRICE_A, NEW_INCOME = 4, 140                  # the exercise's blight and its delivery surge
        income, price_a = ValueTracker(INCOME), ValueTracker(PRICE_A)
        a_intercept = lambda: income.get_value() / price_a.get_value()
        b_intercept = lambda: income.get_value() / PRICE_B
        on_budget = lambda a: (income.get_value() - price_a.get_value() * a) / PRICE_B
        level = lambda a, b: b * a ** 1.5                 # one number per indifference curve: B = level / A^1.5
        best_a = lambda: SHARE_A * income.get_value() / price_a.get_value()
        best_b = lambda: (1 - SHARE_A) * income.get_value() / PRICE_B
        E_BUNDLE = (20, 10)                               # bundle e (the old notes' e, 10 and 10, moved right so 'worse' has room)
        LOW, BEST, HIGH = level(*E_BUNDLE), level(30, 10), level(42, 14) * 1.35

        teaching = lambda text: Tex(text, color=DEFINITION).scale(DEFINITION_SCALE).set_x(0).to_edge(DOWN, buff=DEFINITION_BOTTOM)

        # ---- Exercise cards, as E4's: the handout's own words (Exercise/Exercise_F1.md) over a covered stage.
        EXERCISE_SCALE, EXERCISE_HEADING_Y, EXERCISE_LEFT = 0.95, 2.95, 1.5
        EXERCISE_CONTEXT_SCALE, EXERCISE_CONTEXT_TOP = 0.84, 2.25
        EXERCISE_SETUP_GAP, EXERCISE_ITEM_INDENT = 0.65, 0.8
        EXERCISE_QUESTION_GAP, EXERCISE_MARKER_GAP = 0.22, 0.18

        def exercise_card(hold, name, setup, questions):
            """Cover the lesson with one of the handout's questions, in its own words, hold, then uncover.
            `setup` is the muted lead-in; `questions` are the white lines, lettered when there is more than one."""
            ground = Rectangle(width=config.frame_width, height=config.frame_height,
                               stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(100)
            label = Tex(rf'Exercise F1 \textbar{{}} {name}', color=DEFINITION).scale(EXERCISE_SCALE)
            label.to_edge(LEFT, buff=EXERCISE_LEFT).set_y(EXERCISE_HEADING_Y)
            context = Tex(r'\begin{minipage}{32em}\sffamily\raggedright ' + setup + r'\end{minipage}', color=CAPTION)
            context.scale(EXERCISE_CONTEXT_SCALE).to_edge(LEFT, buff=EXERCISE_LEFT).set_y(EXERCISE_CONTEXT_TOP, direction=UP)
            lines = VGroup(*[Tex(r'\begin{minipage}{27em}\raggedright ' + q + r'\end{minipage}', color=INK) for q in questions])
            lines.scale(EXERCISE_SCALE).arrange(DOWN, buff=EXERCISE_QUESTION_GAP, aligned_edge=LEFT)
            lettered = len(questions) > 1
            lines.to_edge(LEFT, buff=EXERCISE_LEFT + (EXERCISE_ITEM_INDENT if lettered else 0)).set_y(
                context.get_bottom()[1] - EXERCISE_SETUP_GAP, direction=UP)
            markers = VGroup(*[Tex(letter, color=INK).scale(EXERCISE_SCALE) for letter in ('a)', 'b)', 'c)')[:len(questions)]]) \
                if lettered else VGroup()
            for marker, line in zip(markers, lines):
                marker.next_to(line, LEFT, buff=EXERCISE_MARKER_GAP, aligned_edge=UP)
            card = VGroup(label, context, lines, markers).set_z_index(101)
            self.play(FadeIn(ground), run_time=0.4)
            self.play(FadeIn(card), run_time=0.4)
            self.pause(hold)
            self.play(FadeOut(card), run_time=0.3)
            self.play(FadeOut(ground), run_time=0.4)

        NEVILLE = (r'Neville works in the delivery industry and has 100 galleons to spend on pumpkin pasties '
                   r'which cost 4 galleons and chocolate frogs which cost 2 galleons.')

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

        # ---- 1.a · The plan: the choice set, the ranking, the choice.
        head = title("The Consumer's Problem")
        context = subtitle(head, 'One buyer, two goods.')
        plan = VGroup(Tex(r'1.\ \ What can I afford?'), Tex(r'2.\ \ What do I want?'), Tex(r'3.\ \ What do I choose?'))
        plan.arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([0, BODY_MID, 0])
        plan_names = VGroup(Tex(r'\textsf{the budget constraint}', color=BUDGET), Tex(r'\textsf{indifference curves}', color=INDIFFERENCE),
                            Tex(r'\textsf{the optimal bundle}', color=CAPTION)).scale(0.7)
        for name, line in zip(plan_names, plan):
            name.next_to(line, RIGHT, buff=0.5)
        VGroup(plan, plan_names).set_x(0)
        note = teaching('People choose the best bundle available to them.')
        self.play(FadeIn(head), FadeIn(context))
        self.play(LaggedStart(*[FadeIn(line) for line in plan], lag_ratio=0.4), FadeIn(note))
        self.play(LaggedStart(*[FadeIn(name) for name in plan_names], lag_ratio=0.4))
        self.pause('1.a')
        self.play(FadeOut(plan), FadeOut(plan_names), FadeOut(head), FadeOut(context), FadeOut(note))

        # ---- The graph: good A across, good B up. Everything on it reads the two trackers.
        ax = style_axes([0, A_END, 10], [0, B_END, 10], x_length=6.3, y_length=4.6)
        ax.shift(ORIGIN_POINT - ax.c2p(0, 0))
        at = lambda a, b: ax.c2p(a, b)
        b_word = MathTex('q_B', color=INK).scale(0.8).next_to(at(0, B_END), LEFT, buff=0.23)
        b_unit = Tex(r'\textsf{good B}', color=CAPTION).scale(0.55).next_to(at(0, B_END), RIGHT, buff=0.22)
        a_word = MathTex('q_A', color=INK).scale(0.8).next_to(at(A_END, 0), RIGHT, buff=0.2)
        a_unit = Tex(r'\textsf{good A}', color=CAPTION).scale(0.55).next_to(a_word, DOWN, buff=0.12)
        frame = VGroup(ax, b_word, b_unit, a_word, a_unit)
        divider = Line([DIVIDER_X, 2.0, 0], [DIVIDER_X, -3.0, 0], color=MUTED, stroke_width=1.5)

        budget = Line(at(0, 25), at(50, 0), color=BUDGET, stroke_width=CURVE_WIDTH).set_z_index(5)
        budget.add_updater(lambda m: m.put_start_and_end_on(at(0, b_intercept()), at(a_intercept(), 0)))
        b_number = DecimalNumber(25, num_decimal_places=0, color=BUDGET).scale(NUMBER_SCALE)
        b_number.add_updater(lambda m: m.set_value(round(b_intercept(), 4)).next_to(at(0, b_intercept()), LEFT, buff=0.2))
        a_number = DecimalNumber(50, num_decimal_places=0, color=BUDGET).scale(NUMBER_SCALE)
        a_number.add_updater(lambda m: m.set_value(round(a_intercept(), 4)).move_to(at(a_intercept(), 0) + DOWN * NUMBER_OFFSET))
        b_dot = Dot(at(0, 25), radius=DOT_RADIUS, color=BUDGET).set_z_index(6)
        b_dot.add_updater(lambda m: m.move_to(at(0, b_intercept())))
        a_dot = Dot(at(50, 0), radius=DOT_RADIUS, color=BUDGET).set_z_index(6)
        a_dot.add_updater(lambda m: m.move_to(at(a_intercept(), 0)))
        budget_word = Tex(r'\textsf{budget constraint}', color=BUDGET).scale(0.6)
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
        VGroup(given_rows, given_names).set_x(PANEL_X)

        # ---- 2.a · The budget constraint's givens: income and two prices.
        head = title('The Budget Constraint')
        context = subtitle(head, 'What can I afford?')
        note = teaching('You have an income of 100 to spend on two goods.')
        self.play(FadeIn(head), FadeIn(context), FadeIn(frame), GrowFromEdge(divider, UP))
        self.play(LaggedStart(*[FadeIn(VGroup(row, name)) for row, name in zip(given_rows, given_names)], lag_ratio=0.3), FadeIn(note))
        self.pause('2.a')

        # ---- 2.b · Spend it all on B: 100 / 4 = 25.
        work_b = given(r'\frac{Y}{P_B} = \frac{100}{4} = 25', BUDGET).move_to([PANEL_X, -0.55, 0])
        work_a = given(r'\frac{Y}{P_A} = \frac{100}{2} = 50', BUDGET).next_to(work_b, DOWN, buff=0.4)
        self.remove(note)
        note = teaching('Spend all of it on B and you can buy 25.')
        for m in budget_parts:
            m.update()
        self.play(FadeIn(work_b), FadeIn(note))
        self.play(FadeIn(b_dot), FadeIn(b_number))
        self.pause('2.b')

        # ---- 2.c · Spend it all on A: 100 / 2 = 50.
        self.remove(note)
        note = teaching('Spend all of it on A and you can buy 50.')
        self.play(FadeIn(work_a), FadeIn(note))
        self.play(FadeIn(a_dot), FadeIn(a_number))
        self.pause('2.c')

        # ---- 2.d · The line between them, and its equation in the old notes' form.
        equation = given(r'Y = P_A\, q_A + P_B\, q_B').move_to([PANEL_X, -0.45, 0])
        filled = given(r'100 = 2\, q_A + 4\, q_B', BUDGET).next_to(equation, DOWN, buff=0.35)
        self.remove(note)
        note = teaching('The budget constraint is every bundle that costs exactly your income.')
        budget_word.update()
        self.play(FadeOut(work_b), FadeOut(work_a), FadeIn(note))
        self.play(Create(budget), FadeIn(equation))
        self.play(FadeIn(filled), FadeIn(budget_word))
        self.pause('2.d')

        # ---- 2.e · The choice set: on or inside the line.
        self.remove(note)
        note = teaching('Any bundle on or inside the line is affordable. This is the choice set.')
        affordable.update()
        self.play(FadeIn(affordable), FadeIn(note))
        self.pause('2.e')

        # ---- 2.f · The slope: 20 more of A costs 10 of B.
        step = VGroup(Line(at(10, 20), at(30, 20), color=INK, stroke_width=GUIDE_WIDTH),
                      Line(at(30, 20), at(30, 10), color=INK, stroke_width=GUIDE_WIDTH)).set_z_index(6)
        step_run = MathTex('+20', color=INK).scale(0.55).next_to(step[0], UP, buff=0.08)
        step_rise = MathTex('-10', color=INK).scale(0.55).next_to(step[1], RIGHT, buff=0.08)
        slope = given(r'\text{slope} = -\frac{P_A}{P_B} = -\frac{1}{2}').next_to(filled, DOWN, buff=0.4)
        self.remove(note)
        note = teaching('To get more of A you give up some B. The prices set the trade-off.')
        self.play(FadeOut(budget_word), FadeOut(affordable), FadeIn(note))
        self.play(Create(step[0]), FadeIn(step_run))
        self.play(Create(step[1]), FadeIn(step_rise))
        self.play(FadeIn(slope))
        self.pause('2.f')
        self.play(FadeOut(step), FadeOut(step_run), FadeOut(step_rise))

        # ---- 2.f.exercise · The handout's Q1.
        exercise_card('2.f.exercise', 'Q1', NEVILLE,
                      [r'Start by drawing Neville'"'"r's budget constraint with pumpkin pasties on the vertical axis and '
                       r'chocolate frogs on the horizontal axis. Be sure to clearly label the axes and intercepts.'])

        def ghost_budget():
            line = Line(at(0, b_intercept()), at(a_intercept(), 0), color=MUTED, stroke_width=2).set_z_index(-1)
            return line

        def change(tracker, value, rows_now, run_time=ROLL_TIME):
            """Roll one tracker; the panel's givens are swapped for the new values as it moves."""
            new_rows = givens(*rows_now)
            new_rows.set_x(given_rows.get_x())
            for old, new in zip(given_rows, new_rows):
                new.align_to(old, LEFT)
            self.play(tracker.animate.set_value(value), *[Transform(old, new) for old, new in zip(given_rows, new_rows)],
                      run_time=run_time, rate_func=smooth)

        # ---- 2.g · Income rises to 140: a parallel shift. Then back.
        self.remove(note)
        ghost = ghost_budget()
        self.add(ghost)
        self.play(FadeOut(equation), FadeOut(filled), FadeOut(slope), run_time=0.5)
        change(income, NEW_INCOME, (NEW_INCOME, PRICE_A))
        note = teaching('More income shifts the budget constraint out. The slope stays the same.')
        self.play(FadeIn(note))
        self.pause('2.g')
        self.remove(note)
        change(income, INCOME, (INCOME, PRICE_A), run_time=1.4)

        # ---- 2.h · The price of A doubles: the line pivots around the B intercept. Then back.
        change(price_a, NEW_PRICE_A, (INCOME, NEW_PRICE_A))
        note = teaching('A higher price of A pivots the budget constraint in. The B intercept stays.')
        self.play(FadeIn(note))
        self.pause('2.h')
        self.remove(note)
        change(price_a, PRICE_A, (INCOME, PRICE_A), run_time=1.4)
        self.play(*[FadeOut(m) for m in [ghost, *budget_parts, given_rows, given_names, divider, head, context]])

        # ---- Indifference curves: B = level / A^1.5, clipped to the axes.
        def curve_points(k):
            a_low = max((k / B_END) ** (2 / 3), 0.5)
            return [at(a, k / a ** 1.5) for a in np.geomspace(a_low, A_END, 90)]

        def indifference(k, color=INDIFFERENCE, width=CURVE_WIDTH):
            return polyline(curve_points(k), color=color, width=width)

        def bundle(a, b, name, direction=UR):
            dot = Dot(at(a, b), radius=DOT_RADIUS, color=INK).set_z_index(8)
            word = Tex(name, color=INK).scale(WORD_SCALE).next_to(dot, direction, buff=0.08)
            return VGroup(dot, word)

        # ---- 3.a · The old notes' bundle e, here 20 of A and 10 of B (Exercise F1's Q5 uses the same bundle).
        head = title('Indifference Curves')
        context = subtitle(head, 'What do I want?')
        e = bundle(*E_BUNDLE, 'e')
        note = teaching('Preferences are a ranking of bundles. Start at a bundle e.')
        self.play(FadeIn(head), FadeIn(context), FadeIn(e), FadeIn(note))
        self.pause('3.a')

        # ---- 3.b · More is better: everything up and to the right is preferred, everything down and left is worse.
        cross = VGroup(DashedLine(at(E_BUNDLE[0], 0), at(E_BUNDLE[0], B_END), color=MUTED, stroke_width=GUIDE_WIDTH),
                       DashedLine(at(0, E_BUNDLE[1]), at(A_END, E_BUNDLE[1]), color=MUTED, stroke_width=GUIDE_WIDTH)).set_z_index(-1)
        better = Polygon(at(*E_BUNDLE), at(E_BUNDLE[0], B_END), at(A_END, B_END), at(A_END, E_BUNDLE[1]),
                         stroke_width=0, fill_color=EFFICIENT, fill_opacity=0.16).set_z_index(-2)
        worse = Polygon(at(0, 0), at(0, E_BUNDLE[1]), at(*E_BUNDLE), at(E_BUNDLE[0], 0),
                        stroke_width=0, fill_color=MUTED, fill_opacity=0.35).set_z_index(-2)
        better_word = Tex(r'\textsf{preferred to e}', color=EFFICIENT).scale(0.6).move_to(at(48, 27))
        worse_word = Tex(r'\textsf{worse}', color=CAPTION).scale(0.55).move_to(at(13.5, 8))
        f = bundle(30, 20, 'f')
        d = bundle(5, 2.5, 'd')
        self.remove(note)
        note = teaching('More is better: more of both beats e, and less of both is worse.')
        self.play(Create(cross), FadeIn(note))
        self.play(FadeIn(better), FadeIn(better_word), FadeIn(f))
        self.play(FadeIn(worse), FadeIn(worse_word), FadeIn(d))
        self.pause('3.b')

        # ---- 3.c · Up and to the left: less A, more B. Somewhere there is a bundle exactly as good as e.
        c_a, g_a = 10, 40
        c = bundle(c_a, LOW / c_a ** 1.5, 'c')
        g = bundle(g_a, LOW / g_a ** 1.5, 'g')
        unknown = VGroup(Tex('?', color=FOCUS).move_to(at(9, 25)), Tex('?', color=FOCUS).move_to(at(50, 5)))
        self.remove(note)
        note = teaching('Give up some A for more B: with just enough B, you are exactly as well off.')
        self.play(FadeIn(unknown), FadeIn(note))
        self.pause('3.c.ask')
        self.play(FadeOut(unknown[0]), FadeIn(c))
        self.play(FadeOut(unknown[1]), FadeIn(g))
        self.pause('3.c')

        # ---- 3.d · Connect every bundle as good as e: the indifference curve.
        low_curve = indifference(LOW)
        self.remove(note)
        note = teaching('An indifference curve shows the bundles a buyer is indifferent between.')
        self.play(FadeOut(better), FadeOut(better_word), FadeOut(worse), FadeOut(worse_word), FadeOut(cross), FadeIn(note))
        self.play(Create(low_curve), run_time=1.6)
        self.pause('3.d')

        # ---- 3.e · The preference map: a curve through every bundle, higher ones preferred.
        best_curve, high_curve = indifference(BEST), indifference(HIGH)
        self.remove(note)
        note = teaching('Every bundle is on an indifference curve. Curves further out are preferred.')
        self.play(FadeOut(c), FadeOut(g), FadeOut(d), FadeIn(note))
        self.play(Create(best_curve), run_time=1.2)
        self.play(Create(high_curve), run_time=1.2)
        self.pause('3.e')

        # ---- 3.f · Their properties, from the old notes: downward sloping, never crossing.
        self.remove(note)
        note = teaching('Indifference curves slope downward and cannot cross.')
        self.play(FadeIn(note))
        self.pause('3.f')

        # ---- 4.a · The consumer's problem: the budget constraint over the preference map.
        self.remove(note, head, context)
        head = title("The Consumer's Problem")
        context = subtitle(head, 'What do I choose?')
        note = teaching('Which bundle in the choice set is on the highest indifference curve?')
        for m in budget_parts:
            m.update()
        self.play(FadeOut(e), FadeOut(f), FadeIn(head), FadeIn(context), FadeIn(note))
        self.play(Create(budget), FadeIn(b_number), FadeIn(a_number), FadeIn(b_dot), FadeIn(a_dot))
        self.pause('4.a')

        # ---- 4.b · A bundle slides down the budget line; the indifference curve through it rises.
        spot = ValueTracker(6)
        spot_b = lambda: on_budget(spot.get_value())
        live_curve = indifference(level(6, on_budget(6)), width=CURVE_WIDTH + 1).set_z_index(4)
        live_curve.add_updater(lambda m: m.set_points_as_corners(curve_points(level(spot.get_value(), spot_b()))))
        choice = Dot(at(6, on_budget(6)), radius=DOT_RADIUS + 0.01, color=BUNDLE).set_z_index(9)
        choice.add_updater(lambda m: m.move_to(at(spot.get_value(), spot_b())))
        self.remove(note)
        note = teaching('Start at one bundle on the budget constraint and its indifference curve.')
        self.play(*[m.animate.set_stroke(opacity=0.3) for m in (low_curve, best_curve, high_curve)],  # the curve through the bundle is the bright one
                  FadeIn(choice), FadeIn(live_curve), FadeIn(note))
        self.pause('4.b.start')
        self.remove(note)
        self.play(spot.animate.set_value(30), run_time=3.2, rate_func=smooth)
        note = teaching('Moving along the budget constraint, we reach higher indifference curves.')
        self.play(FadeIn(note))
        self.pause('4.b')

        # ---- 4.c · Too far: the curve falls again.
        self.remove(note)
        self.play(spot.animate.set_value(44), run_time=2.4, rate_func=smooth)
        note = teaching('Keep going and we fall back to lower ones.')
        self.play(FadeIn(note))
        self.pause('4.c')

        # ---- 4.d · The optimal bundle: one point of tangency.
        best_marks = VGroup(
            DashedLine(at(30, 10), at(30, 0), color=BUNDLE, stroke_width=GUIDE_WIDTH),
            DashedLine(at(30, 10), at(0, 10), color=BUNDLE, stroke_width=GUIDE_WIDTH)).set_z_index(4)
        best_marks[0].add_updater(lambda m: m.put_start_and_end_on(at(best_a(), best_b()), at(best_a(), 0) + DOWN * 1e-4))
        best_marks[1].add_updater(lambda m: m.put_start_and_end_on(at(best_a(), best_b()), at(0, best_b()) + LEFT * 1e-4))
        best_a_number = DecimalNumber(30, num_decimal_places=0, color=BUNDLE).scale(NUMBER_SCALE)
        best_a_number.add_updater(lambda m: m.set_value(round(best_a(), 4)).move_to(at(best_a(), 0) + DOWN * NUMBER_OFFSET))
        best_b_number = DecimalNumber(10, num_decimal_places=0, color=BUNDLE).scale(NUMBER_SCALE)
        best_b_number.add_updater(lambda m: m.set_value(round(best_b(), 4)).next_to(at(0, best_b()), LEFT, buff=0.2))
        best_a_word = MathTex('q_A^*', color=BUNDLE).scale(LABEL_SCALE)
        best_a_word.add_updater(lambda m: m.move_to(at(best_a(), 0) + DOWN * LABEL_OFFSET))
        best_b_word = MathTex('q_B^*', color=BUNDLE).scale(LABEL_SCALE)
        best_b_word.add_updater(lambda m: m.next_to(best_b_number, LEFT, buff=0.14))
        best_parts = [*best_marks, best_a_number, best_b_number, best_a_word, best_b_word]
        for m in best_parts:
            m.update()
        self.remove(note)
        self.play(spot.animate.set_value(30), run_time=1.8, rate_func=smooth)
        note = teaching('The optimal bundle is where the budget touches the highest indifference curve.')
        self.play(*[FadeIn(m) for m in best_parts], FadeIn(note))
        self.pause('4.d')

        # ---- 4.d.exercise · The handout's Q2.
        exercise_card('4.d.exercise', 'Q2', NEVILLE,
                      [r'Add to the budget constraint graph from Q1 by drawing the highest indifference curve Neville '
                       r'can achieve. Be sure to label the solution to his Consumer'"'"r's Problem.'])

        # ---- 4.e.exercise · The handout's Q3, before the price change answers it.
        exercise_card('4.e.exercise', 'Q3',
                      r'Surprisingly an unusual fungus blight in Columbia causes the price of chocolate frogs to double '
                      r'right before the winter holiday season.',
                      [r'On the graph from Q1, draw the effect of the blight on Neville'"'"r's budget constraint. Show on the '
                       r'horizontal axis what happens to his optimal quantity of chocolate frogs.'])

        # ---- 5.a · The price of A doubles. The bundle and its curve now follow the optimum; grey ghosts stay behind.
        live_curve.clear_updaters()
        choice.clear_updaters()
        live_curve.add_updater(lambda m: m.set_points_as_corners(curve_points(level(best_a(), best_b()))))
        choice.add_updater(lambda m: m.move_to(at(best_a(), best_b())))

        def ghost_choice():
            return VGroup(ghost_budget(), indifference(level(best_a(), best_b()), color=MUTED, width=2).set_z_index(-1),
                          Dot(at(best_a(), best_b()), radius=DOT_RADIUS, color=MUTED).set_z_index(3),
                          Tex(str(int(round(best_a()))), color=CAPTION).scale(NUMBER_SCALE).move_to(at(best_a(), 0) + DOWN * LABEL_OFFSET))

        self.remove(note, head, context)
        head = title('A Change in Price')
        context = subtitle(head, 'The price of A doubles.')
        ghost = ghost_choice()
        self.play(FadeOut(low_curve), FadeOut(best_curve), FadeOut(high_curve),
                  FadeIn(head), FadeIn(context), GrowFromEdge(divider, UP), FadeIn(given_rows), FadeIn(given_names))
        self.add(ghost)
        change(price_a, NEW_PRICE_A, (INCOME, NEW_PRICE_A), run_time=3.0)
        note = teaching('When the price of A doubles, the optimal quantity of A falls from 30 to 15.')
        self.play(FadeIn(note))
        self.pause('5.a')

        # ---- 5.b · Two prices, two quantities: two points on this buyer's demand curve for A.
        inset = style_axes([0, 40, 10], [0, 6, 2], x_length=2.9, y_length=1.9)
        inset.move_to([PANEL_X, -1.25, 0])
        inset_words = VGroup(MathTex('P_A', color=INK).scale(0.6).next_to(inset.c2p(0, 6), LEFT, buff=0.15),
                             MathTex('q_A', color=INK).scale(0.6).next_to(inset.c2p(40, 0), RIGHT, buff=0.12))
        demand_points = VGroup(*[Dot(inset.c2p(q, p), radius=DOT_RADIUS, color=DEMAND) for q, p in ((30, 2), (15, 4))])
        demand_numbers = VGroup(
            MathTex('2', color=CAPTION).scale(0.5).next_to(inset.c2p(0, 2), LEFT, buff=0.12),
            MathTex('4', color=CAPTION).scale(0.5).next_to(inset.c2p(0, 4), LEFT, buff=0.12),
            MathTex('30', color=CAPTION).scale(0.5).next_to(inset.c2p(30, 0), DOWN, buff=0.12),
            MathTex('15', color=CAPTION).scale(0.5).next_to(inset.c2p(15, 0), DOWN, buff=0.12))
        demand_curve = polyline([inset.c2p(SHARE_A * INCOME / p, p) for p in np.linspace(1.5, 6, 40)], color=DEMAND, width=CURVE_WIDTH)
        demand_word = Tex('D', color=INK).scale(0.6).next_to(inset.c2p(40, 1.5), UR, buff=0.06)
        self.remove(note)
        note = teaching('Each price gives a quantity: these are two points on this buyer\'s demand for A.')
        self.play(FadeIn(inset), FadeIn(inset_words), FadeIn(note))
        self.play(FadeIn(demand_points[0]), FadeIn(demand_numbers[0]), FadeIn(demand_numbers[2]))
        self.play(FadeIn(demand_points[1]), FadeIn(demand_numbers[1]), FadeIn(demand_numbers[3]))
        self.play(Create(demand_curve), FadeIn(demand_word))
        self.pause('5.b')
        inset_parts = [inset, inset_words, demand_points, demand_numbers, demand_curve, demand_word]

        # ---- 5.b.exercise · The handout's Q4, before the income change answers it.
        exercise_card('5.b.exercise', 'Q4',
                      r'The holiday season saw an increase in demand for deliveries (his chosen career), leading him to '
                      r'earn an extra 40 galleons.',
                      [r'Use a graph to show what happened to Neville'"'"r's optimal consumption bundle in response to the surge '
                       r'during the holiday season. Both are normal goods, meaning demand increases with income.'])

        # ---- 5.c · Back to the first prices, then income rises by 40: more of both.
        self.remove(note, head, context)
        self.play(*[FadeOut(m) for m in inset_parts], FadeOut(ghost), run_time=0.6)
        change(price_a, PRICE_A, (INCOME, PRICE_A), run_time=1.4)
        head = title('A Change in Income')
        context = subtitle(head, 'Income rises by 40.')
        ghost = ghost_choice()
        self.add(ghost)
        self.play(FadeIn(head), FadeIn(context))
        change(income, NEW_INCOME, (NEW_INCOME, PRICE_A), run_time=3.0)
        note = teaching('With more income the buyer chooses more of both: both are normal goods.')
        self.play(FadeIn(note))
        self.pause('5.c')

        # ---- 6.a · Next time.
        self.remove(note)
        note = teaching('Next: where does income come from?')
        self.play(FadeIn(note))
        self.pause('6.a')
