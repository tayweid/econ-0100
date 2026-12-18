---
margin: {top: 1in, right: 0.5in, bottom: 1in, left: 0.5in}
plass:
  number-equations: false
---

# ECON 0100 | Homework E4 | Duopoly

::: solution

# Solutions

:::

*Answers and work are shown in the red blocks.*

<!-- Usage, 2026-11-19. Q1 is Claude’s proposal, written for skills E4.1 and E4.2: CloudSweep and an unnamed rival with the same costs (fixed costs 1,000, MC = 15) in the Homework E3 market, P = 135 - Q (P = 63 - Q/5 until 2026-11-19). Best response q = 60 - q'/2, 40 each, price 55, profit 600 each. Since 2026-11-19 Q1 has a second block on a market graph (e quantity 80, f price 55, g profit 600, h deadweight loss 800), and Taylor’s Q2, Three Market Structures, is a table comparing monopoly (60 at 75, DWL 1,800), duopoly (80 at 55, DWL 800) and competition (120 at 15, DWL 0). The competition row is price equal to marginal cost; with fixed costs of 1,000 a maker selling at 15 would lose money, which the question does not raise. The earlier fee parts (g to j) are in ../../E_Practice_Bank as Homework_E4_two-broom-makers-fee_F26-draft (+_sols). The rival is unnamed because Homework E1’s SwiftTech has no fixed costs. The first Q1 (two makers with the Homework E2 costs) is in ../../E_Practice_Bank as Homework_E4_swifttech-cloudsweep-duopoly_F26-draft. Q2, Wandmaker’s Dilemma (Vignette_E4_wandmaker-symmetric_F21, P = 200 - Q, MC 20; answers 60, 60, P = 80, written for this guide), went back to the bank on 2026-11-19 because it repeated Q1; its Plass form and red blocks are in Homework_E4_two-broom-makers-fee_F26-draft (+_sols). The solution text and graph for Q1 are Claude’s. -->

## Q1 | Two Broom Makers

A rival maker enters CloudSweep’s market with the same standard broom and the same costs: fixed costs of 1,000 coins a week and a marginal cost of $MC = 15$. This market is symmetric, and they sell into the same market, so the price depends on the brooms both make:

$$
P = 135 - (q_C + q_R)
$$

where $q_C$ and $q_R$ are the quantities for CloudSweep and its rival. The marginal revenues for both are:

:::: {.columns gutter=0.5em}

::: {.column width=60%}

$$
MR_C = 135 - 2q_C - q_R \quad\quad MR_R = 135 - 2q_R - q_C
$$

a\) Find CloudSweep’s best response.

::: solution

$MR_C = MC$: $135 - 2q_C - q_R = 15$, so $2q_C = 120 - q_R$ and $q_C = 60 - \frac{1}{2} q_R$. The fixed costs do not appear.

:::

b\) How many does CloudSweep make if the rival makes 20?

::: solution

$q_C = 60 - \frac{20}{2} = 50$ brooms.

:::

c\) Graph both best responses and the Nash equilibrium.

::: solution

CloudSweep’s line runs from 60 on its own axis to 120 on the rival’s. The rival’s is the mirror image, $q_R = 60 - \frac{1}{2} q_C$. They cross at the Nash equilibrium.

:::

d\) Find the Nash equilibrium quantity for each maker.

::: solution

The market is symmetric, so $q = 60 - \frac{1}{2} q$ and each maker makes 40 brooms.

:::

:::

::: {.column width=40%}

![](figures/Homework_E4_sols_1.svg)

:::

::::

:::: {.columns gutter=0.5em}

::: {.column width=60%}

The graph shows the market’s demand and marginal cost.

e\) Find and graph the market quantity.

::: solution

The market quantity is $40 + 40 = 80$ brooms.

:::

f\) Find and graph the market price.

::: solution

Go up to demand at 80 brooms: $P = 135 - 80 = 55$ coins.

:::

g\) Find each maker’s profit.

::: solution

$(55 - 15) \times 40 - 1{,}000 = 600$ coins each. Together they earn 1,200, far less than the 2,600 CloudSweep earned alone: the price is lower and the fixed costs are paid twice.

:::

h\) Find and shade the deadweight loss.

::: solution

The efficient quantity is where demand crosses $MC$: $135 - Q = 15$, so $Q = 120$. The deadweight loss is the triangle between demand and $MC$ from 80 to 120: $\frac{1}{2}(55 - 15)(120 - 80) = 800$ coins.

:::

:::

::: {.column width=40%}

![](figures/Homework_E4_sols_2.svg)

:::

::::

## Q2 | Three Market Structures

Fill in the values for the three ways this market can be organized. The monopoly values for CloudSweep alone come from Homework E3. 

::: solution

::: {.table style=grid columns="auto auto 1fr 1fr 1fr" valign="r0c0:middle r0c2:middle r0c3:middle r0c4:middle r1c0:middle r1c2:middle r1c3:middle r1c4:middle r2c0:middle r2c2:middle r2c3:middle r2c4:middle r3c0:middle r3c2:middle r3c3:middle r3c4:middle"}

|   | Sellers | **Market Quantity** | **Price** | **Deadweight Loss** |
| :--- | --- | :---: | :---: | :---: |
| Monopoly | 1 | 60 | 75 | 1,800 |
| Duopoly | 2 | 80 | 55 | 800 |
| Competition | Many | 120 | 15 | 0 |

:::

**Monopoly**, from Homework E3: 60 brooms at 75 coins, with a deadweight loss of 1,800. **Duopoly**, from Q1: 80 brooms at 55 coins, with a deadweight loss of 800. **Competition**: the price equals marginal cost, 15, and buyers take $135 - Q = 15$, so $Q = 120$, the efficient quantity, and there is no deadweight loss.

:::

Describe in one sentence what happens to these three market outcomes when the number of sellers grows?

::: solution

As the number of sellers grows, the market quantity rises, the price falls toward marginal cost and the deadweight loss shrinks toward zero.

:::
