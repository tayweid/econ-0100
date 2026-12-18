# ECON 0100

## Animations (maniml)

Taylor's decisions about animations are archived in the Graphite repo, beside
this one: `../Graphite/animation/`.

- **Before any animation work** (a scene, a storyboard, a review, an export),
  read `../Graphite/animation/README.md` and the files in
  `../Graphite/animation/preferences/`. They hold his current rules and how
  much weight each one carries.
- **When Taylor states, corrects or approves an animation preference** in a
  session, record it right then, before carrying on with the build, not at
  the end of the session: append an entry to today's
  file in `../Graphite/animation/log/` and update the matching file in
  `preferences/`. The README gives the entry format. Quote him exactly.
- **Keep `_Style_Guide.md` and the Graphite archives in step, so they do not
  drift.** When a decision changes something the style guide states, update
  the guide in the same piece of work; when you change the guide, log the
  change in the matching archive. This holds for all three archives below.
  Where the guide and an archive already disagree and the dates do not
  settle which is current, list it under "Open conflicts" in that archive's
  README and ask Taylor; do not pick a side.
- Commit the change in Graphite. Do not push; Taylor pushes.

## Other course materials

Decisions about handouts, checkpoints, notes, announcements and the course
site are archived in `../Graphite/materials/`.

- **Before work on course materials**, read `../Graphite/materials/README.md`,
  then `preferences/workflow.md` and the file for what you are working on.
- **When Taylor states, corrects or approves a preference**, right then and
  not at the end of the session, append an entry
  to today's file in `../Graphite/materials/log/` in the same entry
  format and update the matching file in `preferences/`. Commit in Graphite;
  do not push.

## Apps, tools and the site's interface

Decisions about software as software are archived in `../Graphite/apps/`:
the course page's look, layout and navigation, the course editor, the grade
and versions tools, notebooks and scripts, and how Taylor wants an agent to
work on them.

- **Before building or changing a tool or an interface**, read
  `../Graphite/apps/README.md`, then `preferences/workflow.md` and the other
  files in `preferences/`.
- **When Taylor states, corrects or approves a preference about an app or an
  interface**, right then and not at the end of the session, add an entry to
  today's file in `../Graphite/apps/log/` and update the matching file in
  `preferences/`. All three logs are one file per day, `yyyy_mm_dd.md`, with a
  section per tool and machine; the README gives the layout and the entry
  format. Write only in your own section. Commit in Graphite; do not push.

If `../Graphite` is not there, say so and carry on; do not recreate it.
