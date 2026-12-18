---
margin: {top: 1in, right: 0.5in, bottom: 1in, left: 0.5in}
plass:
  number-equations: false
---

# ECON 0100 | HW E4 | Duopoly

::: solution

# Solutions

:::

*Answers and work are shown in the red blocks.*

<!-- Usage, 2026-11-18. Q1 is Claude’s proposal, written for skills E4.1 and E4.2: two of the Homework E2 and E3 firm (fixed cost 360, MC = 5 + q/5) in the Homework E3 market, P = 53 - Q/5. Best response q = 80 - q'/3, Nash 60 each, price 29, ATC 17, profit 720 each. Q2 is Vignette_E4_wandmaker-symmetric_F21 from ../../E_Practice_Bank (the 2021 in-class Vignette 9; spelling of Olivander’s corrected). It shares its story with Vignette E4 but not its numbers. The solution text and graph for Q1 are Claude’s. -->

## Q1 | Two Broom Makers

CloudSweep is the first to copy SwiftTech’s method, and for a time the two are the only makers of the standard broom. They sell into the same market, so the price depends on the brooms both make:

$$
P = 53 - \frac{q_S + q_C}{5}
$$

Each maker has the costs from Homework E3: a fixed cost of 360 coins a week and a marginal cost of $MC = 5 + \frac{q}{5}$, where $q$ is the number of brooms it makes in a week. SwiftTech’s marginal revenue is:

$$
MR_S = 53 - \frac{2q_S}{5} - \frac{q_C}{5}
$$

This market is symmetric. The table shows a maker’s average total cost at some quantities.

::: {.table style=grid density=compact columns="auto 1fr 1fr 1fr 1fr" fills=r0:gray-dark valign=middle}

| **Brooms** | **40** | **60** | **80** | **120** |
| :---: | :---: | :---: | :---: | :---: |
| **ATC** | 18 | 17 | 17.5 | 20 |

:::

:::: {.columns gutter=0.5em}

::: {.column width=60%}

The two makers choose their quantities:

a\) Find SwiftTech’s best response.

::: solution

$MR_S = MC$: $53 - \frac{2q_S}{5} - \frac{q_C}{5} = 5 + \frac{q_S}{5}$, so $\frac{3q_S}{5} = 48 - \frac{q_C}{5}$ and $q_S = 80 - \frac{1}{3} q_C$.

:::

b\) If CloudSweep makes 30 brooms, how many does SwiftTech make?

::: solution

$q_S = 80 - \frac{30}{3} = 70$ brooms.

:::

c\) Graph both best responses and mark the Nash equilibrium.

::: solution

SwiftTech’s line runs from 80 on its own axis to 240 on CloudSweep’s. CloudSweep’s is the mirror image, $q_C = 80 - \frac{1}{3} q_S$. They cross at the Nash equilibrium.

:::

d\) Find the Nash equilibrium quantity for each maker.

::: solution

The market is symmetric, so $q_S = q_C = q$: $q = 80 - \frac{1}{3} q$, so $\frac{4}{3} q = 80$ and each maker makes 60 brooms.

:::

e\) Find the market price.

::: solution

The market quantity is $60 + 60 = 120$, so $P = 53 - \frac{120}{5} = 29$ coins.

:::

f\) Find each maker’s profit.

::: solution

At 60 brooms $ATC$ is 17, so each maker’s profit is $(29 - 17) \times 60 = 720$ coins.

:::

:::

::: {.column width=40%}

![](figures/Homework_E4_swifttech-cloudsweep-duopoly_sols_F26-draft_1.svg)

:::

::::

Compare with SwiftTech alone (Homework E3, Q1):

g\) Is the market quantity larger or smaller with two makers?

::: solution

Larger: 120 brooms instead of 80.

:::

h\) Is the price higher or lower?

::: solution

Lower: 29 coins instead of 37.

:::

i\) Is the two makers’ total profit more or less than SwiftTech’s profit alone?

::: solution

Less: $720 + 720 = 1{,}440$ coins instead of 1,560.

:::

j\) There are no externalities. Is the outcome with two makers efficient?

::: solution

No. Each maker’s marginal cost at 60 brooms is $5 + \frac{60}{5} = 17$, below the price of 29. Buyers would pay more than it costs to make more brooms, so there is still a deadweight loss, though the price is closer to marginal cost than under monopoly.

:::
