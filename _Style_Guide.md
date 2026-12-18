# ECON 0100 Video Series — Graphite Style Guide (v1, 2026-08-26)

*Preferences consolidated from Taylor's B1/B2 animation session, 2026-09-15,
with the title/subtitle/beat-text hierarchy revised in the C1 review, 2026-10-07.
The current rules below incorporate those corrections; dated decisions in §9
preserve the history.*

*Economics from scratch.* One cohesive story in six Parts; the visual system has to
carry continuity across ~30 episodes made over a year, by more than one pair of
hands. This guide is the contract: it settles every choice that recurs, explains
*why* each choice was made (so you can extend it without breaking it), and names
the ones still open.

**How to use this guide**

- **Writing a new episode?** Read §0–§3 once in full (identity, frame, color,
  type — the things you must never improvise), then use §4–§8 as reference while
  you build. Read §8's animator workflow before interpreting or delegating beats.
  `B1_Demand/03_Code.py` and `B2_Supply/03_Code.py` are the current references
  for graph choreography; B2 is the reference for flat, editable code. Use the
  specific prior episode Taylor names when a sequence is to be copied.
- **Porting or fixing old work?** Go straight to §10; it's a checklist.
- **Quick lookup?** Search by role: typography in §3, graph/math and surplus sequences in §4, animation grammar in §6, and the animator workflow in §8.

Taylor's latest explicit instructions take precedence over this guide. Where
this guide and older code disagree, use the current guide, subject to the
faithful-first-pass rule in §8. Import shared colors and styling from
`_assets/style.py`; keep simple layout, timing, and bar-width constants visible
in `construct()` so Taylor can edit them. Do not change shared assets or other
episodes merely to implement a change scoped to one episode.

The brand system itself lives in the **Graphite repo** (`~/Projects/Graphite`,
sibling to this one): canonical token values in `tokens.json`, the palette
checker (`node tools/check_palette.mjs` after any color change), and the design
documents. The rationale, before/after mockups, and validation evidence are in
the Graphite design document:
https://claude.ai/code/artifact/24060dd6-bb64-4ebb-aa94-e9e81cab29f7
This guide is the *application* of that system to ECON 0100 — animators only
need this file; change token values in Graphite first, then propagate here and
to `style.py`.

---

## 0. The identity

**Graphite is a lecture hall after dark: a graphite ground, Computer Modern
voices, and a small set of named colors that mean the same thing everywhere
they appear.** The system spans three surfaces — the stage (video), the desk
(course sites, notes, exams), and the poster (thumbnails, end-cards) — as one
world seen at three distances.

Five things together make the look ours; no one of them alone does:

1. **The 2:1 stage.** Wider than anyone else's math video, chosen so many cards
   fit side by side.
2. **The title architecture.** A flush-left azure topic title, an optional grey
   subtitle for context, and yellow text for the specific action, question, or
   takeaway of the current beat. Leave generous space around the model.
3. **Words as glyphs.** A colored letter or word *is* the illustration:
   `10 C = 40 S` with C in carrot-orange and S in spinach-green, *Apple* in
   green instead of a drawing of an apple. No icons, no stick figures, no
   clip art — when a drawing is truly needed (a house, tickets), it's an INK
   outline. This is a principle, not a habit: before drawing anything, ask
   whether a colored word does the job.
4. **The raster wordmark.** The pixel-flicker MICROECONOMICS mark. It is the
   brand device beyond the bumper too: favicon, site header, channel avatar,
   end-card, thumbnail badge.
5. **One law for color: every hue on screen is a noun** (§2). Color is never
   decoration.

What this is *not*: the stock manim look. We inherited manim's skeleton, not
its wardrobe — the default palette, pure-yellow highlights, and white axes are
all out of spec.

## 1. Frame and layout

| | Rule |
|---|---|
| Aspect | **2:1**, 2160×1080 (`pixel_width = 2 * pixel_height`). Chosen deliberately: "wide aspect makes it easy to show many cards." Crops cleanly to 16:9 for YouTube thumbnails. |
| FPS | **15 fps** is the preferred animation cadence, including viewer playback. Taylor tried and approved its deliberately stepped, flip-book feel; do not silently restore 30 or 60 fps for final output. In ManimL, B1/B2 set both `default_camera_config = {'fps': 15}` and `self.camera.fps = 15` because the viewer may otherwise override the scene default. |
| Background | `BG #212121` everywhere — the same graphite as the websites (changed from #1f1f1f in v0; imperceptible on screen, meaningful in the system). No white-ground scenes (E2/E3/E4/C2 legacy files are out of spec). |
| Safe area | Use the title's 0.4-unit top and 0.6-unit left margins (§3). Leave space between titles, graph headings, and unit captions; do not crowd tick numerals or quantity readouts. Bottom definitions have their own 0.05-unit bottom margin (§3). |
| Vertical centering | Body content is **vertically centred in the band between the title and the reserved bottom strip** (the strip holds definition lines, math rows, stored results — it is never body). Peer objects on one screen — a card column and a graph, two panels — share **one common vertical centre**, so the screen reads as a single block instead of a stack shoved under the title. In code: name the band once (`BODY_TOP` / `BODY_BOTTOM` / `BODY_MID`) and place every body object against it, rather than hand-tuning a `shift` per object. (Added 2026-08-31 from the A2 director's pass; the co-op screen's farm column and graph were 0.4 apart and both riding high.) |

**Four modes** describe the available stage layouts. They are not separate
storyboard fields; the beat's action makes the layout apparent:

- `cam` — face to camera, full frame. No animation.
- `anim` — animation full frame.
- `split` — animation on the **left**, face on the **right**, both in rounded-corner boxes on a grey ground, video box on black ("the video could be the animation on one side and a face the camera video on the other side").
- `notes` — a principle line or definition as a full-frame card (one sentence, body size). The accumulating side panel was tried and dropped as too cluttered; `style.NotesPanel` remains available if a later episode wants it.

Transitions between modes happen at beat boundaries only. Within a beat the mode is fixed.

**Keep the page clean.** The animation supports the spoken explanation; it does
not transcribe it. Prefer a title, the model, useful on-model labels, and the
current definition. Put price, quantity, and area labels on or beside their
graph features instead of accumulating a sidebar of prose and readouts. Reserve
the right-hand calculation area for actual math. A recap may retain a concise
list of gold terms with white definitions beside the graph; Taylor explicitly
liked that use of text. Remove highlights and annotations that have no teaching
job in the current beat.

## 2. Color

Every color is a **semantic token**. Episodes never name a raw manim color; they
use the token, so a change propagates. Three rules govern the whole palette:

- **Every hue is a noun.** A color appears on screen only because it *means*
  something (demand, Molly, a defined term). Never decorate with color.
- **Azure is reserved for the course's own voice** — titles on stage, links and
  accents on the web, the wordmark. It is never a curve, a fill, or a character.
  (Decided 2026-08-26; this is why demand is teal, not blue-blue.)
- **Marks and text are different jobs.** The six *marks* (§2b) are the persistent
  model colors. `DEFINITION` gold belongs to terms and current-beat teaching
  text, not curves. `FOCUS` yellow may mark temporary measurements such as a triangle's height and base, with
  matching yellow labels and numbers; it is not a persistent curve color.

The values are not eyeballed: they were stepped in OKLCH for the graphite ground
and run through a CVD validator (Machado protan/deutan simulation, OKLab ΔE)
against the sets of colors that actually share a screen. The old manim defaults
fail measurably (supply-orange vs guide-red at ΔE 9.1 where the floor is 15;
purple at chroma 0.096 reads grey; pink↔purple at CVD ΔE 2.5). Where two hues
are confusable under deuteranopia (red/green above all), **lightness carries the
difference** — crimson sits dark, mint sits light, teal sits deep. Full evidence
tables are in the Graphite document. Two documented deviations from dashboard
convention: the mark-lightness ceiling is relaxed to OKLCH L 0.75 (a 4-px curve
on a projected stage needs more luminance than a dashboard bar), and guide-red
sits at 3.2:1 contrast in the original palette validation. The later B1/B2
treatment uses that same red for selected-value labels as well as guides, while
axis names remain white (§4).

### 2a. Ground and voice (text tokens)

| Token | Value | On BG | Use |
|---|---|---|---|
| `BG` | `#212121` | — | the one ground, video and web |
| `INK` | `WHITE` | 16.5:1 | body text, curve labels |
| `MUTED` | `#696969` | 3.0:1 | **geometry only**: axes, ticks, ghosted/"before" curves, DWL |
| `CAPTION` | `#9E9E9E` | 6.0:1 | **muted text**: subtitles, stored results, axis captions. (New in v1 — MUTED at 3.0:1 is below the 4.5:1 text floor and is the first thing YouTube compression eats. If it's words, it's CAPTION; if it's lines, it's MUTED.) |
| `TITLE` | `#4A8FF0` | 5.1:1 | the brand azure. Titles only — see the reservation rule above. (Was #0096FF.) |
| `DEFINITION` | `#E5C044` | 8.9:1 | defined terms and the entire current-beat teaching line: an action, question, definition, or takeaway (§3). (Was #FFD700 — softened; still unmistakably gold, no longer a highlighter.) |
| `FOCUS` | `#FFE14D` | 13.4:1 | transient attention: wiggles, the optimum dot, the framebox, principle lines in E. The bright step of the same gold family (was pure YELLOW). Never a persistent curve color. |
| `RED_TEXT` | `#F2959B` | 7.3:1 | **red words and numbers** (`GUIDE_TEXT`, `BUDGET_TEXT`): readouts, their symbols, and red terms in equations. The mark `RED` `#C63944` is 3.1:1 on the ground, under the 4.5:1 text floor, and a colorblind student found it hard to read (2026-11-29). If it's red words, it's `RED_TEXT`; if it's a red line, dot or fill, it's `RED`. |
| `ON_FILL` | `BG` | — | text sitting on a solid token-colored fill (e.g. the farm card) |

**Yellow teaching text**: use `DEFINITION` gold for the entire line stating
what is happening, being asked, or being learned in the current beat. Its normal
place is the reserved bottom strip. Titles name the main topic in `TITLE` azure;
optional subtitles supply context in `CAPTION` grey. Do not move the beat's
question into either heading role. This supersedes the question-title rule
(2026-10-07). `FOCUS` remains the separate token for temporary model highlights.

**The yellow line does not repeat the screen (2026-11-30).** Do not put a
detail in the yellow line that is already shown somewhere else on screen. If
the graph, an axis readout, a label or a panel shows a number or a name, the
line states the idea and leaves the value to the mark that carries it: “Compare
e with another bundle, f.”, not “…f: 30 of A and 20 of B.” beside guides that
read 30 and 20. A number belongs in the line only when the line is the one
place it appears.

**The yellow line is one line (2026-11-30).** It never wraps to a second
line. Keep it to about 70 characters at `DEFINITION_SCALE`; if the idea needs
more, cut the detail the screen already shows or split it across two beats.

**Carry meaning from graph to math.** Price, selected quantity, and MB/MC
readouts are `GUIDE` red, including the corresponding symbols and substituted
numbers in equations. `CS` and its area label use `DEMAND`; `PS` uses `SUPPLY`;
expenditure and cost labels use `GOV` green when those areas are being taught.
Height/base marks, labels, and substituted measurements use `FOCUS` yellow.
Keep neutral operators and surrounding prose white. Do not introduce a new
color for every label. Names can be white or `CAPTION` grey, and unused diagram
regions can remain blank. Avoid a screen where the same hue ambiguously means
both a good and an unrelated curve; do not invent a replacement palette without
settling that choice with Taylor.

**MR and coordinate conventions (2026-11-16).** Throughout the course, marginal
revenue uses the same `BLUE` / `DEMAND` as E2, including its curve, label, and
worked MR result. Prices and selected quantities use `GUIDE` red in both the
graph and the algebra; their guide lines are red and dashed. This includes the
socially efficient quantity. Plain axis names and ordinary tick numerals keep
their roles below. Apply these conventions to E3 today; other episodes can adopt
them when next edited.

### 2b. Marks (the six curve colors)

The only colors allowed to persist on the model. Same token, same meaning, every
Part. The token names keep manim's names (`BLUE`, `ORANGE`, …) so importing
`style.py` shadows manim's constants and even un-ported code drifts toward spec —
but note `BLUE`'s *value* is a deep teal.

| Token | Value | Market (B–E) | Part A | Games | Consumer (F) |
|---|---|---|---|---|---|
| `BLUE` | `#128A9B` (deep teal) | `DEMAND` (MB, also MSB when needed); MR; CS fill | `MOLLY` | `COL_PLAYER` (them / Player 2) | `GOOD_A` (x-axis), `INDIFFERENCE` (one color for all indifference curves — F1's three-color set is out of spec); optimum dot is `FOCUS` with `MUTED` dashed drop-lines |
| `ORANGE` | `#E2803A` | `SUPPLY` (MC, also MSC); PS fill | `CARROTS` | — | — |
| `GREEN` | `#34B57A` | `GOV` (tax revenue / subsidy cost / "expenditure") | `SPINACH` | `EFFICIENT` cell box | `GOOD_B` (y-axis) |
| `RED` | `#C63944` | `GUIDE`: dashed P\*/Q\* lines, equilibrium dot, readouts. One accent, always red. | `ANDREW` | `NASH` cell box | `INCOME`, `BUDGET` |
| `PURPLE` | `#A99CF2` | `TOTAL` (total surplus as one region) | `CO_OP` (renamed from `GUILD` 2026-09-02 with the prose; `GUILD` stays in `style.py` as a deprecated alias until pre-rename episode code migrates) | — | — |
| `PINK` | `#C95AC0` | `EXT` (the externality wedge) | `TRADE` (exchange lines, post-trade bundles, gains regions) | `ROW_PLAYER` (you / Player 1) | — |

Why demand is teal and not blue-blue: azure is reserved for the voice, and the
teal separates from the azure title at ΔE 12.7 under CVD simulation with an
obvious hue difference — while validating *better* against the other marks than
an azure demand did. It also keeps the cool-vs-warm demand/supply opposition
students know from textbooks. Demand is deliberately the quietest mark (3.9:1) —
it is on screen more than anything else.

### 2c. Fills and derived colors

| Token | Recipe |
|---|---|
| `CS` | `DEMAND` @ fill opacity 0.35 — consumer surplus inherits demand's color |
| `PS` | `SUPPLY` @ 0.35 |
| `TOTAL` fill | `PURPLE` @ 0.35 |
| `DWL` | `MUTED` @ 0.5 — deadweight loss is always grey |
| `GOV` fill | `GREEN` @ 0.35 |
| `POLICY` | same color as the curve, **dashed** — a taxed/shifted curve is the same token, dashed |
| PPF regions | attainable set takes the **owner's** color @ fill opacity; what's lost is ghosted `MUTED`; what's gained is `TRADE` (`ATTAINABLE` / `LOST` / `GAINED` in style.py) |
| Solid cards | a solid party card may use the owner's token and `ON_FILL` text. An allocation diagram uses an `INK` outline, colors only the relevant allocation, and leaves unused space blank; its neutral name need not take the party color. |
| Best-response box | the player's own color; Nash cell `RED` box; efficient cell `GREEN` box; **same size** boxes |
| Number-line roles | color on a number line means a *role*: `EFFICIENT` green = chosen/benefit, `NASH` red = given up/cost (`set_color_of`) |

**Benefit/cost bars with surplus (C1 review, 2026-10-07).** When the same
bar must show both its value and its surplus, use a solid value edge at MB or MC,
a faint base fill at 0.16, and a stronger CS/PS fill at 0.65; this overrides the
single-region 0.35 defaults above for this decomposition. Teal identifies the
buyer, orange the seller. The buyer column reaches MB, with CS above price;
the seller column reaches price/revenue, with MC marked at the top of its cost
region and PS above that boundary. Keep price as a red divider. On the combined
market graph, show faint orange cost below MC, stronger orange PS up to price,
and stronger teal CS above price. Use the short white labels CS and PS inside
their respective surplus regions, placed at each triangle’s centroid. In the
C1 market opening, reveal PS first, then CS, each with its label. Before a
close-up, place one thin yellow (FOCUS) outline box around the selected
one-ton exchange, pause, then zoom into it. Leave the bottom text empty during
this selection pause: no “Look at this exchange” or similar narration.
The box surrounds the full existing bar
slice; it does not widen or recolor the bars. Keep MB teal, MC orange, and the
equilibrium marker red. Do not add yellow dots, separate selection lines, or
extra colored outlines on the bars. At equilibrium, box the last existing
exchange while retaining the red intersection marker.
Do not overlay buyer expenditure on the same
regions. Use green only when the payment itself is being taught. Put labels
outside fills in their semantic colors, or use white inside stronger fills for
contrast. Place CS/PS labels immediately beside their regions, as in B3, without
connector lines. Put MB immediately left of its hard value line and MC immediately right
of its hard value line, at exactly the line’s height. Do not center value
labels beside the filled region. The canonical exchange close-up retains the
Part B buyer/seller spheres and their shadows: teal buyer, orange seller, with
Buyer and Seller beneath the respective spheres. This applies to the first
exchange, the MB = MC equilibrium exchange, and both quantity comparisons,
including their externality versions. Reveal the spheres with the initial
values and keep them visible through price, surplus, and welfare reveals.
Use basic, fully opaque spheres with depth testing enabled. Add and remove
them directly: never opacity-fade a sphere or a group containing one, since
the translucent surface reveals the rear mesh as internal discs. Remove the
people only when leaving the close-up. Text labels never replace the spheres.
Anchor the MB/MC labels to the live bars so
they follow movement, including while fading during a return zoom; grouped
bar/label transforms should preserve that relationship.
Establish units and quantity changes on the market graph. Omit grey
explanatory captions from exchange close-ups: no repeated “average values”
note, quantity-change or one-unit footer, or prose restating the surplus result.
Use the bar labels and yellow teaching line to carry the explanation. When zooming from the market to an exchange, carry the selected bars
into the close-up and back to the same market location; keep a common scale
across close-ups. Separate buyer/seller columns only in the close-up. In the
market, both use identical horizontal bounds for the selected quantity slice
or interval, with the actual curve slopes restored. Match the cost/CS/PS
regions and fade the buyer expenditure base as the columns merge; do not leave
two offset half-width bars in the market. Distinguish an exact marginal value at equilibrium from the
average over a finite lot. A close-up does not need a subtitle when its labels
and yellow teaching line supply the needed context.
At each close-up, first reveal the faint full MB/MC bars, their hard value edges,
and their values. Keep MB/MC labels and the people visible as later information
is added; do not fade and recreate them between reveals. In the C1 opening
review, the market price is already known: show MB/MC, then the price line and
label, then fade in the CS/PS regions and labels. For the first exchange, use
the yellow question “Is there a price that would make this exchange work?”
with the initial values, then fade that question as price appears. Omit a
price question at the MB = MC close-up. At MB = MC, show the price and
equality takeaway without adding surplus regions.
For a welfare comparison, withhold the surplus gap, inequality, and conclusion
until after the values-only pause. In C1’s social-welfare comparisons, carry
the filled EXT region into the close-up with MC: it is already present in
the market. Move that same rectangle aside when explaining the private
decision, then return it filled above MC before the MSC and welfare reveals.
Use one grey sphere labeled Bystanders; move it with EXT to the side and back
to the middle between Buyer and Seller, keeping their sphere and label
baselines aligned. The detached bar gets just its dollar amount, with no
repeated bystander arithmetic. Preserve the earlier many-person buildup in
the initial Negative Externalities scene. Keep discussion pauses between
the private decision, social cost, and welfare result. For a quantity experiment, add or remove individual one-ton bars until a
convenient example is available, then select one actual bar for the close-up.
Added market bars use the same sloping curve boundaries, spacing, and fill
treatment as the existing bars. Do not add horizontal value caps or a
staircase on top of the continuous curves.
That pair represents one ton, and TS is its own benefit minus cost. Do not
replace it with an average over several units or multiply the gap by a batch
size. Choose the unit to get readable numbers.

**Name surplus losses as deadweight loss (DWL).** Introduce it as “a reduction
in total surplus.” In an exchange close-up, retain the signed TS value in
`TOTAL` purple and label the positive lost amount as `DWL` in `INK` beside the
same grey `DWL` gap. An undertaken exchange with negative TS creates DWL;
removing it eliminates that loss. Forgoing an exchange with positive TS also
creates DWL, equal to the forgone surplus. State which action creates or
eliminates the loss in the yellow teaching line. Keep external costs pink:
external damage is not itself DWL, and neither is an ordinary payment or
cost. Aggregate DWL is the surplus forgone relative to the efficient quantity.

## 3. Typography

**Everything is LaTeX.** `Tex` for everything on screen; `MathTex` only for
display equations; `Text` never (font mismatch). Both of the stage's voices
come out of the Tex pipeline.

**CMU Serif is the default for teaching content**: titles, definitions, model
labels, calculations, recap descriptions, and the entire exercise card. Use one
consistent face across the graph and its math. Taylor rejected broad sans-serif
explanatory text as cluttered, then explicitly approved **small CMU Sans axis-unit
captions**, such as “dollars per ton” and “tons per year.” Keep those captions clear
of titles, tick numerals, and moving readouts. **Prose subtitles are also CMU
Sans**, in `CAPTION` grey, close beneath the title; they are an explicit exception
to the serif teaching-content default. This narrows the older blanket
“narrator prose is sans” rule. Existing helpers may still apply `NARRATOR_SANS`;
their default is not a reason to restyle approved serif content.

**Source Sans stays web-only.** The sites pair CMU Serif headings with Source
Sans 3 body; the stage's sans is CMU Sans and only CMU Sans — same pipeline,
matching metrics.

- Sizes by role, not ad-hoc scale: **episode head** 1.5 · **title** 1.2 · **body** 1.0 · **caption** 0.8 · **prose subtitle** 0.6 · **tick numbers** 0.7 · **part card** 3.0. Prose subtitles are the explicit exception to the 0.7 minimum for other teaching text; their smaller CMU Sans treatment keeps context subordinate to the title. Preserve the 2160×1080 render for legibility.
- **Page titles** (`style.title`): `TITLE` azure, **flush left**, small top margin (buff 0.4, left 0.6). Every screen has one; figures don't get their own title — units go in a `CAPTION` **axis caption** beside the axis (`axis_caption`), e.g. title *Unemployment*, caption *rate (%)*.
- **Titles name the main topic**, such as “Competitive Equilibrium,” “Consumer Surplus,” or “Marginal Social Cost.” **Capitalize the first letter of every word in titles**, including articles, prepositions, and conjunctions; retain canonical uppercase abbreviations. Subtitles and teaching lines remain sentence case. Keep the title stable while the animation explores that topic; change it when the topic changes, not whenever quantity changes or a new question is asked. A title is not the current question, action, or conclusion. “Last Time…” and production cards may keep their established wording, with every word capitalized.
- **Subtitles give context only when needed**: the example, assumptions, or scope, such as “A market without externalities.” Use **CMU Sans** (`\textsf` through `subtitle(head, text)`), `CAPTION` grey, and **subtitle scale 0.6** (28.8 points at the default 48-point size, 25% smaller than the former 0.8). Place the subtitle **0.10 units below the title**, left-aligned with it; keep this a tight title–subtitle pair. Use the shared helper's defaults, not `book=True` for prose. Actual stored equations retain serif `book=True` and caption scale 0.8. Omit a subtitle when it adds nothing; do not repeat the title or use this space for the current prompt. Previously established results may remain as quiet context when needed for the next step.
- **Yellow text states the specific thing going on**: the current action, question, definition, or takeaway. Use `DEFINITION` for the whole teaching line in the reserved bottom strip, at the fixed bottom-text size and position below. Change this line as the beat changes: ask “What happens if we increase quantity by one?”, then replace it with “One more trade adds more cost than benefit.” Keep one primary teaching message at a time; do not repeat it in the title or subtitle. On-model labels retain their semantic colors.

  | Topic title (`TITLE`) | Optional context (`CAPTION`) | Current-beat text (`DEFINITION`) |
  |---|---|---|
  | Competitive Equilibrium | A market without externalities | What happens if we increase quantity by one? |
  | Competitive Equilibrium | A market without externalities | One fewer trade removes more benefit than cost. |
  | Negative Externalities | One buyer and one seller | One trade can impose small costs on many other people. |
  | Marginal Social Cost | — | What is the full cost of a trade? |

  These C1 examples illustrate the roles; they are not mandatory wording for other episodes.

- Lists: `VGroup(...).arrange(DOWN, buff=0.4, aligned_edge=LEFT)` under the title, left-aligned with it; never `to_edge(vector)` hacks. Rows that would overflow are scaled to fit the frame width, not wrapped.
- Multi-clause statements (the *Microeconomics tells us…* card): one clause per line, **no bullets**, key phrases in `DEFINITION` gold; a clause that must break continues on an **indented** second line (`\quad`). Use CMU Serif and only the wording needed for the beat.
- **Text entry and replacement**: prefer `FadeIn` for new text. When a title, definition, or explanatory line is replaced in the same position, remove the old text first, then fade the new text in; never superimpose the outgoing and incoming words. This is the B2 treatment Taylor approved on 2026-09-15. Keep tracker-driven numeric rolls and purposeful graph-to-math number transfers. `AddTextWordByWord` is reserved for the bumper label.
- Definitions: in body text or a full-frame definition card, isolate `{{Term}}` and color it `DEFINITION` gold, with the rest in `INK` white. In the bottom teaching strip, color the **whole line** `DEFINITION`, following the current-beat rule above. **All bottom teaching lines use one fixed text size**, including short questions, takeaways, and definitions: match B2 beat 2.b's Individual Quantity Supplied line, `Tex(...).scale(0.7443)` at the default 48-point size (about 35.73 points). Center each bottom teaching line horizontally with `set_x(0)` and keep a tiny 0.05-unit bottom margin. Do not enlarge short lines or fit each sentence to a different size; if a future definition is too long for the 14.8-unit safe width, reflow it at the same size. This supersedes the earlier per-line shrink-to-fit and left-alignment rules (approved 2026-09-15). Full-frame definition cards retain their own body-size treatment. Term appears in the script first ("definitions without definition"), the card comes after.
- Principle lines (*Preferences are rankings.*) are full-frame cards: one sentence, body size, `FadeIn`.
- **Exercise cards**: CMU Serif throughout, gold heading aligned left inside the box, white body slightly indented relative to that heading. Leave balanced internal padding and enough line spacing. B2 uses 0.65 units from the panel's left edge for the heading and another 0.35 for the body. Keep the card to the exercise prompt; avoid extra explanatory sentences that belong in the narration.
- Preference chains read **less-preferred on the left**: `Chocolate Cake ≺ Carrot Cake`, so they dissolve onto a number line without reordering.

## 4. Axes and graphs

- One factory: `axes(x_range, y_range, x_length=10, y_length=5)` → `MUTED` axes, `tips=False`, no ticks by default; tick numbers only when values matter for the argument.
- **Tick numerals are always `MUTED` — never colored by good.** When the goods need their colors on a graph, the **axis captions** carry them (*Carrots* in `CARROTS` orange on x, *Spinach* in `SPINACH` green on y) — the words-as-glyphs principle doing that work. (A1's colored numerals are out of spec.)
- Orientation invariants: **P vertical, Q horizontal** (B–E). **Carrots horizontal, spinach vertical** (A — as rendered in A1; reconcile `Video.py` if it disagrees). **Good A horizontal, good B vertical** (F). Wage vertical, labor horizontal (F2 — decide once).
- **Axis-label positioning is the same across all graphs: vertical label LEFT of its axis, horizontal label BELOW its axis.** For P, use `next_to(ax.c2p(0,y_max), LEFT, buff=.25)`; for Q, use `next_to(ax.c2p(x_max,0), DOWN, buff=.35)`, replacing zero with the corresponding axis-origin coordinate when nonzero. Axis names are plain white `P` and `Q`; red `Q_d`/`Q_s` identify selected quantities, not the axis itself. Unit captions may sit beside those names; keep them clear of ticks, titles, and readouts.
- **Price readouts belong on the vertical axis.** Put a selected or equilibrium price (`P`, `P*`, or `\hat{P}`) just left of that axis, aligned with its price height, and connect it to the market point with a dashed `GUIDE` horizontal line. Do not put the price beside the intersection or elsewhere inside the graph. Keep it anchored to the axis as the graph moves or scales.
- **Graph beside calculations**: use a subtle grey vertical divider, centered vertically and tall enough to cover the graph and its horizontal labels (B2 uses six units). Put it to the right of the entire horizontal-label group, including units such as “tons per year,” with a 0.35-unit gap. Center the math block in the remaining space between divider and right safe margin; multi-step algebra may remain left-aligned internally. Fade the divider in and out with the calculation sequence. (Approved 2026-09-15.)
- Curves: `axes.plot` for functions; **polyline (`set_points_as_corners`) inside `always_redraw`** for anything driven by a tracker or data — never `Transform` between two rebuilt plots (the wobble).
- Labels ride the curve end: short (`D`, `S`, `MB`, `MC`, `ATC`), `INK`, `next_to` the right end. Keep demand labeled `MB` and supply `MC` when externalities enter. In C1, introduce the full-word equation “Marginal social cost = Marginal cost + External cost” beside the graph, then abbreviate it to `MSC = MC + EXT`; `EXT` means external cost per unit. Keep `MB` for benefit when there is no external benefit, as in C1; introduce `MSB` only when external benefits need a separate curve. (These labels are also the palette's safety net — every curve is identified by text, never by color alone.)
- Put the standing curve equation above the curve in open graph space. Use the separate math area for the worked substitution, not for a second unrelated text stack.
- **Economic areas always use vertical bars**, including total revenue, total cost, profit, surplus, deadweight loss, and government revenue or spending. Keep the bars visibly separate with small gaps or thin outlines; do not merge them into a seamless filled region. Preserve the bars as quantities, prices, and curves move. Use the token's fill opacity and axis coordinates for every boundary so bars and curves align. This is a course-wide convention; apply it to E3 now and to other episodes when they are next edited (approved 2026-11-16).
- Equilibrium: `GUIDE` dot + two dashed `GUIDE` drop-lines (`get_horizontal_line` / `get_vertical_line`, `dashed_ratio 0.85`, opacity 0.3 for the lines, 1.0 for the dot). Use `P^*`, `Q^*` when equilibrium is efficient. When market equilibrium is inefficient, use hats: `\hat{P}`, `\hat{Q}`, never `P_m`, `Q_m`. Keep these market-equilibrium markers distinct from the efficient-quantity marker `Q^*`.
- Selected-quantity readouts use `Q_d` for demand and `Q_s` for supply, never the generic word “Quantity,” in `GUIDE` red. Keep the symbol and its chosen, unknown, or solved value red on the graph and in the calculation; carry that color through any number moving between them.
- Say **excess**, never "surplus," for Qs > Qd.
- **Keep guides and annotations above fills.** Red price/quantity lines must remain visible over bars and areas; dots sit above the guides. Yellow height/base measurements and labels such as `MC=P` also stay in front and clear of the curve. Verify the rendered stacking across plays, not just object creation order.
- **Full-bleed images** (the Black Marble): `set_height(FRAME_HEIGHT * 1.02)` so no background shows; any title over an image gets a `BackgroundRectangle` in `BG` @ 0.7.

### Reading a graph and doing the math

1. Choose and label the input in red on its axis. Follow the notes' price order
   and observed answers; do not replace the scripted elicitation with invented
   class data or a different demonstration.
2. For a price input, draw the red dashed horizontal guide out to the point,
   then extend the red dashed vertical guide down to quantity. Reveal the
   quantity label after that trace. For a quantity input, first draw the red
   dashed vertical guide upward from the quantity axis to the demand curve;
   then draw the horizontal guide leftward, starting at that point and ending
   at the price axis. Reveal the price after the trace. Keep this endpoint order
   in guide updaters too, so the line opens from the point on the curve.
3. In a worked calculation, keep the output unknown (`?` is useful) until the
   algebra produces it. Do not reveal the answer in a label or an obvious tick
   numeral early. This does not prevent showing an observed answer when the
   notes are simply collecting data.
4. Carry a copy of the red input into the side calculation, reveal the algebra
   in steps, and carry the resulting number back to its axis. Leave both dashed
   guides and the dot visible throughout the transfer.
5. When the input changes, roll a `ValueTracker` and keep the dot, both guides,
   and readouts attached. Do not replace the tracker readout with a transform
   between separate price labels.

Introduce the Marginal Benefit/Marginal Cost definition before the arithmetic
that uses it. Motivate the idea with a simple first quantity before a later one;
do not add duplicate walkthroughs that the notes have cut. Keep individual and
market graph-to-math sequences consistent in motion, colors, label positions,
and product/units. Additional unit captions need a teaching purpose, not just
available space.

### Quantities, decisions, and surplus areas

- **Keep possible quantities visible.** Use very transparent grey bars across
  most or all of the relevant curve, so students can track the many possible
  decisions as price changes. An unchosen bar stays grey instead of disappearing.
- **Use narrow but visible slices consistently.** The approved B2 reference is
  `SLICE_WIDTH = 0.1` at its individual-graph scale, with grey fill opacity 0.10.
  One width setting governs resting bars, colored bars, recap, and closing
  graphs. On different quantity scales, preserve the visual narrowness and make
  units explicit; the 0.1 value is not a universal economic unit.
- **Align bars to the model.** Build them from axis coordinates. A sampled
  rectangular demand bar's chosen top corner lies on the curve, rather than
  placing the middle of its top on the line. State the sampling convention in
  the storyboard and keep the arithmetic consistent with it. For exact sloping
  slices, follow the curve along the top/bottom boundary; do not substitute an
  endpoint height for the total area of an interval.
- **Preserve the object when focusing.** For a B1-style isolated-unit close-up,
  fade the other bars and curve away while leaving that grey bar in place.
  Reveal the expenditure/cost component separately, then the surplus component. In B1's
  close-up, Price is red to the left of the vertical axis, the expenditure name
  sits to the right of the bar, and its number sits inside the area. Keep labels
  with the regions they explain as price changes. A supply-cost explanation may
  need the sloping curve to remain visible, as in B2; follow the approved beat.
- **Show the decision through price motion when the notes call for it.** Use
  several instructive prices. For a buyer whose price rises above MB, keep the
  rejected bar grey and hide exchange-specific CS/expenditure labels. When an
  exchange becomes worthwhile again, its components can reappear together;
  do not force a repeated introductory reveal. Restore the other grey bars and
  the curve between unit close-ups, then focus on the next surviving bar.
- **Show the region before naming its gain.** On the first surplus reveal, fade
  in the area before its definition and numerical result. Do not replace this
  visual explanation with bookkeeping text in a sidebar.
- **Finish each bar before moving on.** After the first illustrated interval,
  reveal cost/expenditure for the next bar, then that bar's PS/CS, then repeat
  for the following bar, left to right. Do not fill every cost bar and then make
  a second pass over every surplus bar. Follow the notes when a different
  accumulation is specifically intended.
- **A group of thin bars may still represent one unit.** Use a small neutral
  brace and label, such as “1 ton,” when needed to make that interval clear.
  Keep it through the interval's revenue/cost/surplus explanation, then remove
  it when expanding to the full quantity. This supersedes the earlier request
  to remove that useful brace; it does not reinstate decorative yellow marks.
- **Explain the approach to an area.** When converting sampled rectangles into
  a smooth CS triangle, repeatedly split each bar in half, then fade the fine
  bars into the triangle and expenditure rectangle. Avoid a direct shape morph
  that conceals the sum. Exact sloping slices, as in B2, already tile the area
  and need no artificial approximation step.
- **Keep the equation continuous.** Introduce the area formula once. Label its
  height and base in yellow, carry copies of the yellow numbers into the existing
  formula, and retain its prefix rather than fading it out and recreating it.
  Color `Area`/`CS`/`PS` to match the region being measured.
- **Use grey for supporting areas when only surplus is the subject.** In recap
  or preview graphs, show colored CS/PS with faint grey expenditure/cost beneath;
  do not give those supporting areas competing emphasis. Color and label them
  when they become the lesson's subject.

### Adding individuals and previewing the market

- Show aggregation as addition of individuals' quantities at the same price.
  Use a common price scale, aligned guides, and enough space below the title.
- Put the addition at the resulting quantity's position on the market graph.
  For a simple sum, pause on `2+1`, then combine it into the quantity there;
  do not insert a separate `2+1=?` arithmetic exercise.
- Introduce the market demand/supply definition before the exercise that uses
  it. Preserve the familiar individual-graph layout and movement patterns.
- When the closer asks where price comes from, the approved device is demand
  and supply side by side, a shared price moving up and down a little, attached
  guides and quantity labels, and a restrained “Next time…” cue. The CS/PS bars
  respond to price, with grey supporting areas. Use this when the notes call
  for that preview; it is not a mandatory ending for every episode.
- Possible 3D aggregation and simulation previews remained ideas to develop,
  not a settled replacement for the approved 2D choreography. Propose them
  separately and get direction before making that change.

### The number line (Episode A0's recurring object; `ValueLine` in `Part_A/A0_Welcome/03_Code.py`)

- Horizontal, `MUTED`, higher = further **right**. Items are `GUIDE`-red dots with a `Tex` label; labels alternate above/below (`stagger`) so neighbors don't collide; below-side labels sit under the tick numbers.
- Every item position is a `ValueTracker`; the marks are `always_redraw`. Consequences: position the line by the **line's** center (`ValueLine.move_to` does), `freeze()` before fading a line so it leaves as one object, `raise_marks()` after adding so dots sit on the line.
- Tick numbers only where they carry the argument: **1, 5, 10** (→ 100, 500, 1000 for the ×100 beat). Relabel the ticks; nothing moves.
- Items **fade in in place** (no slide-ins) unless the motion *is* the point (a preference change, chocolate climbing). Those moves are one eased play (`rate_func=smooth`, ~2 s).
- Switching what's ranked: the old group fades **out fully**, then the new group fades in with its own positions.
- Read line: dashed `GUIDE` vertical from an item to a live `DecimalNumber` — the Part B price-line idiom (`reader`, `max_reader`).
- Next-best arrows: `GUIDE`, curved, always **below** the line, **one at a time**; each result is stored as a `CAPTION` subtitle line before the next arrow.
- Color on a number line means a *role*: `EFFICIENT` = chosen/benefit, `NASH` = given up/cost (`set_color_of`).

## 5. Model invariants (what must look the same every time)

**Utility lines are ordinal.** On a number line of utility/benefit, value is a *position* and comparison is the *gap* between two positions — never a length from zero (there is no zero; the ×100 beat says so). Benefit = where the chosen thing sits; cost = where the next best sits; the decision rule is the gap's sign ("A beats B"). Lengths from zero, braces with numbers, areas: only once money is on the axis (dollars have a zero and units). Decided 2026-08-22 for Episode 0 B29–B32; carries into consumer surplus (WTP − price is the same gap on a dollar line).

| Model | Fixed by convention |
|---|---|
| PPF | straight lines until a bowed PPF is deliberately introduced; character colors; `Video.py` functions on the canonical set (`PPF_Molly(c) = 40 − 4c`, `PPF_Andrew(c) = 16 − 2c`, `PPF_Coop(c) = 56 − 28c/9`; carrots horizontal, each PPF plots as S(C)) are the numbers of record — updated 2026-09-02 from the pre-flip spinach-first trio |
| S&D (spinach) | `S: P = 2Q/5`, `D: P = 8 − Q/5`, `Q* = 40/3`, `P* = 16/3`; Q in thousands of lb/month |
| S&D (generic, C) | `D: P = 10 − Q/10`, `S: P = 2 + Q/10`, eq (40, 6), axes 0–100 × 0–10 |
| Tax | wedge is a vertical segment parked **left of the axes**, slid in from the left until it "gets stuck between the curves"; `p_B` label above-left, `p_S` below-left; incidence stacked off-axis, buyer share `DEMAND`, seller share `SUPPLY` |
| Externality | built at **one quantity first** (MC segment, EXT on top, label MSC), then swept |
| Costs | production function **left**, cost graph **right**; FC first as a horizontal line; MC through the minima of ATC and AVC with `FOCUS` dots |
| Monopoly | demand first, then derive blue MR before introducing MC and ATC; price/quantity readouts and dashed guides are red; retain the original price/quantity guides when comparing TR, without a red difference region; MR ends at half MB's Q-extent; profit box `Q × (P − ATC)` |
| Payoff matrix | `Table`, row player first in each cell; walk **column headers, then row headers**, then cells in VO order |
| Consumer | tangency shown as the ratchet (nudge point → bump curve → repeat) |

## 6. Animation grammar

- **One continuous motion = one `play`.** Drive it with a `ValueTracker`; never loop short plays (each eases in/out → stutter).
- **Eased by default.** Sweeps, data draws and item moves use `rate_func=smooth` (ease in and out); `linear` only when a constant rate is itself the message.
- **Prefer fades to the default drawn-on look.** Text, boxes, fills, and usually curves enter with `FadeIn`. Use a growing guide or a drawn line only when its direction or construction is part of the explanation, as in tracing a point down to quantity. Preserve specific approved choreography instead of making a blanket animation substitution.
- **Change only the text that changes.** Keep unchanged context in place. Replacement prose drops out before the new text fades in (§3); numbers that change continuously roll on trackers. Keep deliberate number transfers and algebra substitutions when the motion explains the math. Avoid whole-line morphs for replacement prose. Updated 2026-09-15 from the B2 review.
- **Numbers are stable; when they change, they roll.** An on-screen number never changes without a pedagogical reason, and when it must, it moves as a visible tracker roll (decimals rolling, points riding) — never a swap or teleport. Changing numbers cost trust; rolling numbers *are* the content. Settled 2026-09-02 (A3's one-tracker negotiation).
- **One tracker, one source of truth.** Every representation of the same quantity — dot, dashed drops, coordinate label, caption decimals — binds to a single `ValueTracker`. Nothing can drift out of sync mid-roll; wonk becomes structurally impossible instead of hand-fixed.
- **Reveal the result after its reasoning.** Keep existing formula prefixes and context, reveal the necessary steps, and move a copy of the result back to the model when useful. Write those plays directly in `construct()` rather than hiding them in derivation machinery.
- Timing follows the teaching beat and the approved animation. Use explicit `self.pause('beat.id')` for class holds; do not replace interactive holds with timed waits. Shared bumper helpers may retain their own internal flicker timing. Several discrete bars can use short sequential plays; do not turn one continuous tracker motion into many separately eased steps.
- Vocabulary → animation:
  | storyboard verb | manim |
  |---|---|
  | Show (card/text/object) | `FadeIn`; old replacement text is removed first |
  | Trace (geometry) | grow or draw the specific guide when direction matters; otherwise `FadeIn` |
  | Add (to existing group) | `FadeIn` + `arrange` / `Transform` of the group |
  | Continue | extend the tracker |
  | Wiggle | `Indicate`-style scale pulse in `FOCUS`, 0.5 s |
  | Highlight | `SurroundingRectangle(buff=0.3)` in the relevant token, or area fill |
  | Circle | `Circle` around a cell/label (`circle_it`) |
  | Zoom / Pan | `MovingCameraScene` frame animate, smooth, 2 s |
  | Sweep | tracker from one end to the other, eased |
- Use highlight boxes, yellow marks, or extra explanatory text only when they do a specific job in the notes. A useful unit brace or area measurement is distinct from a decorative highlight.
- Dim the previous stage for a definition or exercise overlay when context helps; remove unrelated remnants when the card is intended to stand alone.
- Remove obsolete annotations before replacing their explanation. A useful unit brace can coexist with the bottom definition for that same unit (§4).
- **maniml-specific tools** (all fine in render and export):
  - `self.pause(name)` — the beat boundary (§8); `loop=True` for a hold that keeps replaying in the viewer.
  - `self.add_sound(path, time_offset=0, gain=None)` — works in the viewer (plays through the system player when a live audience is connected; `time_offset`/`gain` shape only the rendered mix) and in the render (mixed into the mp4). Sound cues are beat-level: put the `add_sound` right after the beat's `pause`, and name files by beat in `00_Assets/sound/` (`0.a_bumper.wav`).
  - `FlickerIn(mob, flickers=4, seed=0, lag_ratio=0)` — switches a mobject on like an old tube light: dark, a few irregular sputters, then lit. Works on anything `FadeIn` does; `lag_ratio` staggers the sputters across submobjects. Use it sparingly — for a *reveal with attitude* (a title that "comes on", the bumper), not as a default entrance. Never for body text or bottom definitions, which fade in (§3).

## 7. Recurring cards and devices

| Device | Spec |
|---|---|
| Episode bumper | reuse `bumper_raster`, `flicker`, and `bumper_title` from `style.py`, as in B1/B2; keep the episode thesis and pause explicit. The shared bumper is the approved exception to flat choreography. Raster `MICROECONOMICS`, label beneath, part azure and episode caption-grey. |
| Episode subtitle | the italic thesis line from the notes header (`*More might be possible!*`) appears under the bumper; every episode has one |
| Section title | the main topic in azure; persists while that topic is explored. Optional grey context sits below it, and the current action/question/takeaway goes in yellow in the bottom strip (§3) |
| Last time… | reuse the specified prior animation literally when requested; preserve its objects, framing, wording, and pause placement. A concise graph-side list of gold terms with white definitions is also approved, as in B2. Do not invent a replacement recap dataset or layout. |
| Next time… | a restrained cue on the relevant live model when useful; the B2 demand/supply price preview is the reference (§4). Add no automatic text stack or framebox. |
| Definition card | bottom definition is the normal on-model treatment (§3). Use a full-frame definition screen only when the notes/approved sequence calls for it; fade it in and restore the model to its prior state. |
| Tracked point | a dot and dashed guides driven by one tracker; readouts sit at the relevant axes, with values withheld until solved in a worked example (§4) |
| Principle line | §3 |
| Six-parts card | six rows, each built in three fades: `Part X.` in `CAPTION` → part name in `DEFINITION` gold → subtitle in `INK`; labels are the `_Parts.md` headings; rows scale to fit the frame width |
| Choice boxes (`choice_boxes`) | `EFFICIENT` green = chosen, `NASH` red = given up; **same size** for both; fade in green then red; swapping a choice moves the boxes |
| Stored results | a running list of results (`OC(pie) = cake`) lives under the title in `CAPTION`, one line per result, added as each is found. They're equations, so they stay serif: `subtitle(..., book=True)` (§3's carve-out) |
| Simple glyphs | words-as-glyphs (§0): prefer **colored text** to a drawing (*Apple* green, *Banana* yellow — a good's own color is its noun); draw only when the object itself matters, then `INK` outlines (house, tickets). No food glyphs, no stick figures. |
| Welfare labels | prefer labels on or beside the graph areas, with math labels in matching colors. Use a separate legend only when it helps the beat; no default accumulating sidebar. |
| Assumptions checklist | a card listing model conditions (competitive firm: many sellers, many buyers, homogeneous good…), items lit as stated — needed in B0, E1, E2 |
| Taxonomy 2×2 | one grid object reused as a map: goods (rival × excludable) in D, market structures (sellers × differentiation) in E, current cell highlighted |
| Allocation diagrams | neutral name and outline, relevant region colored, unused area blank. The region's label follows its center as the allocation changes (§2c). |

## 8. Storyboard and code conventions

- **File names (2026-09-27).** A block's files carry the block code first and the kind second, with no numbers: `B3_Notes.md`, `B3_Animation.py`, `B3_Outline.md`. The names are then unique across the repo, so a file is identifiable in an editor tab or a search without its folder. There is no separate storyboard file. **The storyboard lives inside the notes as Plass comments.** Since 2026-11-12 each comment is a two-column table and nothing else: one at the top of the notes for the model and what is open, and one after each paragraph for the holds that paragraph cues, in playback order (see the storyboard and code bullet below). Beats that the notes call for and the animation lacks get a `Not built` row where they would have played. Before that date the form was one comment per section, one line per beat. For B3 and B4 the long storyboard, with camera, layout, and color detail, is archived at `B4_Efficiency/_archive/B4_Storyboard_2026-09-23.md`. A version being prepared for next time takes `_new` on the end (`B3_Notes_new.md`, `B3_Animation_new.py`) and sits beside the version that was used in class. `_archive/` holds superseded material under dated names. **B3 and B4 follow this convention now.** Every other block keeps `01_Notes`, `02_Storyboard.md`, and `03_Code.py` until it is next worked on, and converts then. Where this guide says `01_Notes.md`, `02_Storyboard.md`, or `03_Code.py`, read the block's Notes file, the comments inside it, and its Animation file. Exercise, Vignette, and Homework files keep their names, which the course site depends on.
- **Writing a Plass comment or quote by hand (2026-09-27; Markdown since 2026-10-12).** A Plass document is a `.md` file in Pandoc Markdown (spec: `~/Projects/plass/docs/MARKDOWN-FORMAT.md`). A comment is an HTML comment, `<!--` … `-->`, on lines of its own with a blank line before and after; Plass shows it as a note, keeps it in the file, and leaves it out of the PDF. A comment cannot contain `-->`. A quote is `> ` lines, a cut is `~~…~~`, and a proposed addition is `{++ … ++}`. Before handing Taylor a `.md` that was written or edited outside Plass, run it through Plass's own reader and writer from the `~/Projects/plass` checkout (`mdToDoc` in `src/md-parser.ts`, `docToMd` in `src/md-serializer.ts`): the reader must give no warnings, and `docToMd(mdToDoc(src).doc)` must equal the file, which means his first save in Plass changes nothing. The Typst forms (a `// plass:comment` frame, `#quote(block: true)[`) belong to the archived `.typ` files and to the few files still in Typst.
- **Notes format (2026-09-25).** The notes for A0–A3 and C0–F3 are now Plass `.typ` files (`01_Notes.typ`), converted from Markdown with Plass's own reader and writer so they carry the handout page setup (half-inch sides, heading toward half pages). B3 and B4 moved to `.typ` on 2026-09-27 as clean copies, with struck text and editor comments left behind in the archived Markdown, which is what made the conversion lossless. The other Part B notes (`B0`–`B2`, `B5`, `B6`, plus `A1/01_Notes_new.md`) stay Markdown until Plass converts them without loss: a paragraph that opens with a `~~cut~~` becomes a raw `#strike[` island, `<!-- ED: … -->` comments become code blocks, math inside an italic stage direction loses its backslashes and underscores, and links lose their URLs. Where this guide says `01_Notes.md`, read the episode's notes file in whichever format it has. Since 2026-10-12 the Plass notes files are Plass Markdown (`01_Notes.md`, `B3_Notes.md`, `C1_Notes.md`, …), converted from their `.typ` with Plass's own reader and writer and checked to print the same; the `.typ` sources are in each block's `_archive/`.
- **The notes are the instructions.** Read the current `01_Notes.md` (or the episode's existing notes filename), including its quoted beat directions and editorial cuts. Taylor uses Markdown **quote blocks** for animation directions; ordinary emphasized terms in prose are not stage directions. Preserve that format. Older templates describe linked beats; retain existing links where present, but do not insert them, convert quote blocks, or rewrite notes merely to conform to an older template. The notes belong to the author, who may be editing them while animation work proceeds.
- **Storyboard and code: separation of purposes (2026-11-12).** The storyboard beats in the notes are the outline of what the animation is doing: each beat's goal and its high-level direction, with the on-screen line where it matters. The code implements it. The storyboard does not repeat what the code does. Positions, sizes, colors, opacities, timings, tracker values and reveal mechanics live only in the Animation file, which is the record of the implementation. A beat is a sentence or two. In the notes the beats sit in Plass comments as a two-column table (hold ID, direction), each comment holding only its table, after the paragraph that cues it; `Part_E/E2_Competition/E2_Notes.md` is the model. This supersedes the next bullet's requirement that the storyboard be explicit enough to implement without a second interpretation, and workflow step 4's instructions to plan and record geometry, tracker values and reveal order in the storyboard.
- Storyboard = Markdown beat sheet: one heading per stable dotted ID followed by its concrete, ordered actions, for example `## 3.f · Read marginal cost`. Preserve the teaching order from the notes, not lexical ID order. Keep exact on-screen wording, math, positioning, reveal order, and final visible state explicit enough to implement without a second interpretation. Brief shared layout conventions can sit at the top, as in B2; do not bury the beat actions in metadata or a large table.
- Production-only intro beats use `0.a`, `0.b`, and so on in storyboard and code. They do not appear in `01_Notes.md`. Student-facing beats begin at `1.*`; storyboard and code share the exact dotted ID and follow the notes' order. Where notes already contain beat links, preserve the matching IDs without requiring IDs to be added to quote-block directions.
- **Flat and linear code is a user-editing requirement.** Use one `class EpisodeXN(Scene)` and one `construct()` that can be read top to bottom to see what changes on screen. Object construction, placement, plays, and pauses belong there. Use plain named variables, a few visible constants, and straightforward loops for repeated bars. Avoid new per-beat methods, custom choreography helpers, nested helper functions, framework classes, or layers of callbacks that make Taylor jump around to edit a scene. Small inline updater lambdas are appropriate for objects tied to a `ValueTracker`; keep the relationship easy to see. This supersedes the earlier allowance for helper closures and custom choreography classes.
- **The intro bumper is the explicit reuse exception.** Call the shared `bumper_raster`, `flicker`, and `bumper_title` helpers instead of copying the raster alphabet and flicker implementation into each episode. Keep the episode's thesis and named pause visible in `construct()`. Shared style tokens and simple object factories such as `title()` and `axes()` remain appropriate; they do not hide a sequence of teaching actions.
- Each beat starts with its dotted-ID comment, such as `# ---- 3.f`, and a stopped beat uses **`self.pause('3.f')`**. Preserve stable IDs and the approved pause placement. ManimL recognizes the literal `self.pause(` in the episode file; helper calls must not hide these boundaries. `self.pause(name, loop=True)` is available for an intentionally repeating live hold. Keep imports from `_assets` through the existing `sys.path` line and the header `# maniml 03_Code.py EpisodeXN`.
- No triple-quoted section markers inside functions (they broke 11 files); use dotted-ID comments such as `# ---- 3.f`.
- `_assets/style.py` supplies the shared palette, styling, and bumper helpers. Existing older helpers are available, not instructions to use them. Follow the current 15 fps and layout rules even if a shared legacy default differs; do not refactor shared code outside the authorized edit scope.

### Animator workflow and division of labor

1. **The lead animator reads and understands the source.** Personally read the
   latest notes and the relevant prior animations before planning or delegating.
   Understand the economics, the narrative sequence, and the visual purpose of
   each beat. Do not ask Taylor to restate instructions already in the script.
   Ask a focused question when a real ambiguity remains after that reading.
2. **Start with fidelity.** For a port/cleanup, first make the original animation
   run in ManimL while staying as close to its choreography as possible. Preserve
   the work Taylor has already refined. Mechanical compatibility fixes are not
   an invitation to redesign. Propose changes or cuts when components clearly
   no longer fit the notes, and ask before making unapproved choreography/content
   changes. An explicit requested change is already authorized.
3. **Reuse approved sequences accurately.** If Taylor says to copy a review from
   an earlier block, copy that sequence, including framing and timing, rather
   than inventing an approximation. When supply mirrors demand, carry forward
   its visual and motion conventions while adapting the economic meaning.
4. **Write the storyboard before building new beats.** (Since 2026-11-12 the
   storyboard holds goals and high-level directions only; see §8, Storyboard and
   code: separation of purposes. The detail listed here belongs in the code.)
   Turn the notes into a
   concrete implementation plan: entering objects, axis ranges, labels and
   colors, values/units, tracker behavior, exact reveal and removal order,
   pauses, and the state left for the next beat. Work out the arithmetic and
   layout here. Keep a record of which existing components are preserved and
   identify proposed cuts rather than silently omitting them.
   **Keep the storyboard current as the animation changes.** Update
   `02_Storyboard.md` in the same pass as every change to `03_Code.py`, including
   Taylor's review corrections. Record the implemented wording, geometry,
   tracker values, reveal order, pauses, and transitions, not an abandoned plan.
   When approved animation changes run ahead of the notes, mark the remaining
   notes reconciliation in the storyboard. Leave `01_Notes.md` and its stage
   directions untouched until Taylor asks to reconcile them; do not delay
   updating the storyboard while waiting for that prose pass.
5. **Delegate implementation, not interpretation.** Taylor's preferred division
   is lead animator for understanding, storyboard, orchestration, and review;
   Opus subagents for implementation when available. Give each delegated beat
   sufficiently precise instructions that the worker need not invent teaching
   content, choose a new layout, or guess the script's intent. State allowed
   files and the flat-code convention. Be candid if the preferred worker is
   unavailable; do not claim to have used it. The lead integrates the result and
   checks it against the notes rather than accepting a worker's “PASS” report.
6. **Respect live authoring and edit scope.** During animation work, edit only
   the authorized storyboard/code files. Do not rewrite notes, exercises, or
   other blocks without authorization. Re-read notes before implementing or
   validating affected beats if Taylor is editing them, and reconcile current
   cuts. An uncertain editorial mark warrants a specific question, not an
   invented resolution. Numerical examples may be simplified when Taylor has
   allowed it, but all equations, units, areas, and visible totals must agree;
   that permission is not blanket permission to edit prose.
7. **Review the actual visuals.** First audit the text roles: does the azure
   title name the topic, does any grey subtitle add necessary context, and does
   the yellow line describe the current action, question, or takeaway? Keep the
   topic title stable across its beats and remove duplicated prompts. Check
   representative stopped frames and the motion that matters: tracker rolls, guide persistence, reveal order, label
   placement, and stacking. Keep mathematical and visual verification distinct.
   **Use the ManimLive development viewer as the default edit/review loop.**
   Reuse an existing connected session for the exact scene file when available.
   Otherwise launch `maniml path/to/03_Code.py EpisodeXN` (optionally
   `--no-browser`), then open the reported local viewer. Keep Present mode off:
   development mode watches the file, re-executes edited code from a safe
   checkpoint, and displays the result without rebuilding a movie. Save an edit,
   let the viewer update, then inspect the affected hold and nearby motion using
   its rail/arrow controls. A change earlier in `construct()` may move the safe
   checkpoint; navigate back to the beat rather than assuming the old frame is
   current. Check the scene filename and Connected state before judging a frame.
   Use the live browser frame or a screenshot of it for routine visual checks.
   A static `*_present/` movie bundle does not hot-reload; distinguish it from
   the development viewer. Do not regenerate video, every checkpoint PNG, or a
   student bundle for a small review comment. Use those exports for requested
   deliverables, larger milestones, or a specific export-only defect. If the
   live viewer is unavailable, fall back to a targeted still or short clip.
   This cycle was verified on B3's 3D market, including automatic source reload
   and updated demand bars/bidding, on September 20, 2026.
   Keep progress updates concise and surface genuine issues while there is time
   to correct them.
8. **Deliver locally.** Leave the changes ready for Taylor to review and push.
   Never push to GitHub or publish repository changes through another tool or
   delegated worker. Include this restriction in any implementation handoff.

## 9. Decisions

### The yellow line carries no detail shown elsewhere (2026-11-30)

Reviewing F1, Taylor cut the quantities out of a yellow line that sat under a
graph already showing them, and asked for it to be recorded as a high-level
preference: do not include detail in the yellow note that is shown somewhere
else. The rule is in §2a. F1 and F2 follow it; earlier episodes adopt it when
next edited.

### Red text is the lighter red (2026-11-29)

A colorblind student told Taylor that red text is hard for him to read. Red
words and numbers now use `RED_TEXT` `#F2959B` (7.3:1 on the ground), which
still reads as red beside the mark; red lines, dots, boxes and fills keep
`RED` `#C63944` (3.1:1). `style.py` carries `RED_TEXT` with the aliases
`GUIDE_TEXT` and `BUDGET_TEXT`, and Graphite's `tokens.json` carries it as
`text.red_text`. This applies across the course: wherever this guide says a
readout, symbol or number is `GUIDE` red, its text is `GUIDE_TEXT` and its
guide line and dot are `GUIDE`. F1 and F2 use it now; each earlier episode
adopts it when next edited.

### Title, subtitle, and current-beat text (2026-10-07)

Taylor corrected the question-title convention during the C1 review. The title
names the main topic, with the first letter of **every word capitalized**; the
subtitle adds context when necessary; yellow text
states the specific thing going on. Keep the topic title across related beats
and update the yellow prompt or takeaway as the action changes. This supersedes
the September instruction to make section titles questions. §§0, 2, 3, 7, and
8 now use this hierarchy. Existing animations can contain the older convention;
audit text roles when those sequences are next edited rather than copying their
headings as a style reference.

The same C1 review reaffirmed that prose subtitles are **CMU Sans** with a tight
**0.10-unit gap** beneath the serif title, in `CAPTION` grey. The final styling
pass reduced prose subtitle scale from 0.8 to **0.6**, making it 25% smaller.
This applies to all prose context subtitles, including unit comparisons and
externality definitions. The serif teaching-content default does not apply to
these subtitles. `subtitle()` implements this size and spacing; `book=True` is
reserved for actual stored equations, which retain caption scale 0.8.

### Preferences from the B1/B2 session (2026-09-15; titles superseded above)

The rules in §§1–8 above are the consolidated record. They cover the first
faithful port, author-owned notes and quote-block directions, lead/Opus division
of labor, flat editable code with the bumper exception, 15 fps, the former
question-title convention (superseded 2026-10-07),
sparse serif teaching content, white axes/red readouts, sequential graph-to-math
reveals, persistent grey quantities, narrow slices, per-bar cost then surplus,
measurement colors, recap reuse, exercise layout, and the graph/math divider.

Later choices settle these earlier alternatives: **bottom definitions are
centered**, not left-aligned; **small sans-serif unit captions are welcome**,
not broad sans-serif explanatory text; **a useful one-unit brace stays**, not
decorative highlights; **each bar's cost is followed by its surplus**, not two
whole-graph passes. Bottom text keeps the approved fixed size even when short.
Episode-specific cuts, example prices, goods, and numbers are not universal
style requirements. 3D and additional simulation sequences remain proposals.
The concern about supply and carrots sharing orange did not settle a new supply
color; retain the semantic palette and avoid ambiguous co-occurring uses.

The older decisions below are historical where superseded by those rules.

Settled 2026-08-21:

- **Supply color = ORANGE.** Yellow-family is reserved for `FOCUS`/`DEFINITION`.
- **Notes panel: tried and removed** — built as `style.NotesPanel` and run through Episode 0; too cluttered. Current bottom definitions and on-model labels are specified in §§1–4; full-frame cards are optional when the beat needs them.
- **Axes = `MUTED` grey** (as in `Part_A/A0_Welcome`); the white axes in A–D code are out of spec.
- **Episode numbering**: in flux while Part A is reorganized; leave headers as they are and reconcile to `_Specs.md` codes later.
- **Intro motif**: the raster wordmark (built, in use).
- **`split` layout: animation LEFT, face RIGHT.** Keep it for eyeline continuity.

Settled 2026-08-22:

- **Utility lines are ordinal** (§5); **no per-beat methods** (§8).

Settled 2026-08-25/26 (the Graphite pass — see the design document for evidence):

- **Palette re-stepped for CVD safety and brand unification.** The six marks and the text tokens of §2 replace the manim defaults; validated against the co-occurring on-screen sets, not eyeballed.
- **Azure is reserved for the course's voice.** Titles, links, wordmark — never a curve. Demand is deep teal `#128A9B`, which separates from the title at ΔE 12.7 under CVD and validates better against the other marks than an azure demand did.
- **Definition gold is a text token, never a curve.** The later B1/B2 measurement idiom permits temporary `FOCUS` yellow height/base marks (§2).
- **`CAPTION #9E9E9E` splits from `MUTED #696969`.** Words vs lines. Muted *text* was at 3.0:1 — below the accessibility floor and fragile under compression.
- **`BG` = `#212121` everywhere**, unified with the websites.
- **Historical Narrator rule**: the August pass applied CMU Sans to general narrator prose through `NARRATOR_SANS`. The B1/B2 review supersedes that default with serif teaching content and small sans-serif unit captions; the C1 review explicitly retains sans-serif prose subtitles (§3). Any stage sans remains CMU Sans, never Source Sans.
- **Tick numerals never take good colors; axis captions do.**
- **One system, three surfaces**: the same tokens back `style.py` and `course.css`; thumbnails are stage frames with the raster mark; the raster mark is the channel identity.

Settled 2026-09-02 (the A3 render passes):

- **The screen carries only what the current beat needs.** Benchmarks and reference marks (autarky ghosts, standing rates) enter for the beat that uses them and leave after; a mark with no job in the current beat is clutter. The A3 autarky markers exist for one beat — the better-in-both-goods comparison — and nowhere else.
- **Abstractions are earned: one concrete instance first.** Every device arrives as a specific instance with real numbers (one trade, one proposal, one point) before any general object; the general object appears only when a beat *needs* it, and defers to a later episode if none does. A3's trade line was cut on exactly this test — the re-entry principle ("the exchange rate maps out a line") is parked in its notes for Part B, where the price line earns it. This is the phenomenon-first christening pattern (PPF, comparative advantage, Pareto improvement) stated as a staging rule.
- The tracker and continuity rules date from these passes; §6 now incorporates the later B1/B2 preferences for fades and directly written calculation sequences.

Deferred (not needed until Part B/C):

- **Avatars** — social planner (C3), seller with a question (E1), buyer summation (B1). **No stick figures.** Direction: very simple and stylized, undecided — the words-as-glyphs principle suggests a colored initial in a circle, which the placeholder already is. Placeholder until then: a labelled `Circle` in the party's token color (`DEMAND` buyer, `SUPPLY` seller, `INK` planner) with a one-word `Tex` label beneath; speech as a `Tex` line in a `SurroundingRectangle`. Swap for the real glyph later — one helper, one place.
- **Unspecified diagrams**: game tree (D4), Edgeworth-in-PPF, the four-quadrant Map, labor market/monopsony, two-country trade panels, timeline-S&D hybrid (C2). Each needs one sketch before its block is storyboarded.
- **Split-mode chrome** design (and whether it ever needs CMU Sans).
- **Question-list / numbered-list slides** may still need a dedicated layout pass; retain the approved serif treatment. Exercise cards are now settled by the B1/B2 session: serif gold heading, serif white body, heading aligned left with the body slightly indented (§3).

## 10. Porting old work

Begin with §8's faithful-first-pass workflow. Make the requested episode run
before expanding its storyboard, preserve approved choreography, and distinguish
mechanical repairs from proposed teaching changes. Audit shared assets as needed,
but change them only within the authorized scope.

**Shared-asset audit** (only edit these when authorized):

1. Palette block → §2 values: the six marks, `TITLE`, `DEFINITION`, `FOCUS`,
   `CAPTION` (new token), `BG #212121`.
2. `subtitle()` and `axis_caption()` switch from `MUTED` to `CAPTION`.

**Per episode, when porting:**

1. **Colors**: confirm the file names only tokens, never raw manim colors — the
   restyle then lands automatically. Files that name raw colors get them
   replaced with the right token (what does this color *mean*?).
2. **Graph and card styling**: distinguish solid party cards from neutral
   allocation diagrams (§2c); tick numerals use `MUTED`, axis names white, and
   selected values red. Use sparse labels and the current definition treatment;
   area fills use the semantic token and opacity.
3. **Framebox / highlight yellows** → `FOCUS #FFE14D`.
4. **White axes** → the `axes()` factory (`MUTED`, no tips).
5. **Muted text** (subtitles, stored results) → `CAPTION`.
6. Check the affected frames and transitions against the notes and current
   specs. Use a full render when needed to validate a port or broader change;
   small styling updates need only targeted verification before viewer review.

**Historical mechanical fix-list from the v0 audit** (verify against the current
episode before applying; these values are not current model specifications):

- `SUPPLY` is an undefined name in `B1_pt2` (7 uses); `raster_font` undefined in 14 files; `manim_to_mov` (8 files) should be `Make_MOV`; `metaConfig*` dicts referenced in E2/E3 exist nowhere; `part_c` import in F3_pt2; `Video.consumer_solution` is dead.
- Stale part cards: C0 says Part B, E1 says Part D, F1 says Part E. Stale `media_dir`s (four files write to `PartC_E2`).
- Numbers: Andrew's A3 autarky point (3 C, 7 S) is outside his PPF; B1 demand readout says 35k at $2 (should be 30k); B2 states the demand intercept as 5 once (should be 8); Marryville/Maryville spelling.
- Duplicate class names silently shadow ~2,000 lines (A3 `animation_5` ×3, B3 `animation_1` ×3, F3_pt1 `title`/`animation_1` ×2).

## 11. Printed handouts (homework, exercises, vignettes) and Gradescope sheets

Settled 2026-09-17 while bringing Parts A and B onto one style. These are
the practice files under each block's `Homework/`, `Exercise/`, and `Vignette/`
folders; the Practice Bank archives keep whatever form they were in.

- **The `.md` is the source (since 2026-10-12).** Each handout is one Plass
  Markdown file (Pandoc Markdown; the spec is
  `~/Projects/plass/docs/MARKDOWN-FORMAT.md`) edited in Plass, plus the PDF
  Plass exports from it, the same way the syllabus and schedule work. One
  source per handout, never both. From 2026-09-17 to 2026-10-12 the source
  was Typst: on 2026-10-12 every Plass `.typ` was converted with Plass's own
  reader and writer (`typToDoc`, then `docToMd`), checked to give the same
  Typst export and the same PDF, and moved to its block's `_archive/`. Files
  holding Typst that Plass cannot read (Skillsheets A and C and their
  drafts, Demo A, and the trade checkpoint in
  `B6_International_Trade/From_C1_Tariffs/`) stay `.typ` until they are
  converted by hand.
- **Page setup lives in the front matter**: US letter, **1-inch top and
  bottom margins and half-inch left and right margins**, written with all
  four sides, `margin: {top: 1in, right: 0.5in, bottom: 1in, left: 0.5in}`,
  and Plass's own 12.5pt New Computer Modern. Copy the front matter from any
  current handout when starting a new one. The 1.25in default margin left a
  6in line, and the longer titles ("ECON 0100 | Homework A2 | Advantages")
  wrapped; 1in cleared them, and since 2026-09-25 the half-inch sides give a
  7.5in line with more room to write and graph (Taylor wants the same for
  notes, heading toward half pages). A full-width graph on a handout page is
  `{width=85%}`, about its size under the old margins. Keep the heading
  size; do not shorten topic words to make a title fit.
- **Title**: a level-one heading, course first, no semester, topic last:
  `# ECON 0100 | Homework B2 | Supply`. Same form for Exercise and Vignette.
  The topic word is the block's short name (PPF, Advantages, Trade, Demand,
  Supply, …). Homework carries an italic `*Due: …*` line and the standard
  instructions paragraph beneath the title; exercises and vignettes go
  straight to the setup.
- **Sections** are level-two headings, `## Q1 | Quantity Demanded`, with a
  story heading like `## Butterbeer` before the questions on homework.
  Sub-parts are `a)`, `b)`, `c)`, which Plass writes `a\)` so that pandoc
  does not read a list. Display math is LaTeX between `$$` lines.
- **Blanks** are a space and ten escaped underscores:
  `galleons: \_\_\_\_\_\_\_\_\_\_`. No helpers.
- **Writing room** is a run of paragraphs that each hold one non-breaking
  space (U+00A0) and nothing else; each prints one blank line. An empty
  paragraph typed in Plass shows the same gap, but Plass's Markdown writer
  (as of 2026-10-12) saves nothing for it, so the gap is gone after a save.
- **Page breaks** are `\newpage` on a line of its own. Homework uses one
  before Q2 so the graph has a full page.
- **Solution guides** (`*_sols.md`; Typst from 2026-09-17, Markdown since
  2026-10-12) are one Plass file per assignment, with their graphs in a
  `figures/` folder beside them: the handout's
  front matter with `number-equations: false` under `plass:`, the handout's
  own question text and blanks, and after each question a solution block,
  `::: solution` … `:::`, which Plass prints in red with a red rule. Its
  first paragraph states the short answers (`**a)** $120$ bottles.`), then
  the working. Side-by-side layouts are Plass grids, one
  `:::: {.columns gutter=1em}` div per row holding `::: column` cells (a
  later row of the same grid also carries `.continued`); tables are pipe
  tables inside `::: {.table style=grid}`, and a table cell never styles
  math (`**Frogs** ($F$)`, not `**Frogs ($F$)**`). Math is LaTeX, `$...$`
  inline and `$$` display, as in the handouts. Graphs cannot be drawn in
  Plass, so each one is an SVG file in a `figures/` folder beside the guide,
  linked as `![](figures/Homework_B1_sols_1.svg){width=100%}` inside a grid
  cell (`figures/` is the folder Plass itself uses for a document's images).
  The files are named `<guide>_<n>.svg` in the order the graphs appear. A
  Python notebook draws them, one notebook per block
  (`Part_B/B1_Demand/B1_Figures.ipynb`; a Demo or Practice Bank folder has
  its own): one cell per graph, under a heading for the file that shows it.
  The cell calls the helpers in `_assets/figures.py` (`graph`, `seg`,
  `fcurve`, `pt`, `shade`, `lbl`, and `sheet` for a grid of panels), which
  draw with matplotlib in the handouts' Computer Modern, and ends with
  `save('Homework/figures/Homework_B1_sols_1.svg')`. To change a graph, edit
  its cell and run it; the guide picks up the new file. Student handouts
  with blank or printed axes work the same way. From 2026-09-17 to
  2026-12-18 graphs were base64 data URLs embedded in the guide, drawn by
  Typst in a comment at the end of the file; `_assets/sols.typ` and
  `scripts/render-sols-figures` from that method are in `_archive/`. No Typst
  outside the comment. The recitation guide `Recitations/Week_N_sols.md` is
  the same kind of file holding the week's vignette guides one per page; it
  is a copy, so a change to a vignette guide is made there too. To check a
  file before opening it, run Plass's Markdown reader and writer from the
  `~/Projects/plass` checkout: `mdToDoc` (`src/md-parser.ts`) must give no
  warnings, and `docToMd(mdToDoc(src).doc)` (`src/md-serializer.ts`) must
  equal the file, so his first save changes nothing.
- **Gradescope sheets** (`*_gradescope.md`) stay Markdown and follow the
  econ-0150 format: title `# Homework B1 | Gradescope`, the standard
  instruction preamble, then `## QN: \`Title\`` parent questions whose fenced
  block is the Description, and `### QN.M: \`question text\`` sub-questions
  whose fenced block holds only the choices. Answer keys live in the `(x)`
  marks; no separate answer-check paragraph. A concept check is its own
  parent with one sub-question and a note that it is graded by hand for
  completion.
