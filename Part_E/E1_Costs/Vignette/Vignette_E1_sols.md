---
margin: {top: 1in, right: 0.5in, bottom: 1in, left: 0.5in}
plass:
  number-equations: false
---

# ECON 0100 | Vignette E1 | Costs

::: solution

# Solutions

:::

*Answers and work are shown in the red blocks.*

*Due in Recitation. Vignettes are a certificate of the work done together in Recitation.*

<!-- Editor, 2026-11-12. Q1 is new: every word and number in it is Claude’s proposal, written for skill E1.1 (production functions). Q2 to Q5 are Q1 to Q4 of the Fall 2024 Vignette E1 (E_Practice_Bank: Vignette_E1_cauldron-costs_F24 and Vignette_E5_cauldron-costs_F24), word for word; The solution text and graphs are Claude’s and agree with the ink key Vignette_E1_cauldron-costs_sols_F24.pdf (checked 2026-11-12). The arrangement before this one is in ../_archive/2026-11-12_story_change/. -->

As an economics student at Hogwarts, the Ministry of Magic has tasked you with analyzing the impact of policy proposals on three firms in the cauldron industry, given their distinct cost structures:

**The Cauldron Co.** is a large, established firm producing high-quality cauldrons with traditional methods. They have high fixed costs but low, constant marginal costs due to economies of scale.

**The Witching Hour** is a smaller firm specializing in novelty cauldrons. They have moderate fixed costs but increasing marginal costs due to specialized production.

**Nimbus Cauldron Works** is a new entrant producing low-cost, mass-produced cauldrons made to order by a contract foundry. They have no meaningful fixed costs, and low constant marginal costs.

## Q1 | The Witching Hour’s Workshop

The table shows how many cauldrons The Witching Hour makes in a day with each number of workers. Each worker is paid 60 coins a day, and the workshop pays 120 coins a day in rent.

::: {.table style=grid inset=7pt fills=r0:gray-dark valign="r0c0:middle r0c1:middle r0c2:middle r0c3:middle r0c4:middle r0c5:middle r0c6:middle r1c0:middle r1c1:middle r1c2:middle r1c4:middle r1c5:middle r1c6:middle r2c0:middle r2c1:middle r2c2:middle r2c4:middle r2c5:middle r2c6:middle r3c0:middle r3c1:middle r3c2:middle r3c4:middle r3c5:middle r3c6:middle r4c0:middle r4c1:middle r4c2:middle r4c4:middle r4c5:middle r4c6:middle r5c0:middle r5c1:middle r5c2:middle r5c4:middle r5c5:middle r5c6:middle" aligns="r0c3:center r1c3:center"}

| **L** | **Q** | **Marginal Product** | **Marginal Cost** | **Variable Cost** | **Total Cost** | **ATC** |
| :---: | :---: | :---: | --- | :---: | :---: | :---: |
| 0 | 0 | — | — | [0]{.red} | [120]{.red} | — |
| 1 | 15 | [15]{.red} | [4]{.red} | [60]{.red} | [180]{.red} | [12]{.red} |
| 2 | 24 | [9]{.red} | [6.67]{.red} | [120]{.red} | [240]{.red} | [10]{.red} |
| 3 | 30 | [6]{.red} | [10]{.red} | [180]{.red} | [300]{.red} | [10]{.red} |
| 4 | 32 | [2]{.red} | [30]{.red} | [240]{.red} | [360]{.red} | [11.25]{.red} |

:::

Fill in the marginal product of each worker. Then fill in the marginal cost, variable cost, total cost, and average total cost at each number of workers.

::: solution

Marginal product is the extra cauldrons from one more worker. Marginal cost is what each of those cauldrons adds to total cost: the wage divided by the marginal product, $60/15 = 4$, $60/9 = 6.67$, $60/6 = 10$, $60/2 = 30$. Variable cost is the wage bill, $60 \times L$. Total cost adds the rent of 120. Average total cost is total cost divided by cauldrons.

:::

a\) What happens to the marginal product as workers are added?

::: solution

It falls: 15, 9, 6, 2. Each added worker adds fewer cauldrons than the one before.

:::

b\) Why does The Witching Hour have increasing marginal costs?

::: solution

Every worker costs the same 60 coins, but later workers add fewer cauldrons, so each extra cauldron costs more to make. Diminishing marginal product is the reason marginal cost rises. (Marginal cost reaches 10 at 30 cauldrons, where average total cost is also 10: marginal cost meets $ATC$ at its lowest point.)

:::

## Q2 | Cost Curves and Policies

Graph all three firms’ average total cost and marginal cost curves. Then show how each firm’s curves shift with the policy listed.

<!-- Editor. The question gives no numbers, so the curves are illustrative: The Cauldron Co. FC 600, MC 10; The Witching Hour FC 200, MC = 6 + q/2 (ATC lowest at q = 28.3, where ATC = MC = 20.1); Nimbus MC = ATC = 12. They agree with the ink key ../../E_Practice_Bank/Vignette_E1_cauldron-costs_sols_F24.pdf (checked 2026-11-12). -->

::: solution

*The original curves (dashed in the graphs).*

**The Cauldron Co.** Marginal cost is constant, so $MC$ is a flat line. The high fixed cost is spread over more cauldrons as output grows, so $ATC = MC + FC/q$ starts high and falls toward $MC$ without ever reaching it.

**The Witching Hour.** Marginal cost rises with output, so $MC$ slopes up. At low output the fixed cost dominates and $ATC$ falls; once $MC$ rises above $ATC$ it pulls the average up. $ATC$ is U-shaped and $MC$ crosses it at its lowest point.

**Nimbus Cauldron Works.** With no fixed cost and a constant marginal cost, every cauldron costs the same to make, so the average equals the marginal: $ATC = MC$, one flat line.

*The shifts (solid).*

**The Cauldron Co.** A lump sum tax is the same amount however much the firm makes, so it acts like a fixed cost. Marginal cost does not move. Average total cost rises by the tax divided by output, so it rises most at low output and the gap closes as output grows.

**The Witching Hour.** A per unit tax is paid on every cauldron, so every cauldron costs that much more to make. Marginal cost and average total cost both shift up by the tax at every output, and the lowest point of $ATC$ stays at the same output.

**Nimbus Cauldron Works.** A per unit subsidy pays the firm on every cauldron, so every cauldron costs that much less to make. Its single flat line, $MC = ATC$, shifts down by the subsidy.

(Drawn with a lump sum tax of 300 coins and a per unit tax and subsidy of 4 coins.)

:::

:::: {.columns gutter=1em}

::: column

**The Cauldron Co.** \
*(lump sum tax)*

![](figures/Vignette_E1_sols_1.svg)

:::

::: column

**The Witching Hour** \
*(per unit tax)*

![](figures/Vignette_E1_sols_2.svg)

:::

::: column

**Nimbus Cauldron Works** *(per unit subsidy)*

![](figures/Vignette_E1_sols_3.svg)

:::

::::
