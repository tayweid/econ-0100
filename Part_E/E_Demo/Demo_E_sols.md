---
margin: {top: 0.45in, right: 0.45in, bottom: 0.45in, left: 0.45in}
fontsize: 10pt
linestretch: 1
plass:
  number-equations: false
  page-numbers: {show: false}
---

# ECON 0100 | Demo E

::: solution

# Solutions

:::

*Answers and work are shown in the red blocks. Each skill earns **Pass** or **Not Yet**; the first red block under each skill says what a Pass shows.*

## The Duel of Diagon Alley’s Dwindling Dealers

One dealer binds its own spell books. The table shows how many books the shop binds in a day with each number of binders. Each binder is paid 120 coins a day. The shop pays 1,200 coins a day in rent. Each row’s marginal cost is the cost of adding that book.

::: {.table style=grid inset=4pt columns="auto auto 1fr 1fr 1fr 1fr 1fr" fills=r0:gray-dark valign=middle}

| **Binders** | **Books** | **Marginal product** | **Variable cost** | **Total cost** | **ATC** | **MC** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | 0 | — | 0 | 1,200 | — | — |
| 1 | 10 | **[10]{.red}** | 120 | 1,320 | 132 | 12 |
| 2 | 18 | 8 | **[240]{.red}** | **[1,440]{.red}** | 80 | 15 |
| 3 | 24 | **[6]{.red}** | 360 | 1,560 | **[65]{.red}** | **[20]{.red}** |
| 4 | 28 | 4 | 480 | **[1,680]{.red}** | **[60]{.red}** | 30 |
| 5 | 30 | **[2]{.red}** | **[600]{.red}** | 1,800 | 60 | **[60]{.red}** |

:::

::: solution

Marginal product is the books the added binder adds: $10 - 0 = 10$, $24 - 18 = 6$, $30 - 28 = 2$. Variable cost is 120 coins for each binder: $2 \times 120 = 240$ and $5 \times 120 = 600$. Total cost adds the rent: $1{,}200 + 240 = 1{,}440$ and $1{,}200 + 480 = 1{,}680$. $ATC$ is total cost divided by books: $1{,}560 / 24 = 65$ and $1{,}680 / 28 = 60$. $MC$ is the added cost divided by the added books: $120 / 6 = 20$ and $120 / 2 = 60$.

:::

::::: {.columns gutter=1.5em}

:::: column

### E1.1 | Production Functions

::: solution

**Pass (E1.1):** Fill in the marginal product, variable cost and total cost blanks, read the table from books back to binders, and see that marginal product falls.

:::

::: {.table style=plain inset=3pt columns="1fr auto"}

|   |   |
| :--- | :--- |
| Binders Needed for 28 Books: | **[4]{.red}** |
| Books When Variable Cost Is 360: | **[24]{.red}** |
| With More Binders, Marginal Product: | $\square$ rises $\quad\boxtimes$ **[falls]{.red}** |

:::

::: solution

28 books is the row with 4 binders. A variable cost of 360 is 3 binders, who bind 24 books. Marginal product goes 10, 8, 6, 4, 2: it falls.

:::

::::

:::: column

### E1.2 | Cost Curves

::: solution

**Pass (E1.2):** Fill in the $ATC$ and $MC$ blanks, split $ATC$ into $AFC$ and $AVC$, and find the lowest $ATC$ where marginal cost meets it.

:::

::: {.table style=plain inset=3pt columns="1fr auto"}

|   |   |
| :--- | :--- |
| At 24 Books, AFC and AVC: | **[50]{.red}** and **[15]{.red}** |
| From 18 to 24 Books, ATC: | $\boxtimes$ **[falls]{.red}** $\quad\square$ rises |
| The Lowest ATC: | **[60]{.red}** |
| The Shop’s Marginal Cost Is: | $\square$ constant $\quad\boxtimes$ **[rising]{.red}** |

:::

::: solution

$AFC = 1{,}200 / 24 = 50$ and $AVC = 360 / 24 = 15$, which add to the $ATC$ of 65. From 18 to 24 books the marginal cost of 20 is below the $ATC$ of 80, so it pulls the average down. The lowest $ATC$ is 60, where the marginal cost of 60 meets it. Marginal cost rises from 12 to 60 because each added binder adds fewer books.

:::

::::

:::::

  

\newpage

Spell books sold on Diagon Alley are identical no matter the dealer and have long been sold by many shops on Diagon Alley, with the number of sellers staying constant in the last 200 years. Each dealer has a marginal cost of $MC = 20 + 10q$, where $q$ is the books it sells in a day, and a fixed cost of 20 coins a day that it pays this period even if it sells nothing.

::::: {.columns gutter=1.5em}

:::: column

### E2.1 | The Competitive Firm

::: solution

**Pass (E2.1):** Choose the quantity where price equals marginal cost, get profit from $(P - ATC) \times q$, and compare the loss from operating with the loss from shutting down.

:::

::: {.table style=plain inset=3pt columns="1fr auto"}

|   |   |
| :--- | :--- |
| **If the market price is 60 coins:** |   |
| a) Calculate and graph the best quantity ($q^*$). | **[4 books]{.red}** |
| b) Calculate and graph profit if $ATC^* = 45$. | **[60 coins]{.red}** |

:::

::: solution

a\) A price taker’s marginal revenue is the price. $P = MC$: $60 = 20 + 10q$, so $q^* = 4$.\
b\) $(P - ATC^*) \times q^* = (60 - 45) \times 4 = 60$.

:::

::: {.table style=plain inset=3pt columns="1fr auto"}

|   |   |
| :--- | :--- |
| **At 30 coins, the best output is 1 book:** |   |
| c) Calculate profit from operating if $ATC^* = 45$. | **[−15 coins]{.red}** |
| d) Calculate the profit from shutting down. | **[−20 coins]{.red}** |
| e) Should the firm operate or shut down? | **[operate]{.red}** |

:::

::: solution

c\) $(30 - 45) \times 1 = -15$, a loss of 15.\
d\) Shut down, the firm sells nothing and still pays its fixed cost: $-20$.\
e\) Operate. Losing 15 is better than losing 20.

:::

::::

:::: column

### E2.2 | Entry, Exit & Long Run

::: solution

**Pass (E2.2):** Say that profit draws firms in, put the long-run price at the lowest $ATC$, and after the tax find the new price, the market output, and that the number of firms falls.

:::

Each shop’s average total cost is lowest at 2 books a day, where it is 40 coins. The market’s demand is $D: P = 190 - Q$.

::: {.table style=plain inset=3pt columns="1fr auto"}

|   |   |
| :--- | :--- |
| f) At a price of 60 coins, do firms enter or exit? | **[enter]{.red}** |
| g) Find and graph the long-run price. | **[40 coins]{.red}** |

:::

::: solution

f\) At 60 each firm makes a profit of 60, so firms enter. Supply rises and the price falls.\
g\) Entry stops when profit is zero, at the lowest $ATC$: 40 coins. Each firm sells 2 books, the market buys $190 - 40 = 150$, so there are 75 firms.

:::

::: {.table style=plain inset=3pt columns="1fr auto"}

|   |   |
| :--- | :--- |
| **Then every book sold is taxed 10 coins:** |   |
| h) Find the long-run price after the tax. | **[50 coins]{.red}** |
| i) Find the market output after the tax. | **[140 books]{.red}** |
| j) Does the number of firms rise or fall? | **[falls]{.red}** |

:::

::: solution

h\) The tax lifts every firm’s $ATC$ by 10, so the lowest $ATC$ and the long-run price are 50.\
i\) $Q = 190 - 50 = 140$.\
j\) Each firm still sells 2 books, so $140 / 2 = 70$ firms remain. The number falls from 75.

:::

::::

:::::

:::: {.columns gutter=1.5em}

::: column

**One Firm**\
![](figures/Demo_E_sols_1.svg){width=100%}

:::

::: column

**The Market**\
![](figures/Demo_E_sols_2.svg){width=100%}

:::

::::

\newpage

This all changed when Petunia began buying up the sellers of spell books. After a five year period of consolidation, every spell book on Diagon Alley came from one large bindery, **Petunia’s Pages**.

Petunia’s Pages faces the whole market’s demand, $P = 190 - Q$, so its marginal revenue is $MR = 190 - 2Q$. Its marginal cost is $MC = 10 + 3Q$.

::::: {.columns gutter=1em}

:::: {.column width=60%}

### E3.1 | Monopoly Price & Quantity

::: solution

**Pass (E3.1):** Set $MR = MC$ for the quantity, read the price from demand, and calculate profit.

:::

::: {.table style=plain inset=4pt columns="1fr auto"}

|   |   |
| :--- | :--- |
| a) Graph and calculate the firm’s profit max quantity ($q^*$). | **[36 books]{.red}** |
| b) Graph and calculate the firm’s profit max price ($P^*$). | **[154 coins]{.red}** |
| c) Graph and calculate the firm’s maximal profit ($\pi^*$) if $ATC^* = 104$. | **[1,800 coins]{.red}** |

:::

::: solution

a\) $MR = MC$: $190 - 2Q = 10 + 3Q$, so $5Q = 180$ and $q^* = 36$.\
b\) The price comes from demand, not from $MR$: $P^* = 190 - 36 = 154$.\
c\) $(154 - 104) \times 36 = 1{,}800$, the shaded box.

:::

### E3.2 | Market Power & Deadweight Loss

::: solution

**Pass (E3.2):** Find the efficient quantity where demand meets marginal cost, and the deadweight loss as the triangle between them from the monopoly quantity to the efficient one.

:::

::: {.table style=plain inset=4pt columns="1fr auto"}

|   |   |
| :--- | :--- |
| d) Graph and calculate the socially efficient quantity. | **[45 books]{.red}** |
| e) Graph and calculate the monopolist’s DWL. | **[162 coins]{.red}** |
| f) How much higher is the monopolist’s price than the price at the efficient quantity? | **[9 coins]{.red}** |

:::

::: solution

d\) Demand meets marginal cost: $190 - Q = 10 + 3Q$, so $4Q = 180$ and $Q = 45$.\
e\) At 36 books buyers pay 154 and the marginal cost is $10 + 3(36) = 118$. The triangle is $\tfrac{1}{2} (45 - 36)(154 - 118) = 162$.\
f\) At 45 books the price is $190 - 45 = 145$, so the monopolist charges $154 - 145 = 9$ more.

:::

::::

:::: {.column width=40%}

![](figures/Demo_E_sols_3.svg){width=100%}

::::

:::::

 

\newpage

Petunia’s brother Vernon opens **Vernon’s Volumes** on Diagon Alley with an identical bindery. The price is now $P = 190 - (q_P + q_V)$, so Petunia’s Pages has $MR_P = 190 - 2q_P - q_V$, and $MC_P = 10 + 3q_P$. This market is symmetric.

::::: {.columns gutter=1em}

:::: {.column width=60%}

### E4.1 | Best Responses in a Duopoly

::: solution

**Pass (E4.1):** Set $MR_P = MC_P$ and write the best response as an equation in the rival’s quantity, then use it for a given quantity.

:::

::: {.table style=plain inset=4pt columns="1fr auto auto" aligns=r1c0:default}

|   |   |   |
| :--- | --- | :--- |
| a) Find and graph both firms’ best responses. | $q_P =$ | **[$36 - \tfrac{1}{5} q_V$]{.red}** |
|   | $q_V =$ | **[$36 - \tfrac{1}{5} q_P$]{.red}** |
| b) If Vernon’s Volumes sells 20 books, how many does Petunia’s Pages choose to sell? |   | **[32 books]{.red}** |

:::

::: solution

a\) $MR_P = MC_P$: $190 - 2q_P - q_V = 10 + 3q_P$, so $5q_P = 180 - q_V$ and $q_P = 36 - \tfrac{1}{5} q_V$. Vernon’s is the mirror image.\
b\) $q_P = 36 - \tfrac{1}{5}(20) = 32$.

:::

### E4.2 | Duopoly Equilibrium

::: solution

**Pass (E4.2):** Solve the two best responses together, then find the price from demand and each firm’s profit.

:::

::: {.table style=plain inset=4pt columns="1fr auto"}

|   |   |
| :--- | :--- |
| c) Calculate and graph the Nash equilibrium quantities. | **[30 books each]{.red}** |
| d) Calculate the Nash equilibrium price in this market. | **[130 coins]{.red}** |
| e) Calculate each firm’s profit if $ATC^* = 103$. | **[810 coins each]{.red}** |
| f) How much lower is this price than the monopolist’s price? | **[24 coins]{.red}** |

:::

::: solution

c\) The market is symmetric, so $q = 36 - \tfrac{1}{5} q$, $\tfrac{6}{5} q = 36$, and each sells 30: where the two lines cross.\
d\) $P = 190 - (30 + 30) = 130$.\
e\) $(130 - 103) \times 30 = 810$ each.\
f\) The monopolist charged 154, so the price is $154 - 130 = 24$ lower.

:::

::::

:::: {.column width=40%}

![](figures/Demo_E_sols_4.svg){width=100%}

::::

:::::
