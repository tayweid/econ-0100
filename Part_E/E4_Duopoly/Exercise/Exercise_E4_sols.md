---
margin: {top: 1in, right: 0.5in, bottom: 1in, left: 0.5in}
plass:
  number-equations: false
---

# ECON 0100 | Exercise E4 | Duopoly

::: solution

# Solutions

:::

*Exercises are a certificate of the work done together in class and offers extra practice outside class.*

Flue networks forms a convenient form of communication and transportation for those in the wizarding world. Its easy to move between flue portals on the network or use it to chat with those at a distance. Due to the benefits of adding *to* an existing network instead of starting a new one (i.e. network effects) there have historically only been two networks: Fast Flue Inc. and Soot Net. The demand for flue network trips is $P = 120 - Q$, and any network’s marginal cost is $MC = 2q$. The networks use a sophisticated ticketing system to charge a price for every trip. Prices are in galleons.

### Warmup | One Flue Network

The history of flue networks started with Fast Flue Inc. At one point they were the only network. They had a marginal revenue of $MR = 120 - 2Q$ and a marginal cost of $MC = 2Q$.

a\) As a monopolist how many trips would Fast Flue Inc. sell?\
b\) What price would they charge per trip?

::: solution

**a)** **30 trips.** Set $MC = MR$: $2Q = 120 - 2Q$, so $4Q = 120$ and $Q = 30$.

**b)** **90 galleons.** Take the quantity up to demand: $P = 120 - 30 = 90$. This is the monopoly from Episode E3.

:::

### Q1 | A Second Network

Today, after Soot Net joined the market, both networks sell into the same market, so the demand is $P = 120 - (q_F + q_S)$ and Fast Flue Inc.’s marginal revenue is $MR_F = 120 - 2q_F - q_S$.

a\) What is Fast Flue Inc.’s Best Response?\
b\) If Soot Net sells 40 trips, how many trips does Fast Flue Inc. choose to sell?

::: solution

**a)** **$q_F = 30 - \tfrac{1}{4} q_S$.** Set $MR_F = MC$: $120 - 2q_F - q_S = 2q_F$, so $4q_F = 120 - q_S$. Divide by 4. Every trip Soot Net sells takes a quarter of a trip off what Fast Flue Inc. wants to sell.

**b)** **20 trips:** $q_F = 30 - \tfrac{1}{4}(40) = 20$. With Soot Net’s 40 trips already in the market, Fast Flue Inc. sells fewer trips than the 30 it sold as a monopolist.

:::

### Q2 | Duopoly Equilibrium

The best responses of the two networks are below. This market is symmetric.

:::: {.columns gutter=1em}

::: {.column width=60%}

$$
BR_F: q_F = 30 - \tfrac{1}{4} q_S
$$

$$
BR_S: q_S = 30 - \tfrac{1}{4} q_F
$$

a\) What is the Nash equilibrium quantity?\
b\) What is the market price at this equilibrium?\
c\) What profit does Fast Flue Inc. make in equilibrium? Its average total cost at this quantity is 61.5 galleons.

:::

::: {.column width=40%}

![](figures/Exercise_E4_sols_1.svg){width=100%}

:::

::::

::: solution

**a)** **24 trips each.** The market is symmetric, so at the crossing $q_F = q_S$. Put $q_F$ in for $q_S$: $q_F = 30 - \tfrac{1}{4} q_F$, so $\tfrac{5}{4} q_F = 30$ and $q_F = 24 = q_S$. As a check, $30 - \tfrac{1}{4}(24) = 24$ for both networks. Together they sell $Q = 48$.

**b)** **72 galleons:** $P = 120 - (24 + 24) = 72$. One network sold 30 trips at 90; two networks sell more trips at a lower price.

**c)** **252 galleons.** Profit is price minus average total cost, times quantity: $(72 - 61.5) \times 24 = 10.5 \times 24 = 252$. The same answer the long way: revenue is $72 \times 24 = 1728$, total cost is $61.5 \times 24 = 1476$, and $1728 - 1476 = 252$.

:::

### Q3 | Is It Efficient?

:::: {.columns gutter=1em}

::: {.column width=60%}

With two networks the price of a trip is 72 galleons, and each network’s marginal cost at 24 trips is 48 galleons. There are no externalities. Is this outcome efficient?

:::

::: {.column width=40%}

![](figures/Exercise_E4_sols_2.svg){width=100%}

:::

::::

::: solution

**No.** With no externalities, demand is marginal benefit: buyers value the next trip at about 72 galleons, and it would cost either network about 48 to provide. Trips worth more than they cost are not being sold, so there is deadweight loss. Each network holds back because selling more lowers the price on all of its own trips.

On the graph, the two networks’ marginal cost together is $MC = Q$ (each sells half, and $2 \cdot \tfrac{Q}{2} = Q$). The efficient quantity is where $P = MC$: $120 - Q = Q$, so $Q = 60$ at a price of 60. The deadweight loss is $\tfrac{1}{2} \times (60 - 48) \times (72 - 48) = 144$. The question does not ask for this calculation.

:::

<!--
HELD PARTS: cut from the handout on 2026-11-18, by the trim and then by Taylor’s rewrite. Kept here to reuse.

## Q1 | A Second Network

b\) {++ What is the price of a trip when the networks sell these quantities? ++}

**b)** **60 galleons.** Both networks sell at the one market price: $P = 120 - (q_F + q_S) = 120 - (20 + 40) = 60$.

## Q2 | Best Responses

a\) {++ Suppose Soot Net sells 40 trips. What is Fast Flue Inc.’s best response? Mark it on the graph. ++}

b\) {++ If Fast Flue Inc. sells that quantity, what is Soot Net’s best response? ++}

c\) {++ Is this pair of quantities a Nash equilibrium? ++}

**a)** **20 trips:** $q_F = 30 - \tfrac{1}{4}(40) = 20$, at the point $(20, 40)$ on $BR_F$.

**b)** **25 trips:** $q_S = 30 - \tfrac{1}{4}(20) = 25$.

**c)** **No.** Fast Flue Inc. is best responding to 40, but Soot Net’s best response to 20 is 25, not 40. Soot Net can raise its profit by changing its quantity, so $(20, 40)$ is on $BR_F$ but not on $BR_S$. A Nash equilibrium sits on both lines.

d\) Is this equilibrium efficient?

**d)** **No.** The price is 72, but Fast Flue Inc.’s marginal cost at 24 trips is $2 \times 24 = 48$. Buyers value the next trip at more than it costs to provide, so there are trips worth selling that are not sold. Q3 works through it on the graph.

## Q3 | Is It Efficient?

b\) {++ Which way would a third network move the price and the number of trips? ++}

**b)** **More trips, at a lower price.** A third network adds its own quantity, and each network’s decision then lowers the price mostly on trips it does not sell. Total quantity rises and the price falls toward marginal cost. With three networks, each sells 20 trips, so $Q = 60$ and $P = 60$. Each network’s marginal cost at 20 trips is 40, still below the price, so the outcome is closer to efficient but not there.
-->
