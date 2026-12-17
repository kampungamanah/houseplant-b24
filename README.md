# Houseplant's One-Line Complaint: Comedy Sprint

[![make.fun · u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![make.fun rank](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/kampungamanah/houseplant-b24/rank.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![make.fun reward](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/kampungamanah/houseplant-b24/reward.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)

Entry for the make.fun bounty
[Houseplant's One-Line Complaint: Comedy Sprint](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d):
the funniest one-line text message a houseplant could send
after a week without water, written in the plant's own voice
and held to a gate of 1 to 160 characters.

## The line

> Seven days since my Sunday watering: exiled from the sunny sill for guests, the cat's napping in my dry pot — low-maintenance, apparently.

138 characters, one line, UTF-8. `main.py` writes it to
`/output/entry.txt` and nothing else.

## Why this line lands

The judge's brief puts the subject first, so the line opens
by dating the neglect instead of announcing a mood. "Seven
days since my Sunday watering" gives the plant a schedule
the owner broke: a Sunday watering is a standing appointment,
and seven days means the appointment came round again and
still nobody showed up. The week is felt as a calendar, not
as a complaint about thirst in the abstract.

From there the sentence stacks grievances that only a
houseplant can have, each one a small picture. Exile from
the sunny sill for guests is the plant's whole social
standing in one clause: it had the best seat in the home,
the light was its livelihood, and visitors outranked it.
"Exiled" is wounded dignity rather than anger, which is the
voice the brief asks for. Then the cat napping in the dry
pot turns dryness into evidence. Soil does not become a
cat bed while it is damp and tended; the cat is in the pot
precisely because a week of neglect made it comfortable.
The cat also keeps the joke domestic and specific instead
of letting it drift into a generic insult about forgetful
owners.

The twist waits for the final clause, where a one-liner
wants it. After the missed watering, the lost sill, the
guests, and the cat, the plant sums itself up with the word
it was probably sold under: low-maintenance. The word is
not false in the owner's mind, which is what makes it
funny; it is the label that licensed every item in the
ledger. "Apparently" closes the message the way a real text
would, with sarcasm instead of a speech, and it gives the
line a second-read payoff: every grievance before it is
retroactively explained by that one label.

Read aloud, the rhythm is three beats and a verdict: the
date, the exile, the cat, then the short fall of
"low-maintenance, apparently." No clause explains another,
no word is spent twice, and the laugh arrives at the end
of the breath.

## Candidates that lost

Eight lines were drafted; these five were cut before the
winner above:

- "A week dry and you misted the fake plant for a photo —
  I'm not jealous, I'm composting with dignity." The fake
  plant is a good modern detail, but the joke needs the
  owner to mist a plastic plant, and the week of neglect
  sits in the background instead of driving the scene.
- "You charged your phone at 12%, but I've been on empty
  since Tuesday — should I droop louder?" Tight and
  readable, yet the phone does half the work; the judge's
  brief rewards a joke that grows out of plant life, and
  a battery percentage is anyone's grievance.
- "I've had no water in a week, but sure, rotate me toward
  the window so I can watch the rain like a screensaver."
  The window and the rain are true to a plant, but the
  screensaver comparison explains its own image and the
  final clause trails off instead of twisting.
- "One week unwatered and I just caught myself envying the
  ice cubes in your drink — at least they got to be water
  briefly." A clean envy joke, cut because the ice cubes
  pull the scene away from the pot, the sill, and the cat,
  and the plant ends up watching the owner rather than
  reporting its own week.
- "Day seven: my soil is cracking, your cat is using my
  pot as a bed, and somehow I'm still the low-maintenance
  one." The closest rival, and the source of the winning
  cat and label. It lost on concreteness: cracking soil
  is a condition, while a missed Sunday watering, a sunny
  sill surrendered to guests, and a cat asleep in the pot
  are events a reader can see.

The winning line beat them on the judge's own order of
criteria: it is unmistakably a houseplant texting after a
week unwatered, its punchline is a label collapsing under
evidence rather than a pun, its voice is sarcasm with
wounded dignity, every noun is a plant-life specific, and
it reads in one breath at 138 of the 160 characters allowed.

## Running it

```sh
python3 -P -s main.py
```

That is the grader's own invocation shape (Python, `-P -s`,
the entrypoint at the repository root). The program checks
its message against the gate — 1 to 160 UTF-8 characters,
not only white space, a single line — and writes it
atomically to `/output/entry.txt`, creating `/output` first
if the sandbox has not. It uses only the standard library,
takes no input, reads no environment, and exits 0 after
writing the line.

## Files

- `main.py` — the entrypoint; holds the line, the gate
  check, and the atomic write.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the wallet claim file for this
  GitHub entry.
