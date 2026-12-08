# Part F Practice Bank

Every Part F practice handout from past semesters, plus this fall's versions of anything that was changed after it was built. Merged on 2026-12-03 from the three per-episode `Practice_Bank` folders (F1 The Consumer's Problem, F2 Factor Markets, F3 Linked Markets), which are now gone. Every move was a `git mv`, so each file's history follows it.

**Nothing was deleted.** Reissues, rewordings and pieces split out of a whole handout all stay here under their own names. `_archive/` holds identical copies only (four solution PDFs that had been filed in more than one folder).

How to read a name:

- **Story slug**: `nevilles-problem`, `mollys-problem` (Yorkshire puddings, the Classwork), `mollys-budget` (butter beer, the Vignette), `lunas-problem`, `hagrids-problem`, `wandmaker` (the duopoly question that shared Homework 6 with Luna; it is Part E material).
- **Semester** comes from each file's source header. `_F26` files are this fall's handouts as built or posted before the 2026-12-03 swap.
- **`_q1`, `_q2-q3`** are pieces split out of a whole handout; the whole handout is the file with the same name and no piece suffix.
- **`_extract`, `_vhw`, `_dec10`, `F24b`** are other copies of the same handout (extracted from the print, or a reissue). They differ in markup or in the preamble and due date.
- **`_sols`** PDFs are ink keys. The three `_handwritten` ones carry no typed heading, so they keep the Vignette number they were filed under.

## Stories by practice type (Fall 2026, from 2026-12-03)

Taylor's call on 2026-12-03: each practice type tells one story across Part F.

| Type | Story | F1 | F2 |
|---|---|---|---|
| Exercise | Molly, a Herbologist: roast beef sandwiches and Yorkshire puddings | Molly's Problem: 100 galleons, sandwiches at 4, puddings at 2 | Molly's Problem: the film, the maladies, new pudding stands |
| Vignette | Neville, in the delivery industry: treacle tarts ($T$, vertical; pumpkin pasties until 2026-12-03, changed so the good does not share P with price) and chocolate frogs | Neville's Problem, the consumer's problem: Q1 changes in the budget on one graph: a) the budget constraint, b) a price change (escaped frogs), c) a raise, then fewer tart stands, a holiday surge in frog buyers | Neville's Budget, the labor market only: the holiday delivery surge, Owl Post, Apparition Licences |
| Homework | Hagrid: pumpkins and butter beer (F1); Charlie Weasley, a dragon keeper: treacle tarts and cauldron cakes (F2, from 2026-12-05) | Hagrid's Problem | Charlie's Problem: A Dangerous Season, Cheaper Tickets. Until 2026-12-05: four concept questions, with Q5 Creature Keepers as Claude's proposal, not on the posted PDF |

Before the swap the Exercises were Neville (F1) and Molly (F2) and both Vignettes were Molly, so Vignette F2 repeated Exercise F2 word for word apart from the good.

## Built from this bank (Fall 2026)

| Built | Uses | Source |
|---|---|---|
| Exercise F1 | Neville's Problem retold with Molly: same numbers and answers. Warmup (Left and Right Shoes) is Taylor's, new this fall | `Classwork_F1_nevilles-problem_F24`; as posted with Neville: `Exercise_F1_nevilles-problem_F26` |
| Exercise F2 | Molly's Problem, unchanged by the swap | `Classwork_F2_mollys-problem_F24` |
| Vignette F1 | One page. Q1 is changes in the budget: a) is Luna's Problem Q1 with Neville, new numbers (60 coins, tarts 3, frogs 5) and Taylor's rewording, b) is a one-line price change written by Claude (a shipment of frogs escapes and their price doubles; Claude's sentence, edited and kept by Taylor), c) is the raise, cut by Taylor to the budget constraint. Holiday Surge (Q3) opens with Claude's marked sentence making the shift more buyers (visitors buying gifts). The indifference curve part (Luna's Q2) came out for b). Q2 and Q3 are fewer stands and the holiday surge. The raise and Q2, Q3 are Molly's Budget retold with Neville and reworded by Taylor on 2026-12-03 | `Homework_F_lunas-problem-surge_F22` Q1, Q2; `Vignette_F1_mollys-budget_F24`; as built with Molly: `Vignette_F1_mollys-budget_F26` |
| Vignette F2 | The labor market only, retold with Neville: Q1 Holiday Delivery Surge (in place of Curing Magical Maladies). New Butter Beer Shops came out on 2026-12-03. One page, three questions. Q2 Owl Post (demand for labor falls) and Q3 Apparition Licences (supply of labor falls) were written by Claude and approved by Taylor on 2026-12-03, when Owl Post took the place of A Popular Film. Prints as the back of `../F2_Factor_Markets/Vignette/Vignette_F1_F2` | `Vignette_F2_mollys-budget_F24`, with the surge from `Classwork_F1_nevilles-problem_F24` Q4; as built with Molly: `Vignette_F2_mollys-budget_F26` |
| Homework F1 | Hagrid's Problem, verbatim | `Homework_F_hagrids-problem_F24b` |
| Homework F2 | Charlie's Problem, written 2026-12-05 on the pattern of Molly's Problem (Exercise F2) with both shifts reversed; see the source note in the handout | not from this bank. The homework it replaced (Q1 to Q4 verbatim, Q5 Claude's): `Homework_F2_factor-markets-practice`, and as built this fall in `../F2_Factor_Markets/_archive/2026-12-05_homework/` |
| Demo F (draft, 2026-12-08, not posted) | Ginny's Problem from Demo F1, word for word but with its own numbers (120 coins, pasties 2, frogs 6, a 60 coin check; it had Homework F1's prices of 1 and 4), as one question per Skillsheet F skill. F1.2 (four bundles and a printed indifference curve) and F2.1's job and shock (Ginny makes brooms; the demand for broom makers rises) are Claude's, marked. The income and substitution effect sentence and the two "Use words …" sentences are struck | `../F_Demo/Demo_F.md`, `Demo_F_sols.md` |
| Demo F1, Demo F2 | Ginny's Problem (from a past MiniExam) and Luna's harvest story with a Holiday Tax | `../F_Demo/`; Luna's harvest: `Homework_F_demo_wandmaker-luna-harvest_F22` |

## Not used this fall: keep for the next build

| Material | Where | Note |
|---|---|---|
| Luna's Problem, Fall 2022: budget, indifference curve, blight, Holiday Delivery Surge | `Homework_F_lunas-problem-surge_F22` | Neville's Problem with the prices swapped (pasties 2, frogs 4) |
| Luna's Problem, Fall 2021, with Part D: the Ministry's 10-galleon check | `Homework_6_lunas-problem-check_F21_q2`, whole in `Homework_6_wandmaker-lunas-problem_F21` | An income change by transfer; nothing this fall uses it |
| Luna's harvest story with its original Part D, the 10-galleon check after a price fall | `Homework_6_demo_wandmaker-luna-harvest_F21`, `_F22`, `Homework_F_demo_…_F22` | Demo F2 uses the story with a Holiday Tax instead |
| New Butter Beer Shops (a change in the market for a good carried into the consumer's problem) | `Vignette_F2_mollys-budget_F24_q1` | Taken out of Vignette F2 on 2026-12-03, when F2 became the labor market only; it did not fit Vignette F1's two pages. Exercise F2 Q4 has the Yorkshire pudding version as extra practice |
| A Popular Film, broomstick-delivery version (supply of labor rises), with its solution and solved graphs | `Vignette_F2_nevilles-budget_F26_four-questions` (+ `_sols`), Q3 | Came out of Vignette F2 on 2026-12-03 for Owl Post; Exercise F2 has the Herbology version |
| Curing Magical Maladies, butter-beer version | `Vignette_F2_mollys-budget_F24` Q2 | Exercise F2 has the Yorkshire pudding version |
| The income and substitution effect sentences | Neville Q3, Luna Q3 and Part C, the Demos | Not taught in this fall's F1; struck or dropped from every handout |
| The combined two-sided Vignette (Luna on the F1 side; the delivery surge and two Molly questions on the F2 side) | `Vignette_F1_F2_luna-molly_F26` (+ `_sols`, `.pdf`) | Built 2026-12-02, set aside on 2026-12-03 when the swap replaced it |
| Homework F2 Q5 as first proposed: Neville's Holiday Deliveries through the labor market | `../F2_Factor_Markets/_archive/2026-12-05_homework/Homework_F2.md` (+ `_gradescope`, `_sols`) | Claude's wording, never posted |
| Homework F2 Q5 retold with Hagrid: Creature Keepers, with its Gradescope questions, solution and solved graphs | `Homework_F2_factor-markets-practice_F26_creature-keepers` (+ `_gradescope`, `_sols`), Q5 | Claude's wording, never posted. Written here on 2026-12-03; the homework was rewritten as Charlie's Problem on 2026-12-05 before this version was committed, so it was filed here on 2026-12-06 |
| Wandmaker's Dilemma (asymmetric duopoly, with a subsidy) | the three `Homework_6_…wandmaker…` files | Part E material that shared a homework with Luna |

## For the next build

- The F1 animation (`../F1_The_Consumers_Problem/F1_Animation.py`) and `F1_Notes.md` still show Neville on the Exercise F1 cards (the shoes warmup and Q1 to Q4). They need Molly, sandwiches and puddings to match the handout.
- The source notes inside this fall's handouts cite the old paths (`Practice_Bank/_archive/Vignette_F1_v2.md` and the like). The table below maps them.

## Old names

| Was | Now |
|---|---|
| F1 `Classwork_F1_v1` | `Classwork_F1_nevilles-problem_F23` |
| F1 `_archive/Classwork_F1_v2` | `Classwork_F1_nevilles-problem_F24` |
| F1 `Classwork_F1_sols.pdf` | `Classwork_F1_nevilles-problem_sols.pdf` |
| F1 `Classwork_F1_sols_2.pdf` | `Classwork_F2_mollys-problem_sols.pdf` (its heading is Classwork F2) |
| F1 `Homework_6_demo_v1` | `Homework_6_demo_wandmaker-luna-harvest_F22` |
| F1 `Homework_6_demo_v2` | `Homework_F_demo_wandmaker-luna-harvest_F22` |
| F1 `Homework_F_v1` | `Homework_6_lunas-problem-check_F21_q2` |
| F1 `Homework_F_v2` | `Homework_F_lunas-problem-surge_F22` |
| F1 `Homework_F_v3` | `Homework_F_lunas-problem-surge_F22_extract` |
| F1 `Homework_F_v4` | `Homework_F_hagrids-problem_F23` |
| F1 `Homework_F_v5` | `Homework_F_hagrids-problem_F23_extract` |
| F1 `Homework_F_v6` | `Homework_F_hagrids-problem_F24` |
| F1 `Homework_F_v7` | `Homework_F_hagrids-problem_F24_dec10` (filed as 24F; its PDF is due Sunday, December 10) |
| F1 `Homework_F_v8` | `Homework_F_hagrids-problem_F24_vhw` |
| F1 `_archive/Homework_F_v9` | `Homework_F_hagrids-problem_F24b` |
| F1 `Vignette_F1_v1` | `Vignette_F1_mollys-budget_F24_q1` |
| F1 `_archive/Vignette_F1_v2` | `Vignette_F1_mollys-budget_F24` |
| F1 `Vignette_F1_sols.pdf`, `Vignette_F1_sols_2.pdf` | `Vignette_F1_sols_handwritten.pdf`, `Vignette_F1_sols_handwritten_2.pdf` |
| F2 `Classwork_F2_sols.pdf` | `_archive/Classwork_F1_nevilles-problem_sols_copy2.pdf` |
| F2 `Classwork_F2_sols_2.pdf` | `_archive/Classwork_F2_mollys-problem_sols_copy2.pdf` |
| F2 `Vignette_F2_sols.pdf` | `Vignette_F2_sols_handwritten.pdf` |
| F2 `_archive/Classwork_F2_v1` | `Classwork_F2_mollys-problem_F23_q2-q3` |
| F2 `_archive/Homework_F2_v1` | `Homework_F2_factor-markets-practice` |
| F2 `_archive/Vignette_F2_v1` | `Vignette_F2_mollys-budget_F24_q2-q3` |
| F3 `Classwork_F2_sols.pdf` | `_archive/Classwork_F2_mollys-problem_sols_copy3.pdf` |
| F3 `Classwork_F2_v1` | `Classwork_F2_mollys-problem_F23_q1` |
| F3 `Homework_6_v1.pdf` | `Homework_6_wandmaker-lunas-problem_F21.pdf` |
| F3 `Vignette_F2_sols_new.pdf` | `_archive/Vignette_F2_sols_handwritten_copy2.pdf` |
| F3 `Vignette_F2_v2` | `Vignette_F2_mollys-budget_F24_q1` |
| F3 `_archive/Classwork_F2_v2` | `Classwork_F2_mollys-problem_F24` |
| F3 `_archive/Homework_6_demo_v1` | `Homework_6_demo_wandmaker-luna-harvest_F21` |
| F3 `_archive/Homework_6_v1` | `Homework_6_wandmaker-lunas-problem_F21` |
| F3 `_archive/Vignette_F1_v1` | `Vignette_F1_mollys-budget_F24_q2-q3` |
| F3 `_archive/Vignette_F2_v1` | `Vignette_F2_mollys-budget_F24` |
| `F2_Factor_Markets/Vignette/Vignette_F1_F2` | `Vignette_F1_F2_luna-molly_F26` |
