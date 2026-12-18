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

<!-- Usage, 2026-11-19. Q1 is Claude’s proposal, written for skills E4.1 and E4.2: CloudSweep and an unnamed rival with the same costs (fixed costs 1,000, MC = 15) in the Homework E3 market, P = 63 - Q/5. Best response q = 120 - q'/2, 80 each, price 31, profit 280 each. The 500 coin fee of Homework E1 moves no best response; each maker loses 220, one leaves, and the other charges the monopoly price, 39, and earns 1,380. The rival is unnamed because Homework E1’s SwiftTech has no fixed costs. The first Q1 (two makers with the Homework E2 costs) is in ../../E_Practice_Bank as Homework_E4_swifttech-cloudsweep-duopoly_F26-draft. Q2 is Vignette_E4_wandmaker-symmetric_F21 from the bank (the 2021 in-class Vignette 9; spelling of Olivander’s corrected). The solution text and graph for Q1 are Claude’s. -->

## Q1 | Two Broom Makers

A rival maker enters CloudSweep’s market with the same standard broom and the same costs: fixed costs of 1,000 coins a week and a marginal cost of $MC = 15$. They sell into the same market, so the price depends on the brooms both make:

$$
P = 63 - \frac{q_C + q_R}{5}
$$

where $q_C$ is CloudSweep’s quantity and $q_R$ is its rival’s. CloudSweep’s marginal revenue is:

$$
MR_C = 63 - \frac{2q_C}{5} - \frac{q_R}{5}
$$

This market is symmetric.

:::: {.columns gutter=0.5em}

::: {.column width=60%}

The two makers choose their quantities:

a\) Find CloudSweep’s best response.

::: solution

$MR_C = MC$: $63 - \frac{2q_C}{5} - \frac{q_R}{5} = 15$, so $\frac{2q_C}{5} = 48 - \frac{q_R}{5}$ and $q_C = 120 - \frac{1}{2} q_R$. The fixed costs do not appear.

:::

b\) If the rival makes 40 brooms, how many does CloudSweep make?

::: solution

$q_C = 120 - \frac{40}{2} = 100$ brooms.

:::

c\) Graph both best responses and mark the Nash equilibrium.

::: solution

CloudSweep’s line runs from 120 on its own axis to 240 on the rival’s. The rival’s is the mirror image, $q_R = 120 - \frac{1}{2} q_C$. They cross at the Nash equilibrium.

:::

d\) Find the Nash equilibrium quantity for each maker.

::: solution

The market is symmetric, so $q = 120 - \frac{1}{2} q$ and each maker makes 80 brooms.

:::

e\) Find the market price.

::: solution

The market quantity is $80 + 80 = 160$, so $P = 63 - \frac{160}{5} = 31$ coins.

:::

f\) Find each maker’s profit.

::: solution

$(31 - 15) \times 80 - 1{,}000 = 280$ coins each. Together they earn 560, far less than the 1,880 CloudSweep earned alone: the price is lower and the fixed costs are paid twice.

:::

:::

::: {.column width=40%}

![](figures/Homework_E4_two-broom-makers-fee_sols_F26-draft_1.svg)

:::

::::

The Ministry charges every maker the 500 coin safety fee from Homework E1:

g\) Does either maker’s best response change? What happens to the quantities and the price?

::: solution

No. The fee is a fixed cost, so marginal cost is still 15 and both best responses stay where they are. Each maker still makes 80 brooms and the price is still 31.

:::

h\) Find each maker’s profit after the fee.

::: solution

$280 - 500 = -220$: each maker loses 220 coins.

:::

i\) In the long run one maker leaves the market. What price does the remaining maker charge? Is it higher or lower than with two makers?

::: solution

The remaining maker is the only seller, the monopoly of Homework E3: 120 brooms at 39 coins. That is higher than 31.

:::

j\) Find the remaining maker’s profit.

::: solution

$(39 - 15) \times 120 - 1{,}000 - 500 = 1{,}380$ coins. With fixed costs this high the market has room for only one maker. The fee changed no one’s quantity directly, but it raised the price by pushing a maker out.

:::

<!-- Editor. Q2 answers are mine: 60, 60, P = 80. No key for the 2021 Vignette 9 is in the bank. -->

## Q2 | Wandmaker’s Dilemma

Suppose the demand for wands is given by

$$
P = 200 - Q
$$

and there are two main wand sellers, Olivander and Gregorovitch, that can make wands at a constant marginal cost of 20. The marginal revenue for Olivander is

$$
MR_O = 200 - 2q_O - q_G
$$

and for Gregorovitch it is

$$
MR_G = 200 - 2q_G - q_O
$$

Units are in galleons and stones. Calculate the Nash equilibrium level of output for the two wandsellers and put it in the blanks below.

a\) Olivander’s Quantity. What is the Nash equilibrium quantity for Olivander?

::: solution

Olivander sets $MR_O = MC$: $200 - 2q_O - q_G = 20$, so $q_O = 90 - \frac{1}{2} q_G$. Gregorovitch’s best response is the mirror image, $q_G = 90 - \frac{1}{2} q_O$. The firms are identical, so $q_O = q_G = q$: $q = 90 - \frac{1}{2} q$ gives $q_O = 60$.

:::

b\) Gregorovitch’s Quantity. What is the Nash equilibrium quantity for Gregorovitch?

::: solution

$q_G = 60$, by symmetry.

:::

c\) Equilibrium Price. What is the Nash equilibrium price in this market?

::: solution

Market quantity is $Q = 60 + 60 = 120$, so $P = 200 - 120 = 80$.

:::
