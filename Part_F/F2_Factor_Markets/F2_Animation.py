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

        def teaching(text):
            """The yellow line, always on one line: a line too long for the frame is set a little smaller, never wrapped."""
            line = Tex(r'\mbox{' + text + '}', color=DEFINITION).scale(DEFINITION_SCALE)
            if line.width > 12.6:
                line.scale(12.6 / line.width)
            return line.set_x(0).to_edge(DOWN, buff=DEFINITION_BOTTOM)

        # ---- Exercise cards, as F1's: the handout's own words (Exercise/Exercise_F2.md) over a covered stage.
        EXERCISE_SCALE, EXERCISE_HEADING_Y, EXERCISE_LEFT = 0.85, 3.1, 1.5
        EXERCISE_CONTEXT_SCALE, EXERCISE_CONTEXT_TOP = 0.76, 2.5
        EXERCISE_SETUP_GAP = 0.55
        MOLLY = (r'Molly Weasley recently started an hourly wage job as a Herbologist at a large Herbology firm and divides '
                 r'her income between Yorkshire puddings and roast beef sandwiches \textit{(both of which are normal goods)}. '
                 r'In each of the consumer'"'"r's problems below, show Yorkshire puddings on the horizontal axis and roast '
                 r'beef sandwiches on the vertical axis.')

        # The handout's questions (Exercise/Exercise_F2.md) as restructured 2026-12-02: Q1 and Q2 are the labor market
        # alone, asked once the labor market is complete (after the comparative statics) and before the consumer's
        # problem appears; Q3 puts the consumer's problem alongside, after the link to income.
        FILM_STEM = (r'A blockbuster wizarding film glamorizes the adventurous and mystical aspects of Herbology, and the '
                     r'profession becomes dramatically more popular among young witches and wizards. Use a graph of the '
                     r'labor market for Herbologists.')
        MALADIES_STEM = (r'A standard Herbology technique is discovered to cure previously untreatable magical maladies. '
                         r'Use a graph of the labor market for Herbologists.')
        LABOR_PARTS = (r'a) Show which curve shifts, and in which direction.\\[0.5em] '
                       r'b) Show what happens to the wage and to the number of Herbologists.')
        CHOICE_STEM = (r'Molly'"'"r's wage is her income. For each change, put your labor market graph alongside a graph of '
                       r'her consumer'"'"r's problem.')
        CHOICE_PARTS = (r'a) Show what would happen to Molly'"'"r's choice of Yorkshire puddings following the release of '
                        r'the film.\\[0.5em] '
                        r'b) Show what would happen to her choice of Yorkshire puddings after the discovery.')

        def exercise_text(name, question, setup=None):
            label = Tex(rf'Exercise F2 \textbar{{}} {name}', color=DEFINITION).scale(EXERCISE_SCALE)
            label.to_edge(LEFT, buff=EXERCISE_LEFT).set_y(EXERCISE_HEADING_Y)
            context = Tex(r'\begin{minipage}{32em}\sffamily\raggedright ' + (setup or MOLLY) + r'\end{minipage}', color=CAPTION)
            context.scale(EXERCISE_CONTEXT_SCALE).to_edge(LEFT, buff=EXERCISE_LEFT).set_y(EXERCISE_CONTEXT_TOP, direction=UP)
            line = Tex(r'\begin{minipage}{27em}\raggedright ' + question + r'\end{minipage}', color=INK).scale(EXERCISE_SCALE)
            line.to_edge(LEFT, buff=EXERCISE_LEFT).set_y(context.get_bottom()[1] - EXERCISE_SETUP_GAP, direction=UP)
            return VGroup(label, context, line)

        def card_in(name, question, setup=None):
            """Cover the lesson with one of the handout's questions, in its own words, and return what was shown. The
            hold that follows is a literal self.pause in construct (a hold inside a helper is not reliable in the
            viewer), and card_out uncovers."""
            ground = Rectangle(width=config.frame_width, height=config.frame_height,
                               stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(100)
            card = exercise_text(name, question, setup).set_z_index(101)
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

        # The two goods named under their letters (Taylor, 2026-12-02), as 'wage' and 'spinach workers' are on the
        # labor graph.
        # 'bananas' ends where the B ends, so it stays clear of the axis.
        choice_frame.add(Tex(r'\textsf{bananas}', color=CAPTION).scale(0.55).next_to(choice_frame[1], DOWN, buff=0.12).align_to(choice_frame[1], RIGHT),
                         Tex(r'\textsf{apples}', color=CAPTION).scale(0.55).next_to(choice_frame[2], DOWN, buff=0.12))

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
        # The optimal bundle and its guides are red, like the wage point on the labor graph (Taylor, 2026-12-02).
        best_dot = Dot(ct(30, 10), radius=DOT_RADIUS + 0.01, color=GUIDE).set_z_index(9)
        best_dot.add_updater(lambda m: m.move_to(ct(best_a(), best_b())))
        best_drops = VGroup(DashedLine(ct(30, 10), ct(30, 0), color=GUIDE, stroke_width=GUIDE_WIDTH),
                            DashedLine(ct(30, 10), ct(0, 10), color=GUIDE, stroke_width=GUIDE_WIDTH)).set_z_index(4)
        best_drops[0].add_updater(lambda m: redash(m, ct(best_a(), best_b()), ct(best_a(), 0) + DOWN * 1e-4, GUIDE))
        best_drops[1].add_updater(lambda m: redash(m, ct(best_a(), best_b()), ct(0, best_b()) + LEFT * 1e-4, GUIDE))
        # The bundle's two quantities named on the axes in the red text colour, where its numbers used to be.
        best_names = [MathTex('q_A^*', color=GUIDE_TEXT).scale(LABEL_SCALE), MathTex('q_B^*', color=GUIDE_TEXT).scale(LABEL_SCALE)]
        best_names[0].add_updater(lambda m: m.move_to(ct(best_a(), 0) + DOWN * (NUMBER_OFFSET + 0.04)))
        best_names[1].add_updater(lambda m: m.next_to(ct(0, best_b()), LEFT, buff=0.2))
        best_a_number = DecimalNumber(30, num_decimal_places=0, color=BUNDLE).scale(NUMBER_SCALE)
        best_a_number.add_updater(lambda m: m.set_value(round(best_a(), 4)).move_to(ct(best_a(), 0) + DOWN * NUMBER_OFFSET))
        best_b_number = DecimalNumber(10, num_decimal_places=0, color=BUNDLE).scale(NUMBER_SCALE)
        best_b_number.add_updater(lambda m: m.set_value(round(best_b(), 4)).next_to(ct(0, best_b()), LEFT, buff=0.2))
        choice_parts = [budget, b_number, a_number, best_curve, best_dot, *best_drops, best_a_number, best_b_number]
        for m in choice_parts:
            m.update()

        # The short version (Taylor, 2026-12-02): the last class of the semester, right after Checkpoint E. The labor
        # market with its own changes first, then the link to income and the budget constraint. The recap, the circular
        # flow and the goods-market section are in _archive/2026-12-02_long/F2_Animation.py.

        # ---- The labor market, on the left.
        lx = style_axes([0, L_END, 20], [0, W_END, 20], x_length=GRAPH_W, y_length=GRAPH_H)
        lx.shift(LABOR_ORIGIN - lx.c2p(0, 0))
        # The graph sits in the centre of the screen until the VMP step, then moves left to make room for the side
        # panel (Taylor, 2026-12-02). Everything is placed from the graph's fixed left-hand corner
        # plus an offset that one tracker takes from 1 (centred) to 0 (left). So every live mark follows
        # the move, and a jump to any hold finds the graph where that hold has it.
        centred = ValueTracker(1)
        self.add(centred)
        CENTRE_OFFSET = RIGHT * (-(LABOR_ORIGIN[0] + GRAPH_W / 2))
        # Plain arithmetic from the graph's corner, not a copy of the axes: a copied Axes shares its number lines with
        # the original, so it moved when the shown axes moved and every mark landed two graph-widths to the right.
        lt = lambda L, W: (LABOR_ORIGIN + RIGHT * (L / L_END * GRAPH_W) + UP * (W / W_END * GRAPH_H)
                           + CENTRE_OFFSET * centred.get_value())
        labor_frame = VGroup(
            lx, MathTex('W', color=INK).scale(0.8).next_to(lt(0, W_END), LEFT, buff=0.23),
            Tex(r'\textsf{wage}', color=CAPTION).scale(0.55),
            MathTex('L', color=INK).scale(0.8).next_to(lt(L_END, 0), RIGHT, buff=0.2))
        labor_frame[2].next_to(labor_frame[1], DOWN, buff=0.12)      # 'wage' directly under the W (Taylor, 2026-12-02)
        labor_frame.add(VGroup(Tex(r'\textsf{spinach}', color=CAPTION).scale(0.55), Tex(r'\textsf{workers}', color=CAPTION).scale(0.55))
                        .arrange(DOWN, buff=0.07).next_to(labor_frame[-1], DOWN, buff=0.12))    # two lines, centred under the L

        # The frame was laid out at the centred offset for its labels but its axes are at the left: line them up, then
        # let the whole frame follow the tracker.
        lx.shift(CENTRE_OFFSET)
        LABOR_HOME = labor_frame.get_center() - CENTRE_OFFSET
        labor_frame.add_updater(lambda m: m.move_to(LABOR_HOME + CENTRE_OFFSET * centred.get_value()))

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
        demand_word = Tex('D', color=DEMAND).scale(WORD_SCALE)     # each curve's name in its own colour (Taylor, 2026-12-02)
        # The name sits up the curve where 'D = VMP_L' will go, so the D does not move when the rest of that label
        # arrives (Taylor, 2026-12-02). The offset is measured once from the longer label's own D.
        NAME_AT = 12
        name_probe = Tex(r'D = VMP$_L$').scale(WORD_SCALE).next_to(ORIGIN, UR, buff=0.1)
        NAME_OFFSET = name_probe[0].get_center()
        demand_word.add_updater(lambda m: m.move_to(lt(NAME_AT, demand_at(NAME_AT)) + NAME_OFFSET))
        supply_word = Tex('S', color=SUPPLY).scale(WORD_SCALE)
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
        # L* sits under its number; when the number leaves (the linked-markets step) it moves up beside the axis.
        workers_drop = ValueTracker(LABEL_OFFSET)
        self.add(workers_drop)
        workers_word.add_updater(lambda m: m.move_to(lt(workers(), 0) + DOWN * workers_drop.get_value()))
        wage_parts = [wage_dot, *wage_drops, wage_number, wage_word, workers_number, workers_word]
        for m in [demand_line, supply_line, demand_word, supply_word, *wage_parts]:
            m.update()

        side = lambda *rows: VGroup(*rows).arrange(DOWN, buff=0.45).move_to([4.2, BODY_MID + 0.2, 0])
        divider = Line([DIVIDER_X, 2.0, 0], [DIVIDER_X, -3.0, 0], color=MUTED, stroke_width=1.5)

        # ---- 2.a · The supply of labor, built from the people who supply it (Taylor, 2026-12-02): grey bars, one for
        # each group of four workers, as tall as the lowest wage they would work for. Then a wage: the bars under it
        # light up as the people who work at that wage, and the gap up to the wage is their producer surplus, as in
        # Part C. Everything reads one tracker, `offer`, so it is right from any hold.
        # Part C's styling (C1_Animations.py): thin bars with a hairline gap, a faint base and a strong surplus in the
        # seller's colour (0.16 and 0.65), PS in white at the centroid of its triangle. Bars nobody is working at
        # the wage stay grey.
        # Sized to match on screen: C1's bars are about 0.17 wide with a 0.013 gap; here that is four workers a bar.
        BAR_WORKERS, BAR_INSET = 4, 0.15
        BAR_GREY, BAR_LIT, BAR_SURPLUS = 0.25, 0.16, 0.65    # grey bars at about 70% of their first strength (Taylor, 2026-12-02)
        offer = ValueTracker(15)                          # the wage on offer; 15 is the lowest anyone works for
        reveal = ValueTracker(0)                          # how far right the supply curve has been drawn, in workers
        surplus_shown = ValueTracker(0)                   # 0 until the producer surplus step, then 1
        self.add(offer, reveal, surplus_shown)
        asks = lambda L: 15 + L / 4
        supplied = lambda: max(0, 4 * (offer.get_value() - 15))

        def worker_bar(k):
            l, r = k * BAR_WORKERS + BAR_INSET, (k + 1) * BAR_WORKERS - BAR_INSET
            bar = Polygon(lt(l, 0), lt(r, 0), lt(r, asks(r)), lt(l, asks(l)), stroke_width=0, fill_color=MUTED, fill_opacity=BAR_GREY)
            working = lambda: asks(r) <= offer.get_value() + 1e-6
            drawn = lambda: r <= reveal.get_value() + 1e-6      # a bar exists once the curve has been drawn past it
            bar.add_updater(lambda m: m.set_fill(SUPPLY if working() else MUTED,
                                                 opacity=0 if not drawn() else BAR_LIT if working() else BAR_GREY))
            extra = Polygon(lt(l, asks(l)), lt(r, asks(r)), lt(r, asks(r) + 1e-3), lt(l, asks(l) + 1e-3),
                            stroke_width=0, fill_color=SUPPLY, fill_opacity=0)
            extra.add_updater(lambda m: m.become(Polygon(
                lt(l, asks(l)), lt(r, asks(r)), lt(r, max(offer.get_value(), asks(r) + 1e-3)), lt(l, max(offer.get_value(), asks(l) + 1e-3)),
                stroke_width=0, fill_color=SUPPLY, fill_opacity=BAR_SURPLUS * surplus_shown.get_value() if working() else 0)))
            return bar, extra

        worker_pairs = [worker_bar(k) for k in range(L_END // BAR_WORKERS)]
        worker_bars = VGroup(*[pair[0] for pair in worker_pairs]).set_z_index(1)
        worker_extras = VGroup(*[pair[1] for pair in worker_pairs]).set_z_index(1)
        offer_lines = VGroup(DashedLine(UP, DOWN, color=GUIDE, stroke_width=GUIDE_WIDTH),
                             DashedLine(UP, DOWN, color=GUIDE, stroke_width=GUIDE_WIDTH)).set_z_index(4)
        offer_lines[0].add_updater(lambda m: redash(m, lt(0, offer.get_value()), lt(supplied(), offer.get_value()) + RIGHT * 1e-4, GUIDE))
        offer_lines[1].add_updater(lambda m: redash(m, lt(supplied(), offer.get_value()), lt(supplied(), 0) + DOWN * 1e-4, GUIDE))
        offer_wage = DecimalNumber(15, num_decimal_places=0, color=GUIDE_TEXT).scale(NUMBER_SCALE)
        offer_wage.add_updater(lambda m: m.set_value(round(offer.get_value(), 4)).next_to(lt(0, offer.get_value()), LEFT, buff=0.2))
        offer_workers = DecimalNumber(0, num_decimal_places=0, color=GUIDE_TEXT).scale(NUMBER_SCALE)
        offer_workers.add_updater(lambda m: m.set_value(round(supplied(), 4)).move_to(lt(supplied(), 0) + DOWN * NUMBER_OFFSET))
        offer_surplus = Tex('PS', color=INK).scale(0.72).set_z_index(6)
        offer_surplus.add_updater(lambda m: m.move_to(lt(supplied() / 3, (15 + 2 * offer.get_value()) / 3)))
        offer_wage_name = MathTex('W', color=GUIDE_TEXT).scale(LABEL_SCALE)
        offer_wage_name.add_updater(lambda m: m.next_to(offer_wage, LEFT, buff=0.14))
        offer_workers_name = MathTex('Q_S', color=GUIDE_TEXT).scale(LABEL_SCALE)
        offer_workers_name.add_updater(lambda m: m.move_to(lt(supplied(), 0) + DOWN * LABEL_OFFSET))
        offer_parts = [*offer_lines, offer_wage, offer_workers, offer_wage_name, offer_workers_name]
        # The curve as it is being drawn: from its start to wherever `reveal` has reached. The finished supply line
        # takes its place once it is whole.
        growing = Line(lt(0, 15), lt(0, 15) + RIGHT * 1e-4, color=SUPPLY, stroke_width=CURVE_WIDTH)
        growing.add_updater(lambda m: m.put_start_and_end_on(lt(0, 15), lt(max(reveal.get_value(), 1e-3), asks(max(reveal.get_value(), 1e-3)))))
        for m in [*worker_bars, *worker_extras, *offer_parts, offer_surplus]:
            m.update()

        head = title('The Labor Market')
        context = subtitle(head, 'The price is the wage.')
        note = teaching('Sellers of labor are individuals, not firms.')
        self.play(FadeIn(head), FadeIn(context), FadeIn(labor_frame))
        # The curve is drawn left to right and each bar comes up under it as the line passes: one tracker drives both
        # (the first build used a lagged fade, which the viewer played all at once).
        self.add(worker_bars, growing)
        self.play(reveal.animate.set_value(L_END), run_time=2.6, rate_func=smooth)
        growing.clear_updaters()
        self.remove(growing)
        self.add(supply_line)
        self.play(FadeIn(supply_word), FadeIn(note))
        self.add(worker_extras)
        self.pause('2.a')

        # ---- 2.a.wage · A wage: who works at it, and what they gain.
        self.remove(note)
        self.play(*[FadeIn(m) for m in offer_parts], run_time=0.4)
        self.play(offer.animate.set_value(30), run_time=2.2, rate_func=smooth)    # 60 workers: a PS triangle with room for its name
        note = teaching('Quantity supplied of labor is how many people are willing to work at a given wage.')
        self.play(FadeIn(note))
        self.pause('2.a.wage')

        # ---- 2.a.law · A higher wage, and more people are willing to work.
        self.remove(note)
        self.play(offer.animate.set_value(35), run_time=2.2, rate_func=smooth)
        note = teaching('Labor supply follows the law of supply just like before.')
        self.play(FadeIn(note))
        self.pause('2.a.law')

        # ---- 2.a.surplus · Producer surplus, on its own hold (Taylor, 2026-12-02): the gap between each working
        # bar and the wage fills in, and its name arrives.
        self.remove(note)
        note = teaching("Producer surplus is the extra value of a worker's wage above what they're willing to work for.")
        self.play(surplus_shown.animate.set_value(1), FadeIn(offer_surplus), FadeIn(note), run_time=1.0)
        self.pause('2.a.surplus')
        for m in [*worker_bars, *worker_extras, *offer_parts, offer_surplus]:
            m.clear_updaters()
        self.remove(note)
        self.play(*[FadeOut(m) for m in [worker_bars, worker_extras, *offer_parts, offer_surplus]])

        # ---- 2.a.1, 2.a.2 · Two things that shift the supply of labor (Taylor, 2026-12-02), laid out the way the demand
        # questions are: the graph moves left, a divider comes in, and the questions are listed on the right. Each is
        # asked on its own hold; then the curve moves from a grey copy of where it was and the answer lands on the same
        # line. The first is the exercise's film question; the second is from the notes' list. Between them the curve
        # jumps back, unanimated. Afterwards the graph goes back to the centre for demand, in the same move that
        # clears the supply curve.
        SUPPLY_MOVE = 15
        ITEM_LEFT = DIVIDER_X + 0.55
        supply_cases = VGroup(Tex(r'1. The job becomes more popular?').scale(0.6), Tex(r'2. Working conditions get worse?').scale(0.6))
        supply_cases.arrange(DOWN, buff=0.3, aligned_edge=LEFT).set_x(ITEM_LEFT, direction=LEFT).set_y(BODY_MID + 0.4)
        supply_results = VGroup(*[MathTex(arrow, color=SUPPLY).scale(0.72).next_to(case, RIGHT, buff=0.3)
                                  for case, arrow in zip(supply_cases, (r'S \downarrow', r'S \uparrow'))])

        note = teaching('What happens to the supply of labor?')
        self.play(centred.animate.set_value(0), run_time=1.2, rate_func=smooth)
        supply_before = Line(lt(0, 15), lt(L_END, 15 + L_END / 4), color=MUTED, stroke_width=2).set_z_index(-1)   # placed after the move
        self.play(GrowFromEdge(divider, UP), FadeIn(supply_cases[0]), FadeIn(note))
        self.pause('2.a.1')
        self.add(supply_before)
        self.play(supply_shift.animate.set_value(-SUPPLY_MOVE), FadeIn(supply_results[0]), run_time=ROLL_TIME, rate_func=smooth)
        self.pause('2.a.1.answer')

        supply_shift.set_value(0)
        self.play(FadeIn(supply_cases[1]))
        self.pause('2.a.2')
        self.play(supply_shift.animate.set_value(SUPPLY_MOVE), FadeIn(supply_results[1]), run_time=ROLL_TIME, rate_func=smooth)
        self.pause('2.a.2.answer')

        # The supply curve and its name fade out fully (Taylor, 2026-12-02): demand is built alone, back in the centre.
        self.remove(note)
        supply_shift.set_value(0)
        for m in [supply_line, supply_word]:
            m.update()
            m.clear_updaters()
        self.play(FadeOut(supply_cases), FadeOut(supply_results), FadeOut(supply_before), FadeOut(divider),
                  FadeOut(supply_line), FadeOut(supply_word), run_time=0.8)
        self.play(centred.animate.set_value(1), run_time=1.2, rate_func=smooth)
        supply_line.add_updater(lambda m: m.put_start_and_end_on(*supply_ends()))
        supply_word.add_updater(lambda m: m.next_to(supply_ends()[1], UR, buff=0.1))

        # ---- 2.b · The demand for labor, built the way supply was (Taylor, 2026-12-02): the curve is drawn left to
        # right with a grey bar coming up under it, each bar as tall as what that worker is worth to a firm. Then a
        # wage: the bars above it light up as the workers hired at that wage, then consumer surplus, then the law of
        # demand. One tracker, `bid`, is the wage; everything reads it, so it is right from any hold.
        DEMAND_REACH = 90                                 # demand meets the axis at 90 workers
        bids = lambda L: demand_at(L)                     # live: the bars ride the curve when demand shifts
        demand_reveal = ValueTracker(0)
        bid = ValueTracker(W_END)                         # the wage facing firms; parked above the graph until its step,
                                                          # so no bar counts as hired while the VMP shifts run
        benefit_shown = ValueTracker(0)                   # 0 until the consumer surplus step, then 1
        self.add(demand_reveal, bid, benefit_shown)
        hired = lambda: max(0, 2 * (45 + d() - bid.get_value()))

        def firm_bar(k):
            l, r = k * BAR_WORKERS + BAR_INSET, (k + 1) * BAR_WORKERS - BAR_INSET
            hiring = lambda: bids(r) >= bid.get_value() - 1e-6
            top = lambda L: max(bids(L), 0)                  # a bar never goes below the axis
            drawn = lambda: r <= demand_reveal.get_value() + 1e-6
            bar = Polygon(lt(l, 0), lt(r, 0), lt(r, top(r)), lt(l, top(l) + 1e-4), stroke_width=0, fill_color=MUTED, fill_opacity=0)

            def draw_bar(m):
                # Grey up to the curve; once hired, the buyer's colour up to the wage only, so the
                # surplus above the wage is its own piece, as in Part C.
                if hiring():
                    m.become(Polygon(lt(l, 0), lt(r, 0), lt(r, bid.get_value()), lt(l, bid.get_value()),
                                     stroke_width=0, fill_color=DEMAND, fill_opacity=BAR_LIT if drawn() else 0))
                else:
                    m.become(Polygon(lt(l, 0), lt(r, 0), lt(r, top(r)), lt(l, top(l) + 1e-4),
                                     stroke_width=0, fill_color=MUTED, fill_opacity=BAR_GREY if drawn() else 0))
            bar.add_updater(draw_bar)
            extra = Polygon(lt(l, bids(l)), lt(r, bids(r)), lt(r, bids(r) - 1e-3), lt(l, bids(l) - 1e-3),
                            stroke_width=0, fill_color=DEMAND, fill_opacity=0)
            extra.add_updater(lambda m: m.become(Polygon(
                lt(l, min(bid.get_value(), bids(l) - 1e-3)), lt(r, min(bid.get_value(), bids(r) - 1e-3)), lt(r, bids(r)), lt(l, bids(l)),
                stroke_width=0, fill_color=DEMAND,
                fill_opacity=(BAR_SURPLUS * benefit_shown.get_value() + BAR_LIT * (1 - benefit_shown.get_value())) if hiring() else 0)))
            return bar, extra

        firm_pairs = [firm_bar(k) for k in range(L_END // BAR_WORKERS)]
        demand_bars = VGroup(*[pair[0] for pair in firm_pairs]).set_z_index(1)
        demand_extras = VGroup(*[pair[1] for pair in firm_pairs]).set_z_index(1)
        bid_lines = VGroup(DashedLine(UP, DOWN, color=GUIDE, stroke_width=GUIDE_WIDTH),
                           DashedLine(UP, DOWN, color=GUIDE, stroke_width=GUIDE_WIDTH)).set_z_index(4)
        bid_lines[0].add_updater(lambda m: redash(m, lt(0, bid.get_value()), lt(hired(), bid.get_value()) + RIGHT * 1e-4, GUIDE))
        bid_lines[1].add_updater(lambda m: redash(m, lt(hired(), bid.get_value()), lt(hired(), 0) + DOWN * 1e-4, GUIDE))
        bid_wage = DecimalNumber(45, num_decimal_places=0, color=GUIDE_TEXT).scale(NUMBER_SCALE)
        bid_wage.add_updater(lambda m: m.set_value(round(bid.get_value(), 4)).next_to(lt(0, bid.get_value()), LEFT, buff=0.2))
        bid_workers = DecimalNumber(0, num_decimal_places=0, color=GUIDE_TEXT).scale(NUMBER_SCALE)
        bid_workers.add_updater(lambda m: m.set_value(round(hired(), 4)).move_to(lt(hired(), 0) + DOWN * NUMBER_OFFSET))
        bid_wage_name = MathTex('W', color=GUIDE_TEXT).scale(LABEL_SCALE)
        bid_wage_name.add_updater(lambda m: m.next_to(bid_wage, LEFT, buff=0.14))
        bid_workers_name = MathTex('Q_D', color=GUIDE_TEXT).scale(LABEL_SCALE)
        bid_workers_name.add_updater(lambda m: m.move_to(lt(hired(), 0) + DOWN * LABEL_OFFSET))
        bid_surplus = Tex('CS', color=INK).scale(0.72).set_z_index(6)
        bid_surplus.add_updater(lambda m: m.move_to(lt(hired() / 3, (45 + 2 * bid.get_value()) / 3)))
        bid_parts = [*bid_lines, bid_wage, bid_workers, bid_wage_name, bid_workers_name]
        demand_growing = Line(lt(0, 45), lt(0, 45) + RIGHT * 1e-4, color=DEMAND, stroke_width=CURVE_WIDTH)
        demand_growing.add_updater(lambda m: m.put_start_and_end_on(
            lt(0, 45), lt(min(max(demand_reveal.get_value(), 1e-3), DEMAND_REACH), bids(min(max(demand_reveal.get_value(), 1e-3), DEMAND_REACH)))))
        for m in [*demand_bars, *demand_extras, *bid_parts, bid_surplus]:
            m.update()

        self.remove(note)
        self.add(demand_bars, demand_growing)
        self.play(demand_reveal.animate.set_value(L_END), run_time=2.6, rate_func=smooth)
        demand_growing.clear_updaters()
        self.remove(demand_growing)
        self.add(demand_line, demand_extras)
        note = teaching('Buyers of labor are firms, not individuals.')
        self.play(FadeIn(demand_word), FadeIn(note))
        self.pause('2.b')

        # ---- 2.b.ask · The question the bars raise, before the rule answers it.
        self.remove(note)
        note = teaching('What is the marginal benefit of the worker?')
        self.play(FadeIn(note))
        self.pause('2.b.ask')

        # ---- 2.c · Derived demand, before any wage is put on the graph (Taylor, 2026-12-02): the grey bars are still up, and
        # this says what their heights are: a worker is worth what the worker's output sells for. The rule sits high
        # in the side panel to leave room for the two numbered changes under it.
        rule = side(Tex(r'\textsf{A firm hires one more worker when}', color=CAPTION).scale(0.6),
                    MathTex(r'P \times MP_L \;\geq\; W').scale(0.95),
                    Tex(r'\textsf{the price of its output}', color=CAPTION).scale(0.55),
                    Tex(r'\textsf{times the worker'"'"r's marginal product}', color=CAPTION).scale(0.55))
        rule[2].next_to(rule[1], DOWN, buff=0.35)
        rule[3].next_to(rule[2], DOWN, buff=0.12)
        rule.shift(UP * 0.95)
        demand_name = Tex(r'D = VMP$_L$', color=DEMAND).scale(WORD_SCALE)
        demand_name.add_updater(lambda m: m.next_to(lt(NAME_AT, demand_at(NAME_AT)), UR, buff=0.1))
        demand_name.update()
        self.remove(note)
        note = teaching('The demand for labor is the value of what one more worker produces.')
        self.play(centred.animate.set_value(0), run_time=1.2, rate_func=smooth)    # the graph moves left for the panel
        self.play(GrowFromEdge(divider, UP), FadeIn(rule), FadeIn(note))
        self.play(FadeOut(demand_word), FadeIn(demand_name))
        self.pause('2.c')

        # ---- 2.b.wage · A wage: how many workers firms hire at it.
        self.remove(note)
        bid.set_value(45)                                 # the top of the demand curve: nobody is hired yet
        for m in bid_parts:
            m.update()
        self.play(*[FadeIn(m) for m in bid_parts], run_time=0.4)
        # Not 25, which is where supply crosses. Bars are four workers wide and demand hires 2 x (45 - wage), so an
        # odd wage lands the quantity on a bar break: 21 gives 48 workers, 11 gives 68.
        self.play(bid.animate.set_value(21), run_time=2.2, rate_func=smooth)
        note = teaching('Quantity demanded of labor is how many workers firms are willing to hire at a given wage.')
        self.play(FadeIn(note))
        self.pause('2.b.wage')

        # ---- 2.b.law · A lower wage, and firms hire more. Before consumer surplus (Taylor, 2026-12-02).
        self.remove(note)
        self.play(bid.animate.set_value(11), run_time=2.2, rate_func=smooth)
        note = teaching('Labor demand follows the law of demand just like before.')
        self.play(FadeIn(note))
        self.pause('2.b.law')

        # ---- 2.b.surplus · Consumer surplus: what each hired worker is worth above the wage.
        self.remove(note)
        note = teaching("Consumer surplus is the extra value of a worker to the firm above the wage it pays.")
        self.play(benefit_shown.animate.set_value(1), FadeIn(bid_surplus), FadeIn(note), run_time=1.0)
        self.pause('2.b.surplus')
        for m in [*demand_bars, *demand_extras, *bid_parts, bid_surplus]:
            m.clear_updaters()
        self.remove(note)
        self.play(*[FadeOut(m) for m in [demand_bars, demand_extras, *bid_parts, bid_surplus]])

        # ---- 2.d · What shifts the demand for labor, after the bars have gone (Taylor, 2026-12-02). Four questions, numbered
        # under the rule: the output's price up and down, then the worker's marginal product up and down. Each question
        # gets its own hold; then the curve moves from a grey copy of where it was and the answer lands on the same
        # line. Between questions the curve jumps back in one frame: going back is not a shift, so it is not animated. The steps are written out, one hold per line.
        VMP_UP = 15
        ITEM_LEFT = DIVIDER_X + 0.55
        changes = VGroup(*[Tex(text).scale(0.6) for text in (
            r'1. The price of spinach rises?', r'2. The price of spinach falls?',
            r'3. Workers become more productive?', r'4. Workers become less productive?')])
        changes.arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(rule, DOWN, buff=0.55).set_x(ITEM_LEFT, direction=LEFT)
        results = VGroup(*[MathTex(r'D \uparrow' if up else r'D \downarrow', color=DEMAND).scale(0.72).next_to(asked, RIGHT, buff=0.3)
                           for asked, up in zip(changes, (True, False, True, False))])
        vmp_ghost = Line(lt(0, 45), lt(DEMAND_REACH, 0), color=MUTED, stroke_width=2).set_z_index(-1)

        note = teaching('What happens to the demand for labor?')
        self.play(FadeIn(changes[0]), FadeIn(note))
        self.pause('2.d.1')
        self.add(vmp_ghost)
        self.play(demand_shift.animate.set_value(VMP_UP), FadeIn(results[0]), run_time=ROLL_TIME, rate_func=smooth)
        self.pause('2.d.1.answer')

        demand_shift.set_value(0)
        self.play(FadeIn(changes[1]))
        self.pause('2.d.2')
        self.play(demand_shift.animate.set_value(-VMP_UP), FadeIn(results[1]), run_time=ROLL_TIME, rate_func=smooth)
        self.pause('2.d.2.answer')

        demand_shift.set_value(0)
        self.play(FadeIn(changes[2]))
        self.pause('2.d.3')
        self.play(demand_shift.animate.set_value(VMP_UP), FadeIn(results[2]), run_time=ROLL_TIME, rate_func=smooth)
        self.pause('2.d.3.answer')

        demand_shift.set_value(0)
        self.play(FadeIn(changes[3]))
        self.pause('2.d.4')
        self.play(demand_shift.animate.set_value(-VMP_UP), FadeIn(results[3]), run_time=ROLL_TIME, rate_func=smooth)
        self.pause('2.d.4.answer')

        # ---- 2.e · Equilibrium, reached in one animation (Taylor, 2026-12-02): the curve jumps back first (going back is
        # not a shift), then the side panel leaves while supply, its name and the equilibrium marks arrive together.
        self.remove(note)
        demand_shift.set_value(0)
        demand_name.update()
        demand_name.clear_updaters()
        for m in [demand_line, demand_word, *wage_parts]:
            m.update()
        note = teaching('The market clears where supply meets demand.')
        self.play(FadeOut(rule), FadeOut(changes), FadeOut(results), FadeOut(divider), FadeOut(vmp_ghost), FadeOut(demand_name),
                  FadeIn(demand_word), FadeIn(supply_line), FadeIn(supply_word), *[FadeIn(m) for m in wage_parts], FadeIn(note),
                  run_time=1.0)
        self.pause('2.e')

        # ---- 2.f · Comparative statics on the labor market alone, as a list of scenarios on the side like the demand
        # questions (Taylor, 2026-12-02). The original point stays in grey with dashed lines to both axes, and a grey
        # copy of whichever curve is moving stays too. Each scenario is asked on its own hold; then the curve shifts
        # and the answer lands on the same line: what happens to the wage and to the workers hired, in the red text
        # colour. Between scenarios the curve jumps back, unanimated. Grey marks are placed from fixed numbers.
        STATIC = 15
        origin_ghost = VGroup(DashedLine(lt(40, 25), lt(40, 0), color=CAPTION, stroke_width=GUIDE_WIDTH),
                              DashedLine(lt(40, 25), lt(0, 25), color=CAPTION, stroke_width=GUIDE_WIDTH),
                              Dot(lt(40, 25), radius=DOT_RADIUS, color=CAPTION)).set_z_index(2)
        demand_ghost = Line(lt(0, 45), lt(DEMAND_REACH, 0), color=MUTED, stroke_width=2).set_z_index(-1)
        supply_ghost = Line(lt(0, 15), lt(L_END, 15 + L_END / 4), color=MUTED, stroke_width=2).set_z_index(-1)
        cases = VGroup(*[Tex(text).scale(0.6) for text in (
            r'1. Demand for labor shifts up?', r'2. Demand for labor shifts down?',
            r'3. Supply of labor shifts up?', r'4. Supply of labor shifts down?')])
        cases.arrange(DOWN, buff=0.3, aligned_edge=LEFT).set_x(ITEM_LEFT, direction=LEFT).set_y(BODY_MID + 0.4)
        ARROW = {True: r'\uparrow', False: r'\downarrow'}
        answers = VGroup(*[MathTex(rf'W {ARROW[wage_up]} \quad L {ARROW[workers_up]}', color=RED_TEXT).scale(0.72).next_to(case, RIGHT, buff=0.3)
                           for case, (wage_up, workers_up) in zip(cases, ((True, True), (False, False), (True, False), (False, True)))])

        self.remove(note)
        note = teaching('What happens to the wage and the number of workers?')
        self.add(origin_ghost)
        self.play(GrowFromEdge(divider, UP), FadeIn(cases[0]), FadeIn(note))
        self.pause('2.f.1')
        self.add(demand_ghost)
        self.play(demand_shift.animate.set_value(STATIC), FadeIn(answers[0]), run_time=ROLL_TIME, rate_func=smooth)
        self.pause('2.f.1.answer')

        demand_shift.set_value(0)
        self.play(FadeIn(cases[1]))
        self.pause('2.f.2')
        self.play(demand_shift.animate.set_value(-STATIC), FadeIn(answers[1]), run_time=ROLL_TIME, rate_func=smooth)
        self.pause('2.f.2.answer')

        demand_shift.set_value(0)
        self.remove(demand_ghost)
        self.add(supply_ghost)
        self.play(FadeIn(cases[2]))
        self.pause('2.f.3')
        self.play(supply_shift.animate.set_value(STATIC), FadeIn(answers[2]), run_time=ROLL_TIME, rate_func=smooth)
        self.pause('2.f.3.answer')

        supply_shift.set_value(0)
        self.play(FadeIn(cases[3]))
        self.pause('2.f.4')
        self.play(supply_shift.animate.set_value(-STATIC), FadeIn(answers[3]), run_time=ROLL_TIME, rate_func=smooth)
        self.pause('2.f.4.answer')

        # ---- 2.f.exercise · The handout's Q1 and Q2, one after the other: the labor market on its own.
        shown = card_in('Q1', LABOR_PARTS, setup=FILM_STEM)
        self.pause('2.f.exercise.film')
        card_out(shown)
        shown = card_in('Q2', LABOR_PARTS, setup=MALADIES_STEM)
        self.pause('2.f.exercise.maladies')
        card_out(shown)

        self.remove(note)
        supply_shift.set_value(0)
        self.play(FadeOut(cases), FadeOut(answers), FadeOut(divider), FadeOut(origin_ghost), FadeOut(supply_ghost))

        # ---- 3.a · The link: the wage is the buyer's income. Three sliders along the top, above the graphs, as F1's
        # (Taylor, 2026-12-02): income, the price of A and the price of B, each with its value riding above the knob
        # and a grey dot where it began. Income is the wage times 10 hours, written under its slider with the wage
        # live, so the Y slider moves when the wage does. No numbers on either graph except the wage: the hours on
        # screen are 10 for round numbers, and the consumer's graph, which shows no scale, keeps its own.
        SHOWN_HOURS = 10
        shown_income = lambda: SHOWN_HOURS * wage()
        # Short tracks, set against the right edge so the title has room (Taylor, 2026-12-02), and lower than before:
        # the wage-times-hours bracket now stands above the income number, so the space is needed overhead.
        SLIDER_Y, SLIDER_HALF = 2.3, 1.1

        def top_slider(symbol, value, low, high, x):
            left, right = np.array([x - SLIDER_HALF, SLIDER_Y, 0]), np.array([x + SLIDER_HALF, SLIDER_Y, 0])
            track = Line(left, right, color=MUTED, stroke_width=3)
            caps = VGroup(Line(left + DOWN * 0.08, left + UP * 0.08, color=MUTED, stroke_width=3),
                          Polygon(right + RIGHT * 0.2, right + UP * 0.09, right + DOWN * 0.09, color=MUTED, stroke_width=0,
                                  fill_color=MUTED, fill_opacity=1))
            where = lambda: left + (right - left) * (value() - low) / (high - low)
            start_mark = Dot(where(), radius=0.085, color=MUTED).set_z_index(4)       # stays where the value began
            knob = Dot(where(), radius=0.085, color=INK).set_z_index(5)
            knob.add_updater(lambda m: m.move_to(where()))
            letter = MathTex(symbol + ' =', color=BUDGET_TEXT).scale(ROW_SCALE)
            number = DecimalNumber(value(), num_decimal_places=0, color=BUDGET_TEXT).scale(ROW_SCALE)
            label = VGroup(letter, number)

            def follow(m):
                number.set_value(round(value(), 4))
                number.next_to(letter, RIGHT, buff=0.12)
                m.move_to(where() + UP * 0.4)
            label.add_updater(follow)
            follow(label)
            return VGroup(track, caps, start_mark), knob, label

        # Only income for now (Taylor, 2026-12-02), centred right above the divider between the two graphs: the wage
        # comes in from the labor market on its left and the budget constraint answers on its right. The two price
        # sliders are left out.
        INCOME_X = DIVIDER_X
        income_track, income_knob, income_label = top_slider('Y', shown_income, 0, 500, INCOME_X)
        # Where the income number comes from, stacked above it: a bracket over the number, the multiplication with the
        # wage live on the bracket, and the grey words on top. The stack follows the number along the slider.
        times_bracket = VMobject(stroke_color=CAPTION, stroke_width=2)
        times_wage = DecimalNumber(25, num_decimal_places=0, color=GUIDE_TEXT).scale(0.62)
        times_rest = MathTex(rf'\times\; {SHOWN_HOURS}', color=BUDGET_TEXT).scale(0.62)
        times_name = Tex(r'\textsf{wage $\times$ hours worked}', color=CAPTION).scale(0.5)
        times_row = VGroup(times_bracket, times_wage, times_rest, times_name)

        def multiply(m):
            figure = income_label[1]
            left, right, top = figure.get_left()[0] - 0.04, figure.get_right()[0] + 0.04, figure.get_top()[1] + 0.14
            middle = (left + right) / 2
            times_bracket.set_points_as_corners([[left, top - 0.08, 0], [left, top, 0], [right, top, 0], [right, top - 0.08, 0]])
            times_wage.set_value(round(wage(), 4))
            times_rest.next_to(times_wage, RIGHT, buff=0.12)
            VGroup(times_wage, times_rest).move_to([middle, top + 0.26, 0])
            times_name.move_to([middle, top + 0.6, 0])
        times_row.add_updater(multiply)
        multiply(times_row)
        slider_parts = [income_track, income_knob, income_label, times_row]

        self.remove(note, head, context)
        head = title('Linked Markets')
        context = subtitle(head, 'The wage is the income.')
        note = teaching('A worker\'s income is the wage times the hours worked.')
        for m in choice_parts:
            m.update()
        self.play(FadeIn(head), FadeIn(context), GrowFromEdge(divider, UP), FadeOut(workers_number),
                  workers_drop.animate.set_value(NUMBER_OFFSET + 0.04),
                  *[FadeIn(m) for m in slider_parts], FadeIn(note))
        self.play(FadeIn(choice_frame), FadeIn(budget))
        self.pause('3.a')

        # ---- 3.b · Her consumer's problem, exactly as last time, with no numbers on it.
        self.remove(note)
        note = teaching('That income sets her budget constraint and her optimal bundle.')
        self.play(*[FadeIn(m) for m in [best_curve, best_dot, *best_drops, *best_names]], FadeIn(note))
        self.pause('3.b')

        def ghosts(curve_ends, color=MUTED):
            """Grey copies of what is about to move: one labor curve, the old wage point, the budget constraint, the
            indifference curve and the bundle, with grey dashes from both original points to their axes."""
            w0, l0, a0, b0 = wage(), workers(), best_a(), best_b()
            return VGroup(
                Line(*curve_ends, color=color, stroke_width=2).set_z_index(-1),
                Dot(lt(l0, w0), radius=DOT_RADIUS, color=color).set_z_index(3),
                Line(ct(0, b_intercept()), ct(a_intercept(), 0), color=color, stroke_width=2).set_z_index(-1),
                polyline(curve_points(level(a0, b0)), color=color, width=2).set_z_index(-1),
                Dot(ct(a0, b0), radius=DOT_RADIUS, color=color).set_z_index(3),
                DashedLine(lt(l0, w0), lt(l0, 0), color=CAPTION, stroke_width=GUIDE_WIDTH).set_z_index(2),
                DashedLine(lt(l0, w0), lt(0, w0), color=CAPTION, stroke_width=GUIDE_WIDTH).set_z_index(2),
                DashedLine(ct(a0, b0), ct(a0, 0), color=CAPTION, stroke_width=GUIDE_WIDTH).set_z_index(2),
                DashedLine(ct(a0, b0), ct(0, b0), color=CAPTION, stroke_width=GUIDE_WIDTH).set_z_index(2))

        def shift(tracker, value, w=None, y=None, run_time=ROLL_TIME):
            """Roll one curve. The sliders and the multiplication read the wage, so they follow on their own."""
            self.play(tracker.animate.set_value(value), run_time=run_time, rate_func=smooth)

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

        # ---- 3.f.exercise · The handout's Q3: the consumer's problem alongside the labor market, to wrap up.
        shown = card_in('Q3', CHOICE_PARTS, setup=CHOICE_STEM)
        self.pause('3.f.exercise')
        card_out(shown)

        # ---- 5.a · The takeaway.
        self.remove(note)
        note = teaching('The labor market sets the wage, and the wage sets what a buyer can afford.')
        self.play(FadeIn(note))
        self.pause('5.a')
