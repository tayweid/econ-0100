---
margin: {top: 1in, right: 0.5in, bottom: 1in, left: 0.5in}
---

# Episode F1 | Consumer Choice

This video introduces preferences, utility, and budget constraints as the foundation for consumer choice theory.

| Minutes | Animation or board work | Purpose |
| --- | --- | --- |
| 0–3 | Bumper (`0.a`), then `1.a` | Three questions: what can I afford, what do I want, what do I choose. |
| 3–12 | Play `2.a` through `2.f` | The budget constraint from an income and two prices; the choice set; the slope. |
| 12–16 | Card `2.f.exercise` (Q1) | Neville’s budget constraint. |
| 16–20 | Resume through `2.h` | A change in income shifts it; a change in a price pivots it. |
| 20–29 | Play `3.a` through `3.f` | Bundle e, more is better, the indifference curve, the preference map. |
| 29–37 | Play `4.a` through `4.d` | Along the budget constraint to the optimal bundle. |
| 37–43 | Cards `4.d.exercise` (Q2) and `4.e.exercise` (Q3) | The highest indifference curve; the blight. |
| 43–46 | Play `5.a` and `5.b` | The price of A doubles; two points on the buyer’s demand. |
| 46–50 | Card `5.b.exercise` (Q4), then `5.c` and `6.a` | More income, more of both. |

{++ This table is a proposal. It has not been timed against a run-through. ++}

<!--
|   |   |
| --- | --- |
| Model | Exercise F1’s numbers (Neville: 100 galleons, frogs at 2 on the horizontal axis, pasties at 4 on the vertical) with goods A and B: Y = 100, P_A = 2, P_B = 4. Budget constraint from 25 of B to 50 of A. Optimal bundle (30, 10); with P_A = 4 it is (15, 10); with Y = 140 it is (42, 14). |
| Model | The indifference curves are B = k / A^1.5 (the buyer spends 60% of income on A), chosen so every optimal bundle is in whole numbers. No utility function is shown on screen. |
| Order | The animation runs budget constraint, indifference curves, the consumer’s problem, to follow the skills (F1.1, F1.2, F1.3) and the Exercise. The paragraphs below are Taylor’s, moved into that order: Part 2 now comes before Part 1. The archived original is \_archive/2026-11-28_rebuild/01_Notes.md. |
| Open | Not in the animation: the three preference relations, the three assumptions by name, the utility function, the marginal rate of substitution and the marginal rate of transformation by name. Those paragraphs are kept below, unmarked, with a note where each sits. |
| Open | The old notes set both prices at 1 and income at 15; the animation uses the Exercise’s 100, 2 and 4. The old notes’ bundle e is 10 and 10; on screen it is 20 of A and 10 of B, the bundle in Exercise F1’s Q5. |
| Open | The title here is Consumer Choice; the folder, the site and the animation say The Consumer’s Problem. |
| Cards | Q1 to Q4 are cards in the animation, in Exercise F1’s wording: 2.f.exercise, 4.d.exercise, 4.e.exercise, 5.b.exercise. Q5, Ranking Bundles, is Claude’s proposed question for F1.2, marked in the handout; it has no card. |
| Marked | Everything inside addition marks is Claude’s: the timing table, the headings that name the animation’s sections, and the paragraphs for holds the prose does not reach. |
| Archive | The old scenes (03_Code_pt1.py, 03_Code_pt2.py) and the old notes are in \_archive/2026-11-28_rebuild/. |
-->

{++ People choose the best bundle available to them. Three questions: what can I afford, what do I want, and what do I choose? ++}

<!--
|   |   |
| --- | --- |
| 0.a | Bumper, Part F Episode 1, with the Part’s line: “Buyers decisions shape the demand curve”. |
| 1.a | Title The Consumer’s Problem; subtitle “One buyer, two goods.” Three questions, each with its tool beside it: the budget constraint, indifference curves, the optimal bundle. |
-->

## Part 2: Budget Constraints

### Animation 10 | Budget Constraints

What else do we need to know to understand actual bundle choices? We’ve said that people choose the best bundle available to them, and the notion of “best” is pinned down by their indifference curves. So next we need to define what’s available to them, what we call the choice set, which just the set of things the person can afford.

**DEFINITION**. Assuming that individuals can’t borrow or save, the budget constraint is the price times the quantity for each good.

$$
Y = p_A q_A + p_B q_B
$$

<!--
|   |   |
| --- | --- |
| 2.a | Title The Budget Constraint; subtitle “What can I afford?” Empty axes, good A across and good B up. Right of a divider: Y = 100, P_A = 2, P_B = 4, each named. |
| 2.b | Spend it all on B: 100 / 4 = 25, a red dot and 25 on the B axis. |
| 2.c | Spend it all on A: 100 / 2 = 50, a red dot and 50 on the A axis. |
| 2.d | The red line between them, named. The equation Y = P_A q_A + P_B q_B, then 100 = 2 q_A + 4 q_B. |
-->

Saving is important and we have great models for it. But maybe surprisingly it’s pretty complex, so for now we’ll just say that people don’t save.

Going back to our two good model with $A$ and $B$, lets set prices at $1$ for both goods and give the person $15$ dollars to spend. The budget constraint then looks like this. Any point on or inside the line represents the choice set, and any point on the line represents full expenditure.

Would we ever choose an allocation that is in the opportunity set, but not on the budget line? Well, since we’re not saving, then no. More is better, or at least for most cases isn’t worse.

<!--
|   |   |
| --- | --- |
| 2.e | The triangle under the line shaded: the choice set. |
-->

This means out choices will always be on the budget line. So if we want to get more $A$ we need to give up some $B$. And how much we need to give up is simply just the slope of the budget line.

### Animation 11 | Marginal Rate of Transformation

**DEFINITION**. Marginal Rate of Transformation (\$ MRT \$) is the slope of the budget line.

The \$ MRT \$ is the tradeoff that the market imposes on individuals through prices. The slope of the budget line is just the rise over run, which we can write in the following way.

$$
MRT = \frac{dq_2}{dq_1} = -\frac{p_1}{p_2}
$$

<!--
|   |   |
| --- | --- |
| 2.f | A step on the line: 20 more of A, 10 less of B. Slope = −P_A / P_B = −1/2. The words “marginal rate of transformation” are not on screen. |
| 2.f.exercise | Card, Exercise F1 Q1: draw Neville’s budget constraint, axes and intercepts labeled. Answer: 25 pasties and 50 frogs. |
-->

Here should be something about how changes in prices actually reduces the affordable set. If I only wanted X and the price of X went up, I would need a higher income to be able to afford it. Doing it this way will set up the income and substitution effects later.

{++ More income shifts the budget constraint out, and the slope stays the same. A higher price of A pivots the budget constraint in around the B intercept. ++}

<!--
|   |   |
| --- | --- |
| 2.g | Income rolls from 100 to 140: the line shifts out to 35 and 70, a grey copy of the old line behind it. Then back. |
| 2.h | P_A rolls from 2 to 4: the line pivots in to 25 on the A axis; the 25 on the B axis stays. Then back. |
-->

In the next video, we’ll bring the idea of the budget constraint to indifference curves and figure out how we maximize our preferences while constrained by what’s possible. And in the process, we’ll rediscover the law of demand.

## Part 1: Preferences and Utility

### Animation 1 | Preferences

First, lets define preferences. By preferences we mean how a person ranks the alternatives available to them. We can describe how someone might rank different goods using what we call preference relations.

**DEFINITION**. Preferences are a ranking of different combinations, or *bundles* of alternatives/goods/services/options.

We have three preference relations.

1. $a\succsim b$ says that $a$ is at least as highly ranked as, or weakly preferred to, $b$
2. $a \succ b$ says that $a$ is strictly higher ranked, or strictly preferred to, $b$
3. $a \sim b$ says that $a$ and $b$ are equally ranked, indifference

With these preference relations, we can articulate three assumptions about consumer preferences.

### Animation 2 | Primitives

1. Completeness: Any $a$ and $b$ can be ranked by $\succsim$, $\succ$, or $\sim$.
2. Transitivity: If $a \succsim b$ and $b \succsim c$, then it must be that $a \succsim c$
3. Non-Satiation (More-Is-Better): More of a good always makes consumer at least weakly better off. Fairly plausible, if assume they can dispose of unwanted goods for free.

<!--
|   |   |
| --- | --- |
| Not on screen | The three preference relations and the three assumptions by name. 3.a’s line is “Preferences are a ranking of bundles”; more is better arrives at 3.b. |
-->

### Animation 3 | Indifference Curves

Given these assumptions, we can use a tool called indifference curves (or I-Curves) to summarize an individual’s preferences over different combinations of two goods. Consider two goods, $X$ and $Y$. Suppose we are at a point $e$, which is just a bundle of $10 x$ and $10 y$.

What do our assumptions about preferences tell us about how the consumer ranks bundle $e$, relative to other bundles like $f$? Since we’ve assumed more is better we know that everything to the north east of $e$ is preferred to $e$, whereas everything to the south east is worse than $e$.

<!--
|   |   |
| --- | --- |
| 3.a | Title Indifference Curves; subtitle “What do I want?” The budget constraint is gone. Bundle e at 20 of A and 10 of B. |
| 3.b | Dashed lines through e. Up and to the right shaded green, “preferred to e”, with bundle f in it; down and to the left shaded grey, “worse”, with bundle d. |
-->

What about to the north west? This involves giving up some $X$, but getting some more $Y$. If at a point like $c$, the consumer gets just the right amount of extra $Y$, so that the extra pleasure from $Y$ exactly makes up for the lost pleasure from fewer $X$, we could expect the consumer to be indifferent between $c$ and $e$. Indeed, there could be many bundles between $c$ and $e$ that make the consumer just as well off as $e$ or $c$, because we are giving the right amount of extra $Y$ to make up for the lost $X$. Similarly, moving to the SE from $e$, the consumer loses $Y$ but gains $X$, and there will be a set of bundles that are equally good to $e$. If we connect all of the bundles that give the same pleasure as $e$, we get what is called an indifference curve.

**DEFINITION**. An *Indifference Curve* shows the set of bundles of two goods between which a consumer is indifferent.

<!--
|   |   |
| --- | --- |
| 3.c.ask, 3.c | A question mark up and to the left and one down and to the right. Then bundle c in the first and bundle g in the second. |
| 3.d | The shading leaves. The indifference curve is drawn through c, e and g. |
-->

If we pick any given bundle, we can imagine that there are bundles to the NW and SE that give the same amount of pleasure, and connect these with another indifference curve.

A consumer has infinitely many indifference curves, forming the consumer’s preference map.

### Animation 4 - 7 | Properties of Indifference Curves

1. Bundles on I-Curves further from the origin are preferred to those on I-Curves closer to the origin (more is better)
2. Every bundle lies on an indifference curve (completeness)
3. Indifference curves cannot cross (transitivity)
4. Indifference curves slope downward (more is better)
5. Indifference curves cannot be thick (more is better)

<!--
|   |   |
| --- | --- |
| 3.e | Two more curves further out: the preference map. |
| 3.f | Line only: “Indifference curves slope downward and cannot cross.” Properties 2 and 5 are not on screen. |
-->

### Animation 8 | Utility

To succinctly summarize a consumer’s preference map, economists use what is called a utility function. A utility function assigns a number to every indifference curve, representing what we call the utility of that set of bundles. The way it assigns these numbers summarizes the person’s preferences. And this tells us that if a person likes bundle $a$ more than $b$, the utility function assigns a higher utility number to $a$ than to $b$.

**DEFINITION**. A *Utility Function* is a function such that if $a \succ b$, then $u(a) > u(b)$.

In this way the utility function summarizes the preference map, assigning a number to every possible bundle of goods, assigning higher numbers to bundles that the person likes more, capturing the person’s preference ranking.

### Animation 9 | Marginal Rate of Substitution

The point of our model is to capture how people make choices involving trade-offs. So we want the model to capture how an individual wants to trade off one good for another. i.e., how many $x$ are they willing to give up, to get more $y$.

**DEFINITION**. A person’s marginal rate of substitution ($MRS$) is the maximum number of units of the $y$-axis good the person is willing to give up to get one more unit of the $x$-axis good.

The $MRS$ is intimately related to the consumer’s indifference curve. In fact, the $MRS$ is the just slope of the I-Curve. It tells us how much $y$ we need to give up to get more $x$ so we don’t change how well off we are.

<!--
|   |   |
| --- | --- |
| Not on screen | The utility function and the marginal rate of substitution. |
-->

## Part 3: The Consumer’s Problem

## Animation 1 | The Consumer’s Problem

Now that we have indifference curves, utility functions, the choice set, and the budget constraint, we can now start modeling what we often call “The Consumer’s problem”.

Lets think about the problem visually. There’s important mathematics behind the scenes that you’ll learn if you study this more.

But for now lets imagine an indifference curve with points lying below the budget constraint. Lets just pick a point on the indifference curve that lies within the choice set.

We can move this point slightly closer to the budget constraint, remain in the choice set, and do slightly better than before.

<!--
|   |   |
| --- | --- |
| 4.a | Title The Consumer’s Problem; subtitle “What do I choose?” The budget constraint returns over the three curves. |
| 4.b.start | The three curves dim. A white bundle on the budget constraint at 6 of A, with the bright indifference curve through it. |
| 4.b | The bundle slides along the budget constraint to 30 of A; its curve moves out with it. |
-->

And remember the marginal rate of substitution happening in the background. If we were to vary the bundle slightly in the region of the original point, the MRS would also vary. Since there’s a higher indifference curve running through this new pink point, lets bump up our utility so that the indifference curve runs through this new point.

But again, there’s still a small region between the indifference curve and the budget line that we can move our point into. And again we have some wiggle room for the MRS.

<!--
|   |   |
| --- | --- |
| 4.c | The bundle keeps sliding, to 44 of A; its curve falls back in. |
-->

At some point though, we run out of space for new more preferred points in the choice set and wiggle room for the MRS, and all we’re left with is one point of tangency between the budget constraint and some indifference curve. This point happens on the budget line when the marginal rate of substitution is equal to the marginal rate of transformation.

1. $MRT = MRS$
2. $Y = p_A q_A + p_B q_B$

To stay on the budget line we need to give up some $A$ to get more $B$. And at this point we are indifferent between the amount of $A$ we have to give up and the amount of $B$ we would be getting instead.

Here we’ve glossed over some important details, but this is the idea for the consumer’s problem! And you’ll notice the similarity with the basic idea in this class: that we want to find the point where the marginal benefits equal the marginal costs.

<!--
|   |   |
| --- | --- |
| 4.d | Back to 30 of A: dashed guides to both axes, 30 and 10, named q_A\* and q_B\*. “The optimal bundle is where the budget touches the highest indifference curve.” MRT = MRS is not on screen. |
| 4.d.exercise | Card, Exercise F1 Q2: draw the highest indifference curve Neville can achieve and label the solution. |
| 4.e.exercise | Card, Exercise F1 Q3: the blight doubles the price of chocolate frogs. Answer: the frog intercept falls from 50 to 25 and his optimal quantity of frogs falls. |
-->

{++ From the Episode F2 | Demand notes (F3_Linked_Markets/01_Notes.md), price first to match the Exercise: ++}

## Animation | Demand: Price and Quantity

Doing the same thing but for prices gives us individual demand curves. Lets set \$ p_a = 1 \$, \$ p_b = 1 \$, and \$ Y = 180 \$.

When \$ p_a = 1 \$ the budget constraint isn’t particularly steep or flat, and we choosing \$ q_a = 90 \$, and \$ q_b^\* = 90 \$.

When \$ p_a = 1 \$ the budget constraint isn’t particularly steep or flat, and we choosing \$ q_a = 90 \$, and \$ q_b^\* = 90 \$.

And finally at \$ p_a = 3 \$ we see a further 1) steepening of the MRT and MRS, 2) shrinking of \$ q_a \$ to \$ q_a = 30 \$, and 3) \$ q_b \$ saying at \$ q_b = 90 \$.

Lets just quickly animate a few other prices, tracing out the individual demand for \$ q_a \$. This is the classic relationship between \$ p_a \$ and \$ q_a \$ we call individual demand for \$ q_a \$.

We can do the same tracing for \$ q_b \$ by varying \$ p_b \$ in the consumer’s problem. Similar to \$ p_a \$, moving \$ p_b \$ maps out the individual demand for \$ q_b \$.

<!--
|   |   |
| --- | --- |
| 5.a | Title A Change in Price; subtitle “The price of A doubles.” P_A rolls from 2 to 4. The budget constraint pivots in and the optimal bundle and its curve follow it, from 30 of A to 15; grey copies of the old line, curve and bundle stay behind. The quantity of B stays at 10. |
| 5.b | A small graph right of the divider, P_A against q_A: the points (30, 2) and (15, 4), then the buyer’s demand curve through them. |
| 5.b.exercise | Card, Exercise F1 Q4: Neville earns an extra 40 galleons. Answer: the budget constraint shifts out and he buys more of both. |
| Numbers | The paragraphs above use income 180 and prices of 1; the animation keeps the Exercise’s 100, 2 and 4. |
-->

## Animation | Income and Quantity

How would a change in income influence the individual demand curves?

When \$ Y = 120 \$, the optimal bundle has \$ q_a^\* = 60 \$ and \$ q_b^\* = 30 \$. Shifting income inward to \$ Y = 80 \$, our new optimal bundle shifts in to \$ q_a^\* = 40 \$ and \$ q_b^\* = 20 \$, placing us on a lower indifference curve. This makes sense with our intuition, that a lower income means we won’t be able to reach the original bundle.

Increasing income to \$ Y = 180 \$, our optimal bundles shift out to \$ q_a^\* = 90 \$ and \$ q_b^\* = 45 \$. Again, with an increase in income we are able to acheive a higher bundle and a higher indifference curve, matching our intuition.

We can look at a range of income levels, mapping out the relationship between \$ Y \$ and our optimal bundles. And a side note here. This isn’t the relationship between just any bundle and income. Its the relationship between income and the optimal bundle, after we’ve done our optimizing. This relationship is what we call the **Income-Consumption Path**, the path denoting the optimal bundles of goods as income increases, holding prices constant.

What does the income compensation path curve tell us? Both \$ q_a \$ and \$ q_b \$ increase in response to an increase in income. There’s another way to set this up as a relationship between income and quantity demanded, called the “Engle Curve”, the relationship between income and bundles.

There are probably flashes of intro topics going on in the back of your mind here. A positive relationship between income and quantity demanded means we’re looking at a normal good. And if the Engle curve bent backward, this would mean it would be an inferior good. If I were to ask you to use just the information we have available, could you calculate the income elasticity of demand for any point on the Engle curve?

<!--
|   |   |
| --- | --- |
| 5.c | Title A Change in Income; subtitle “Income rises by 40.” Back at P_A = 2, income rolls from 100 to 140: the budget constraint shifts out and the optimal bundle moves from (30, 10) to (42, 14). “Both are normal goods.” The income-consumption path and the Engel curve are not on screen. |
| Numbers | The paragraphs above use incomes of 80, 120 and 180; the animation uses 100 and 140. |
| 6.a | Line only: “Next: where does income come from?” |
-->
