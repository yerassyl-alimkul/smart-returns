# Smart Returns

A size-advice widget that helps small online clothing stores cut returns.
Team project, Digital Management for Data Science (DM4DS), University of Messina, 2026. Team of 6.

## What is where

| Folder | Contents |
|---|---|
| `presentation/` | Link to the Canva deck (34 slides: Stage 1 idea, Stage 2 business model) |
| `model/` | Market and financial plan (export of the Google Sheet, with Inputs / Market / Plan tabs), earlier simple plan, Python version of the plan model |
| `research/` | Shopper survey (38 answers, 36 passed the screen), store returns analysis, Stage 1 screenshots |
| `reports/` | Stage 2 report, project plan, business model document (18 Nov, numbers before team pay and the 1.5% + €0.25 card fee) |
| `prototype/` | Clickable widget prototype: shopper page, store owner "€ saved" report, usability test session. Open `prototype/index.html` in a browser |
| `docs/` | Stage 2 checklist: the 8 lecture tasks and where each is covered in the deck |
| `site/` | Live fake-door landing page (A/B €15 vs €25) with the prototype at `site/prototype/`. Deploy this folder as a static site |
| `experiments/fake-door/` | Test plan, decision rule, SQL for results, `analyze.py` |
| `research/interviews/` | Store-owner interview guide, outreach messages (EN / IT / RU), notes and coding template |
| `proposals/` | Alternative models proposed by teammates (BMC, 3D try-on, ReturnShare) and not adopted |

## Live sources

- Deck: https://www.canva.com/design/DAHZNU-sgtk/edit
- Model (source of truth for numbers): https://docs.google.com/spreadsheets/d/1PFPS67jmiOnfHjnrwQlKhfiQBzuZ1fRYI9Hr_0BeRZ0/edit

## Key numbers (model, 1 Dec 2026)

- Prices: Standard €15 / Pro €29 / Max €59 a month; €19 / €35 / €69 for stores that join from 2028
- 2027–2028: revenue €81.0k, costs €91.2k, profit −€10.2k; about €9k extra cash needed in 2028
- Break-even in year 3: 244 paying stores; SOM 597 stores
- Card fee 1.5% + €0.25 per payment (lecture 5d); team pay 6 × €500 a month from 2028

## Data status

Survey bases: 38 answers, 36 past the screen question, 31 who have returned something (base for the return-reason question).


The store-owner interviews and the fake-door landing test (7.6% → trial) in the Stage 2 report are sample data. The real versions are ready to run: `research/interviews/` and `site/` + `experiments/fake-door/` (December 2026). The shopper survey and the quoted store-owner reviews are real.

The prototype uses sample products and 900 generated reviews; no real customers.
