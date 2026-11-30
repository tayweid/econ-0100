# maniml F2_Animation.py EpisodeF2
# Storyboard: F2_Notes.md. All lesson choreography stays in construct().
# Factor markets, joined to Episode F1's consumer's problem. The labor market: demand W = 45 - L/2, supply
# W = 15 + L/4, so 40 workers at a wage of 25. The buyer works 4 hours, so income is Y = 4W = 100, F1's income, and
# her problem is F1's: P_A = 2, P_B = 4, optimal bundle (30, 10). Demand for labor up by 30 (Exercise F2's Q2):
# 80 workers at 35, income 140, bundle (42, 14), F1's income change. Supply of labor down by 15 (Q3): 60 workers
# at 15, income 60, bundle (18, 6). Then, briefly, a goods market (asked for by Taylor, 2026-11-29): good A with supply
# P = 1 + Q/40 and demand P = 3 - Q/40, price 2; demand up by 4 doubles the price to 4, the budget constraint pivots in
# and the bundle is (15, 10), F1's price change.
# Built 2026-11-29 on the outline and storyboard in _archive/2026-11-29_rebuild/ (labor supply, labor demand as the
# value of the marginal product, equilibrium, the link to consumer choice) and on F1_Animation.py's right-hand graph.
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


class EpisodeF2(Scene):
    default_camera_config = {'fps': 15}

    def construct(self):
        self.camera.fps = 15
        BODY_TOP, BODY_BOTTOM = 2.4, -2.55
        BODY_MID = (BODY_TOP + BODY_BOTTOM) / 2
        DEFINITION_SCALE, DEFINITION_BOTTOM = 0.7443, 0.05
        NUMBER_SCALE, LABEL_SCALE, WORD_SCALE = 0.64, 0.60, 0.7
        NUMBER_OFFSET, LABEL_OFFSET = 0.32, 0.72
        ROW_SCALE = 0.72
        CURVE_WIDTH, GUIDE_WIDTH, DOT_RADIUS = 3, 2, 0.07
        ROLL_TIME = 3.0
        LABOR_ORIGIN = np.array([-6.5, BODY_MID - 2.25, 0])
        CHOICE_ORIGIN = np.array([1.75, BODY_MID - 2.25, 0])
        GRAPH_W, GRAPH_H = 4.9, 4.2
        DIVIDER_X = 0.45
        BUNDLE = INK

        # The model, as one-line functions. Two trackers shift the labor market's curves; everything reads them.
        HOURS, PRICE_A, PRICE_B, SHARE_A = 4, 2, 4, 0.6
        L_END, W_END, A_END, B_END = 100, 80, 80, 40
        DEMAND_UP, SUPPLY_DOWN = 30, -15
        demand_shift, supply_shift, goods_shift = ValueTracker(0), ValueTracker(0), ValueTracker(0)
        GOODS_UP = 4                                      # demand for good A up by 4: its price doubles, as in F1
        price_a = lambda: PRICE_A + goods_shift.get_value() / 2
        d, s = demand_shift.get_value, supply_shift.get_value
        demand_at = lambda L: 45 + d() - L / 2
        supply_at = lambda L: 15 + s() + L / 4
        workers = lambda: (30 + d() - s()) * 4 / 3
        wage = lambda: supply_at(workers())
        income = lambda: HOURS * wage()
        a_intercept, b_intercept = lambda: income() / price_a(), lambda: income() / PRICE_B
        best_a = lambda: SHARE_A * income() / price_a()
        best_b = lambda: (1 - SHARE_A) * income() / PRICE_B
        level = lambda a, b: b * a ** 1.5

        def redash(m, start, end, color):
            """Redraw a dashed guide between two points with dashes of the usual length. (Stretching one dashed line
            to a new length stretches its dashes too: long guides came out as a few long dashes and short ones as dots.)"""
            if np.linalg.norm(np.array(end) - np.array(start)) < 0.06:     # too short to dash: nothing to draw
                return m.become(Line(start, end, stroke_width=0))
            return m.become(DashedLine(start, end, color=color, stroke_width=GUIDE_WIDTH).set_z_index(4))

        teaching = lambda text: Tex(text, color=DEFINITION).scale(DEFINITION_SCALE).set_x(0).to_edge(DOWN, buff=DEFINITION_BOTTOM)

        # ---- Exercise cards, as F1's: the handout's own words (Exercise/Exercise_F2.md) over a covered stage.
        EXERCISE_SCALE, EXERCISE_HEADING_Y, EXERCISE_LEFT = 0.85, 3.1, 1.5
        EXERCISE_CONTEXT_SCALE, EXERCISE_CONTEXT_TOP = 0.76, 2.5
        EXERCISE_SETUP_GAP = 0.55
        MOLLY = (r'Molly Weasley recently started an hourly wage job as a Herbologist at a large Herbology firm and divides '
                 r'her income between Yorkshire puddings and roast beef sandwiches \textit{(both of which are normal goods)}. '
                 r'In each of the consumer'"'"r's problems below, show Yorkshire puddings on the horizontal axis and roast '
                 r'beef sandwiches on the vertical axis.')

        def exercise_text(name, question):
            label = Tex(rf'Exercise F2 \textbar{{}} {name}', color=DEFINITION).scale(EXERCISE_SCALE)
            label.to_edge(LEFT, buff=EXERCISE_LEFT).set_y(EXERCISE_HEADING_Y)
            context = Tex(r'\begin{minipage}{32em}\sffamily\raggedright ' + MOLLY + r'\end{minipage}', color=CAPTION)
            context.scale(EXERCISE_CONTEXT_SCALE).to_edge(LEFT, buff=EXERCISE_LEFT).set_y(EXERCISE_CONTEXT_TOP, direction=UP)
            line = Tex(r'\begin{minipage}{27em}\raggedright ' + question + r'\end{minipage}', color=INK).scale(EXERCISE_SCALE)
            line.to_edge(LEFT, buff=EXERCISE_LEFT).set_y(context.get_bottom()[1] - EXERCISE_SETUP_GAP, direction=UP)
            return VGroup(label, context, line)

        def card_in(name, question):
            """Cover the lesson with one of the handout's questions, in its own words, and return what was shown. The
            hold that follows is a literal self.pause in construct (a hold inside a helper is not reliable in the
            viewer), and card_out uncovers."""
            ground = Rectangle(width=config.frame_width, height=config.frame_height,
                               stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(100)
            card = exercise_text(name, question).set_z_index(101)
            self.play(FadeIn(ground), run_time=0.4)
            self.play(FadeIn(card), run_time=0.4)
            return ground, card

        def card_out(shown):
            self.play(FadeOut(shown[1]), run_time=0.3)
            self.play(FadeOut(shown[0]), run_time=0.4)

        # ---- 0.a · The shared bumper with the first takeaway from the old notes.
        squares = bumper_raster(self)
        flicker(self, squares)
        episode = bumper_title(self, squares, 'F', 2)
        thesis = Tex(r'\textit{Labor markets connect to consumer choice}', color=CAPTION).scale(0.9)
        thesis.next_to(episode, DOWN, buff=0.55)
        self.play(FadeIn(thesis))
        self.pause('0.a')
        self.play(FadeOut(squares), FadeOut(episode), FadeOut(thesis))
        self.clear()

        # ---- The consumer's problem, F1's graph on the right. It is built first: 1.a opens on it.
        cx = style_axes([0, A_END, 10], [0, B_END, 10], x_length=GRAPH_W, y_length=GRAPH_H)
        cx.shift(CHOICE_ORIGIN - cx.c2p(0, 0))
        ct = lambda a, b: cx.c2p(a, b)
        choice_frame = VGroup(                             # axes named A and B, no captions, as F1's
            cx, MathTex('B', color=INK).scale(0.8).next_to(ct(0, B_END), LEFT, buff=0.23),
            MathTex('A', color=INK).scale(0.8).next_to(ct(A_END, 0), RIGHT, buff=0.2))

        def curve_points(k):
            a_low = max((k / B_END) ** (2 / 3), 0.5)
            return [ct(a, k / a ** 1.5) for a in np.geomspace(a_low, A_END, 90)]

        budget = Line(ct(0, 25), ct(50, 0), color=BUDGET, stroke_width=CURVE_WIDTH).set_z_index(5)
        budget.add_updater(lambda m: m.put_start_and_end_on(ct(0, b_intercept()), ct(a_intercept(), 0)))
        b_number = DecimalNumber(25, num_decimal_places=0, color=BUDGET_TEXT).scale(NUMBER_SCALE)
        b_number.add_updater(lambda m: m.set_value(round(b_intercept(), 4)).next_to(ct(0, b_intercept()), LEFT, buff=0.2))
        a_number = DecimalNumber(50, num_decimal_places=0, color=BUDGET_TEXT).scale(NUMBER_SCALE)
        a_number.add_updater(lambda m: m.set_value(round(a_intercept(), 4)).move_to(ct(a_intercept(), 0) + DOWN * NUMBER_OFFSET))
        best_curve = polyline(curve_points(level(30, 10)), color=INDIFFERENCE, width=CURVE_WIDTH + 1).set_z_index(4)
        best_curve.add_updater(lambda m: m.set_points_as_corners(curve_points(level(best_a(), best_b()))))
        best_dot = Dot(ct(30, 10), radius=DOT_RADIUS + 0.01, color=BUNDLE).set_z_index(9)
        best_dot.add_updater(lambda m: m.move_to(ct(best_a(), best_b())))
        best_drops = VGroup(DashedLine(ct(30, 10), ct(30, 0), color=BUNDLE, stroke_width=GUIDE_WIDTH),
                            DashedLine(ct(30, 10), ct(0, 10), color=BUNDLE, stroke_width=GUIDE_WIDTH)).set_z_index(4)
        best_drops[0].add_updater(lambda m: redash(m, ct(best_a(), best_b()), ct(best_a(), 0) + DOWN * 1e-4, BUNDLE))
        best_drops[1].add_updater(lambda m: redash(m, ct(best_a(), best_b()), ct(0, best_b()) + LEFT * 1e-4, BUNDLE))
        best_a_number = DecimalNumber(30, num_decimal_places=0, color=BUNDLE).scale(NUMBER_SCALE)
        best_a_number.add_updater(lambda m: m.set_value(round(best_a(), 4)).move_to(ct(best_a(), 0) + DOWN * NUMBER_OFFSET))
        best_b_number = DecimalNumber(10, num_decimal_places=0, color=BUNDLE).scale(NUMBER_SCALE)
        best_b_number.add_updater(lambda m: m.set_value(round(best_b(), 4)).next_to(ct(0, best_b()), LEFT, buff=0.2))
        choice_parts = [budget, b_number, a_number, best_curve, best_dot, *best_drops, best_a_number, best_b_number]
        for m in choice_parts:
            m.update()

        # ---- 1.a · Last time: the optimal bundle, with income simply given.
        head = title("The Consumer's Problem")
        context = subtitle(head, 'Last time.')
        income_row = MathTex(r'Y = 100', color=BUDGET_TEXT).scale(ROW_SCALE).move_to([-3.6, 0.6, 0])
        income_name = Tex(r'\textsf{income}', color=CAPTION).scale(0.55).next_to(income_row, RIGHT, buff=0.3)
        price_rows = VGroup(MathTex(r'P_A = 2').scale(ROW_SCALE), MathTex(r'P_B = 4').scale(ROW_SCALE))
        price_rows.arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(income_row, DOWN, buff=0.3, aligned_edge=LEFT)
        note = teaching('Last time: an income, two prices, and the optimal bundle.')
        self.play(FadeIn(head), FadeIn(context), FadeIn(choice_frame), *[FadeIn(m) for m in choice_parts],
                  FadeIn(income_row), FadeIn(income_name), FadeIn(price_rows), FadeIn(note))
        self.pause('1.a')

        # ---- 1.b · The question for today.
        box = SurroundingRectangle(VGroup(income_row, income_name), buff=0.14, color=DEFINITION, stroke_width=2.5)
        self.remove(note)
        note = teaching('Where does income come from?')
        self.play(Create(box), FadeIn(note))
        self.pause('1.b')
        self.play(*[FadeOut(m) for m in [box, income_row, income_name, price_rows, choice_frame, *choice_parts, head, context, note]])

        # ---- 1.c · Two markets between households and firms: goods above, factors below.
        head = title('Factor Markets')
        context = subtitle(head, 'Households sell, firms buy.')

        def party(text, x):
            frame = RoundedRectangle(width=2.6, height=1.1, corner_radius=0.15, color=MUTED, stroke_width=2)
            return VGroup(frame, Tex(text).scale(0.8)).move_to([x, BODY_MID, 0])

        households, firms = party('Households', -4.2), party('Firms', 4.2)
        TOP_Y, BOTTOM_Y = BODY_MID + 1.55, BODY_MID - 1.55

        def flow(start, end, y, color):
            return Arrow([start, y, 0], [end, y, 0], color=color, stroke_width=3, buff=0, max_tip_length_to_length_ratio=0.04)

        goods_flow = VGroup(flow(2.9, -2.9, TOP_Y + 0.22, DEMAND), flow(-2.9, 2.9, TOP_Y - 0.22, GUIDE))
        goods_words = VGroup(Tex(r'\textsf{goods and services}', color=DEMAND).scale(0.6).next_to(goods_flow[0], UP, buff=0.1),
                             Tex(r'\textsf{spending}', color=GUIDE_TEXT).scale(0.6).next_to(goods_flow[1], DOWN, buff=0.1))
        goods_name = Tex('Goods Markets').scale(0.75).move_to([0, TOP_Y + 1.0, 0])
        factor_flow = VGroup(flow(-2.9, 2.9, BOTTOM_Y + 0.22, SUPPLY), flow(2.9, -2.9, BOTTOM_Y - 0.22, GUIDE))
        factor_words = VGroup(Tex(r'\textsf{labor}', color=SUPPLY).scale(0.6).next_to(factor_flow[0], UP, buff=0.1),
                              Tex(r'\textsf{wages}', color=GUIDE_TEXT).scale(0.6).next_to(factor_flow[1], DOWN, buff=0.1))
        factor_name = Tex('Factor Markets', color=DEFINITION).scale(0.75).move_to([0, BOTTOM_Y - 1.0, 0])
        note = teaching('In goods markets, households are the buyers and firms are the sellers.')
        self.play(FadeIn(head), FadeIn(context), FadeIn(households), FadeIn(firms))
        self.play(FadeIn(goods_name), *[GrowArrow(a) for a in goods_flow], FadeIn(goods_words), FadeIn(note))
        self.pause('1.c')

        # ---- 1.d · The factor market turns the roles around.
        self.remove(note)
        note = teaching('In factor markets the roles switch: households sell, and firms buy.')
        self.play(FadeIn(factor_name), *[GrowArrow(a) for a in factor_flow], FadeIn(factor_words), FadeIn(note))
        self.pause('1.d')
        self.play(*[FadeOut(m) for m in [households, firms, goods_flow, goods_words, goods_name, factor_flow, factor_words,
                                         factor_name, head, context, note]])

        # ---- The labor market, on the left.
        lx = style_axes([0, L_END, 20], [0, W_END, 20], x_length=GRAPH_W, y_length=GRAPH_H)
        lx.shift(LABOR_ORIGIN - lx.c2p(0, 0))
        lt = lambda L, W: lx.c2p(L, W)
        labor_frame = VGroup(
            lx, MathTex('W', color=INK).scale(0.8).next_to(lt(0, W_END), LEFT, buff=0.23),
            Tex(r'\textsf{wage}', color=CAPTION).scale(0.55).next_to(lt(0, W_END), RIGHT, buff=0.22),
            MathTex('L', color=INK).scale(0.8).next_to(lt(L_END, 0), RIGHT, buff=0.2))
        labor_frame.add(Tex(r'\textsf{workers}', color=CAPTION).scale(0.55).next_to(labor_frame[-1], DOWN, buff=0.12))

        def demand_ends():
            end = min(L_END, 2 * (45 + d()))
            return lt(0, 45 + d()), lt(end, demand_at(end))

        def supply_ends():
            start = max(0, -4 * (15 + s()))
            return lt(start, supply_at(start)), lt(L_END, supply_at(L_END))

        demand_line = Line(*demand_ends(), color=DEMAND, stroke_width=CURVE_WIDTH)
        demand_line.add_updater(lambda m: m.put_start_and_end_on(*demand_ends()))
        supply_line = Line(*supply_ends(), color=SUPPLY, stroke_width=CURVE_WIDTH)
        supply_line.add_updater(lambda m: m.put_start_and_end_on(*supply_ends()))
        demand_word = Tex('D', color=INK).scale(WORD_SCALE)
        demand_word.add_updater(lambda m: m.next_to(demand_ends()[1], UR, buff=0.1))
        supply_word = Tex('S', color=INK).scale(WORD_SCALE)
        supply_word.add_updater(lambda m: m.next_to(supply_ends()[1], UR, buff=0.1))
        wage_dot = Dot(lt(40, 25), radius=DOT_RADIUS, color=GUIDE).set_z_index(9)
        wage_dot.add_updater(lambda m: m.move_to(lt(workers(), wage())))
        wage_drops = VGroup(DashedLine(lt(40, 25), lt(40, 0), color=GUIDE, stroke_width=GUIDE_WIDTH),
                            DashedLine(lt(40, 25), lt(0, 25), color=GUIDE, stroke_width=GUIDE_WIDTH)).set_z_index(4)
        wage_drops[0].add_updater(lambda m: redash(m, lt(workers(), wage()), lt(workers(), 0) + DOWN * 1e-4, GUIDE))
        wage_drops[1].add_updater(lambda m: redash(m, lt(workers(), wage()), lt(0, wage()) + LEFT * 1e-4, GUIDE))
        wage_number = DecimalNumber(25, num_decimal_places=0, color=GUIDE_TEXT).scale(NUMBER_SCALE)
        wage_number.add_updater(lambda m: m.set_value(round(wage(), 4)).next_to(lt(0, wage()), LEFT, buff=0.2))
        wage_word = MathTex('W^*', color=GUIDE_TEXT).scale(LABEL_SCALE)
        wage_word.add_updater(lambda m: m.next_to(wage_number, LEFT, buff=0.14))
        workers_number = DecimalNumber(40, num_decimal_places=0, color=GUIDE_TEXT).scale(NUMBER_SCALE)
        workers_number.add_updater(lambda m: m.set_value(round(workers(), 4)).move_to(lt(workers(), 0) + DOWN * NUMBER_OFFSET))
        workers_word = MathTex('L^*', color=GUIDE_TEXT).scale(LABEL_SCALE)
        workers_word.add_updater(lambda m: m.move_to(lt(workers(), 0) + DOWN * LABEL_OFFSET))
        wage_parts = [wage_dot, *wage_drops, wage_number, wage_word, workers_number, workers_word]
        for m in [demand_line, supply_line, demand_word, supply_word, *wage_parts]:
            m.update()

        side = lambda *rows: VGroup(*rows).arrange(DOWN, buff=0.45).move_to([4.2, BODY_MID + 0.2, 0])
        divider = Line([DIVIDER_X, 2.0, 0], [DIVIDER_X, -3.0, 0], color=MUTED, stroke_width=1.5)

        # ---- 2.a · The supply of labor: households.
        head = title('The Labor Market')
        context = subtitle(head, 'The price is the wage.')
        note = teaching('At a higher wage, more people are willing to do the job.')
        self.play(FadeIn(head), FadeIn(context), FadeIn(labor_frame))
        self.play(Create(supply_line), FadeIn(supply_word), FadeIn(note))
        self.pause('2.a')

        # ---- 2.b · The demand for labor: firms.
        self.remove(note)
        note = teaching('At a lower wage, firms are willing to hire more workers.')
        self.play(Create(demand_line), FadeIn(demand_word), FadeIn(note))
        self.pause('2.b')

        # ---- 2.c · Derived demand: a worker is worth what the worker's output sells for.
        rule = side(Tex(r'\textsf{A firm hires one more worker when}', color=CAPTION).scale(0.6),
                    MathTex(r'P \times MP_L \;\geq\; W').scale(0.95),
                    Tex(r'\textsf{the price of its output}', color=CAPTION).scale(0.55),
                    Tex(r'\textsf{times the worker'"'"r's marginal product}', color=CAPTION).scale(0.55))
        rule[2].next_to(rule[1], DOWN, buff=0.35)
        rule[3].next_to(rule[2], DOWN, buff=0.12)
        demand_name = Tex(r'D = VMP$_L$', color=INK).scale(WORD_SCALE).next_to(lt(12, demand_at(12)), UR, buff=0.1)
        self.remove(note)
        note = teaching('The demand for labor is the value of what one more worker produces.')
        self.play(GrowFromEdge(divider, UP), FadeIn(rule), FadeIn(note))
        self.play(FadeOut(demand_word), FadeIn(demand_name))
        self.pause('2.c')

        # ---- 2.d · So the demand for labor moves with the output's price and the worker's productivity.
        self.remove(note)
        note = teaching('If what workers make is worth more, the demand for labor shifts up.')
        self.play(FadeIn(note))
        self.pause('2.d')

        # ---- 2.e · Equilibrium: the wage and the number of workers.
        self.remove(note)
        note = teaching('The market clears where supply meets demand.')
        self.play(FadeOut(rule), FadeOut(divider), FadeOut(demand_name), FadeIn(demand_word), FadeIn(note))
        self.play(*[FadeIn(m) for m in wage_parts])
        self.pause('2.e')

        # ---- 3.a · The link: the wage is the buyer's income. F1's graph returns on the right.
        def link(w, y):
            return MathTex(rf'Y = {w} \times {HOURS} = {y}', color=BUDGET_TEXT).scale(ROW_SCALE).move_to([4.3, 2.95, 0])

        link_row = link(25, 100)
        link_name = Tex(r'\textsf{income = wage $\times$ hours worked}', color=CAPTION).scale(0.55).next_to(link_row, UP, buff=0.12)
        self.remove(note, head, context)
        head = title('Linked Markets')
        context = subtitle(head, 'The wage is the income.')
        note = teaching('A worker\'s income is the wage times the hours worked.')
        for m in choice_parts:
            m.update()
        self.play(FadeIn(head), FadeIn(context), GrowFromEdge(divider, UP), FadeIn(link_row), FadeIn(link_name), FadeIn(note))
        self.play(FadeIn(choice_frame), FadeIn(budget), FadeIn(b_number), FadeIn(a_number))
        self.pause('3.a')

        # ---- 3.b · Her consumer's problem, exactly as last time.
        self.remove(note)
        note = teaching('That income sets her budget constraint and her optimal bundle.')
        self.play(*[FadeIn(m) for m in [best_curve, best_dot, *best_drops, best_a_number, best_b_number]], FadeIn(note))
        self.pause('3.b')

        # ---- 3.b.exercise · The handout's Q2, before the demand shift answers it.
        shown = card_in('Q2',
                      r'Use two graphs, one of the labor market and one of the consumer'"'"r's problem, to show what would '
                      r'happen to Molly'"'"r's choice of Yorkshire puddings after the discovery that a standard Herbology '
                      r'technique could cure previously untreatable magical maladies, raising the demand for Herbologists.')
        self.pause('3.b.exercise')
        card_out(shown)

        def ghosts(curve_ends, color=MUTED):
            """Grey copies of what is about to move: one labor curve, the wage, the budget constraint and the bundle."""
            return VGroup(
                Line(*curve_ends, color=color, stroke_width=2).set_z_index(-1),
                Dot(lt(workers(), wage()), radius=DOT_RADIUS, color=color).set_z_index(3),
                Line(ct(0, b_intercept()), ct(a_intercept(), 0), color=color, stroke_width=2).set_z_index(-1),
                polyline(curve_points(level(best_a(), best_b())), color=color, width=2).set_z_index(-1),
                Dot(ct(best_a(), best_b()), radius=DOT_RADIUS, color=color).set_z_index(3))

        def shift(tracker, value, w, y, run_time=ROLL_TIME):
            """Roll one curve; the link's wage and income are swapped for the new values as it moves."""
            self.play(tracker.animate.set_value(value), Transform(link_row, link(w, y)), run_time=run_time, rate_func=smooth)

        # ---- 3.c · The demand for labor shifts up by 30: 80 workers at a wage of 35.
        self.remove(note)
        ghost = ghosts(demand_ends())
        self.add(ghost)
        shift(demand_shift, DEMAND_UP, 35, 140)
        note = teaching('The demand for labor shifts up, and the wage rises.')
        self.play(FadeIn(note))
        self.pause('3.c')

        # ---- 3.d · Read across: income, the budget constraint, the bundle.
        self.remove(note)
        note = teaching('Income rises, so the budget constraint shifts out: more of both goods.')
        self.play(FadeIn(note))
        self.pause('3.d')

        # ---- 3.d.exercise · The handout's Q3, before the supply shift answers it.
        shown = card_in('Q3',
                      r'Use two graphs, one of the labor market and one of the consumer'"'"r's problem, to show what would '
                      r'happen to Molly'"'"r's choice of Yorkshire puddings following the release of a blockbuster wizarding '
                      r'film that glamorized the adventurous and mystical aspects of Herbology, with a dramatic rise in the '
                      r'popularity of the profession among young witches and wizards.')
        self.pause('3.d.exercise')
        card_out(shown)

        # ---- 3.e · Back to the start, then the supply of labor shifts down by 15: 60 workers at a wage of 15.
        self.remove(note)
        self.play(FadeOut(ghost), run_time=0.5)
        shift(demand_shift, 0, 25, 100, run_time=1.4)
        ghost = ghosts(supply_ends())
        self.add(ghost)
        shift(supply_shift, SUPPLY_DOWN, 15, 60)
        note = teaching('More people want the job: labor supply shifts down and the wage falls.')
        self.play(FadeIn(note))
        self.pause('3.e')

        # ---- 3.f · Read across again.
        self.remove(note)
        note = teaching('Income falls, so the budget constraint shifts in: less of both goods.')
        self.play(FadeIn(note))
        self.pause('3.f')

        # ---- 4.a · A goods market takes the labor market's place: the other number in the budget constraint is a price.
        self.remove(note)
        self.play(FadeOut(ghost), run_time=0.5)
        shift(supply_shift, 0, 25, 100, run_time=1.4)
        Q_END, P_END = 160, 8
        gx = style_axes([0, Q_END, 40], [0, P_END, 2], x_length=GRAPH_W, y_length=GRAPH_H)
        gx.shift(LABOR_ORIGIN - gx.c2p(0, 0))
        gt = lambda Q, P: gx.c2p(Q, P)
        g = goods_shift.get_value
        goods_demand_at = lambda Q: 3 + g() - Q / 40
        goods_q = lambda: 40 + 20 * g()
        goods_frame = VGroup(
            gx, MathTex('P_A', color=INK).scale(0.8).next_to(gt(0, P_END), LEFT, buff=0.23),
            Tex(r'\textsf{price of good A}', color=CAPTION).scale(0.55).next_to(gt(0, P_END), RIGHT, buff=0.22),
            MathTex('Q_A', color=INK).scale(0.8).next_to(gt(Q_END, 0), RIGHT, buff=0.2))

        def goods_demand_ends():
            end = min(Q_END, 40 * (3 + g()))
            return gt(0, 3 + g()), gt(end, goods_demand_at(end))

        goods_supply = Line(gt(0, 1), gt(Q_END, 5), color=SUPPLY, stroke_width=CURVE_WIDTH)
        goods_supply_word = Tex('S', color=INK).scale(WORD_SCALE).next_to(gt(Q_END, 5), UR, buff=0.1)
        goods_demand = Line(*goods_demand_ends(), color=DEMAND, stroke_width=CURVE_WIDTH)
        goods_demand.add_updater(lambda m: m.put_start_and_end_on(*goods_demand_ends()))
        goods_demand_word = Tex('D', color=INK).scale(WORD_SCALE)
        goods_demand_word.add_updater(lambda m: m.next_to(goods_demand_ends()[1], UR, buff=0.1))
        price_dot = Dot(gt(40, 2), radius=DOT_RADIUS, color=GUIDE).set_z_index(9)
        price_dot.add_updater(lambda m: m.move_to(gt(goods_q(), price_a())))
        price_drops = VGroup(DashedLine(gt(40, 2), gt(40, 0), color=GUIDE, stroke_width=GUIDE_WIDTH),
                             DashedLine(gt(40, 2), gt(0, 2), color=GUIDE, stroke_width=GUIDE_WIDTH)).set_z_index(4)
        price_drops[0].add_updater(lambda m: redash(m, gt(goods_q(), price_a()), gt(goods_q(), 0) + DOWN * 1e-4, GUIDE))
        price_drops[1].add_updater(lambda m: redash(m, gt(goods_q(), price_a()), gt(0, price_a()) + LEFT * 1e-4, GUIDE))
        price_number = DecimalNumber(2, num_decimal_places=0, color=GUIDE_TEXT).scale(NUMBER_SCALE)
        price_number.add_updater(lambda m: m.set_value(round(price_a(), 4)).next_to(gt(0, price_a()), LEFT, buff=0.2))
        price_word = MathTex('P_A^*', color=GUIDE_TEXT).scale(LABEL_SCALE)
        price_word.add_updater(lambda m: m.next_to(price_number, LEFT, buff=0.14))
        goods_parts = [goods_supply, goods_supply_word, goods_demand, goods_demand_word, price_dot, *price_drops,
                       price_number, price_word]
        for m in goods_parts:
            m.update()

        def price_link(p):
            return MathTex(rf'Y = 100,\quad P_A = {p}', color=BUDGET_TEXT).scale(ROW_SCALE).move_to([4.3, 2.95, 0])

        price_row = price_link(2)
        price_name = Tex(r'\textsf{income and the price of good A}', color=CAPTION).scale(0.55).next_to(price_row, UP, buff=0.12)
        self.remove(head, context)
        labor_parts = [labor_frame, demand_line, supply_line, demand_word, supply_word, *wage_parts]
        for m in labor_parts:
            m.clear_updaters()
        self.play(*[FadeOut(m) for m in labor_parts], FadeOut(link_row), FadeOut(link_name))
        head = title('Goods Markets')
        context = subtitle(head, 'The price is in the budget constraint too.')
        note = teaching('The prices she pays come from markets too.')
        self.play(FadeIn(head), FadeIn(context), FadeIn(goods_frame), *[FadeIn(m) for m in goods_parts],
                  FadeIn(price_row), FadeIn(price_name), FadeIn(note))
        self.pause('4.a')

        # ---- 4.b · Demand for good A shifts up by 4: its price doubles.
        self.remove(note)
        ghost = VGroup(
            Line(*goods_demand_ends(), color=MUTED, stroke_width=2).set_z_index(-1),
            Dot(gt(goods_q(), price_a()), radius=DOT_RADIUS, color=MUTED).set_z_index(3),
            Line(ct(0, b_intercept()), ct(a_intercept(), 0), color=MUTED, stroke_width=2).set_z_index(-1),
            polyline(curve_points(level(best_a(), best_b())), color=MUTED, width=2).set_z_index(-1),
            Dot(ct(best_a(), best_b()), radius=DOT_RADIUS, color=MUTED).set_z_index(3))
        self.add(ghost)
        self.play(goods_shift.animate.set_value(GOODS_UP), Transform(price_row, price_link(4)), run_time=ROLL_TIME, rate_func=smooth)
        note = teaching('More buyers want good A: demand shifts up and its price rises.')
        self.play(FadeIn(note))
        self.pause('4.b')

        # ---- 4.c · Read across: the budget constraint pivots in, and she buys less of A.
        self.remove(note)
        note = teaching('Her budget constraint pivots in, and she buys less of A.')
        self.play(FadeIn(note))
        self.pause('4.c')

        # ---- 4.c.exercise · The handout's Q1: the same chain, started by supply.
        shown = card_in('Q1',
                      r'Use two graphs to show what would happen to Molly'"'"r's choice of Yorkshire puddings if the number '
                      r'of stands selling the food were to increase.')
        self.pause('4.c.exercise')
        card_out(shown)

        # ---- 5.a · The takeaway.
        self.remove(note)
        note = teaching('Markets set wages and prices, and those set what a buyer can afford.')
        self.play(FadeIn(note))
        self.pause('5.a')
