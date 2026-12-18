---
margin: {top: 1in, right: 0.5in, bottom: 1in, left: 0.5in}
plass:
  number-equations: false
  page-numbers: {show: false}
---

# ECON 0100 | Vignette E3 | Monopoly

::: solution

# Solutions

:::

*Answers and work are shown in the red blocks.*

<!-- Usage, 2026-11-19. Fall 2026 Vignette E3, in Taylor’s three-question form: Q1 the monopoly, Q2 a tax on each cauldron, Q3 a lump sum tax that takes the whole profit. The Cauldron Co. is the high fixed cost, constant marginal cost firm of Vignette E1: fixed cost 300 (not stated; each profit part gives ATC*: 20, 45, 40), MC = 10, demand P = 70 - Q. Q1: 30 cauldrons at 40, profit 600, efficient quantity 60, DWL 450. Q2 (20 coins a cauldron): 20 at 50, profit 100, revenue 400, DWL 800 (measured against the 10 coins a cauldron costs to make). Q3 (lump sum 600): 30 at 40, profit 0, DWL 450, revenue 600. The question text is copied from the handout by script; the red blocks and graphs are Claude’s. Unicorn Horn, the Vignette E3 draft of 2026-11-11, is in ../../E_Practice_Bank as Vignette_E3_unicorn-horn_F26-draft (+_sols), and the Witching Hour version is there as Vignette_E3_witching-hour-monopoly_F26-draft. -->

*Vignettes are a certificate of the work done together in Recitation. Due in Recitation.*

Cauldron Co. is the only firm selling traditional cauldrons. It faces the whole market’s demand, $P = 70 - Q$, so its marginal revenue is $MR = 70 - 2Q$.

:::: {.columns gutter=1em}

::: {.column width=60%}

### Q1 | Cauldron Co.

Initially, the Cauldron Co. has high fixed cost, and a low constant marginal cost of $MC = 10$.

a\) Graph and calculate the firm’s profit max quantity ($q^*$).

::: solution

Profit is largest where $MR = MC$: $70 - 2Q = 10$, so $q^* = 30$.

:::

b\) Graph and calculate the firm’s profit max price ($P^*$).

::: solution

Go up to demand at 30 cauldrons: $P^* = 70 - 30 = 40$.

:::

c\) Graph and calculate the firm’s maximal profit ($\pi^*$) if $ATC^* = 20$.

::: solution

$\pi^* = (P^* - ATC^*) \times q^* = (40 - 20) \times 30 = 600$ coins: the rectangle between the price and $ATC^*$, out to 30.

:::

d\) Graph and calculate the socially efficient quantity.

::: solution

Where demand crosses $MC$: $70 - Q = 10$, so $Q = 60$.

:::

e\) Graph and calculate the monopolist’s DWL.

::: solution

The triangle between demand and $MC$ from 30 to 60: $\frac{1}{2}(40 - 10)(60 - 30) = 450$ coins.

:::

:::

::: {.column width=40%}

![](figures/Vignette_E3_sols_1.svg){width=100%}

:::

::::

### Q2 | Taxing The Cauldron Monopoly

To attempt to mitigate the issue of monopoly DWL, the Ministry of Magic decides taxes every cauldron 20 coins, raising Cauldron Co.’ marginal cost to: $MC = 30$.

:::: {.columns gutter=1em}

::: {.column width=60%}

a\) Graph and calculate $q^*$ and $P^*$ after the new cost.

::: solution

$70 - 2Q = 30$, so $q^* = 20$. The price is $P^* = 70 - 20 = 50$.

:::

b\) Graph and calculate $\pi^*$ after the new cost if $ATC^* = 45$.

::: solution

$(50 - 45) \times 20 = 100$ coins, down from 600.

:::

c\) How much does price rise due to the tax?

::: solution

By 10, from 40 to 50: half of the 20-coin tax.

:::

d\) How much does the Ministry collect from this tax?

::: solution

$20 \times 20 = 400$ coins.

:::

e\) Calculate the DWL after the tax.

::: solution

A cauldron still costs 10 coins to make, so the lost trades are the ones between demand and 10, from 20 to 60: $\frac{1}{2}(50 - 10)(60 - 20) = 800$ coins, up from 450. The tax moves the quantity further from the efficient 60, so it makes the DWL larger, not smaller.

:::

:::

::: {.column width=40%}

![](figures/Vignette_E3_sols_2.svg){width=100%}

:::

::::

### Q3 | Lump Sum Tax

Instead, a recent economics graduate proposes a lump sum tax of 600 coins on The Cauldron Co. instead of the tax on each cauldron. Its fixed costs rise while its marginal cost stays at $MC = 10$.

:::: {.columns gutter=1em}

::: {.column width=60%}

a\) Graph and calculate $q^*$ and $P^*$ after the lump sum tax.

::: solution

Marginal cost is still 10, so nothing moves: $70 - 2Q = 10$ gives $q^* = 30$ and $P^* = 70 - 30 = 40$.

:::

b\) Graph and calculate $\pi^*$ after the lump sum tax if $ATC^* = 40$.

::: solution

$(40 - 40) \times 30 = 0$. The lump sum tax raises $ATC^*$ to the price, so it takes the whole profit of 600. The firm still just covers its costs, so it stays open.

:::

c\) How much does price rise due to the lump sum tax?

::: solution

Not at all. A lump sum tax is a fixed cost, and fixed costs do not change the profit-maximizing quantity or price.

:::

d\) Calculate the DWL after the lump sum tax.

::: solution

The quantity is still 30, so the DWL is still 450 coins.

:::

e\) How much does the Ministry collect under this tax.

::: solution

600 coins, against 400 from the tax on each cauldron.

:::

f\) Which tax is better for buyers?

::: solution

The lump sum tax. The price stays at 40 instead of rising to 50. It also collects more and adds no deadweight loss, but it does not reduce the monopoly’s DWL either.

:::

:::

::: {.column width=40%}

![](figures/Vignette_E3_sols_3.svg){width=100%}

:::

::::
