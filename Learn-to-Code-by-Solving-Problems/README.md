# Learn to Code by Solving Problems — Teacher Handbook

Private teacher materials. Each problem has a runnable Jupyter notebook: Define → Plan → Try → Iterate → Verify → Reflect & Transfer.

**Version 1 is always the complete textbook solution**, preserving variable names and logic. Textbook refinements are explicitly labeled. Our teaching extensions are explicitly distinguished from textbook alternatives. Use the test cells to compare all versions with identical inputs. No PDF or paper inserts required.

## Visual Edition — Midnight Ocean

All 35 notebooks use a consistent instructional palette and section hierarchy. The 25 main examples include an SVG algorithm flow, problem-specific manual trace, version roadmap, bilingual reasoning, and common pitfalls. Nine main examples additionally include a dedicated Visual Lab (cycle arithmetic, playlist rotations, encoded chunks, neighborhood number lines, student allocation, matrix aggregation, graph coloring, range counting, and interval union). The 10 chapter exercise notebooks include a chapter-specific practice diagram and checklist, without invented official answers.

| Section | Color | Purpose |
|---|---|---|
| Define | Blue | Understand the contract and manually solve examples |
| Plan | Cyan | Discover the algorithm and its state transitions |
| Try | Indigo | Preserve the complete original textbook baseline |
| Iterate | Amber | Diagnose, derive, compare and refine |
| Verify | Green | Compare outputs across versions |
| Reflect & Transfer | Purple | Extract reusable patterns |

### How to use the visuals
SVG diagrams are embedded as precomputed notebook outputs, with self-contained Python/IPython display cells that can regenerate them. Expand the hidden source if you want to edit a diagram. No separate image files or custom Jupyter theme installation are required. The adjacent Markdown trace tables and explanations provide a readable fallback if a notebook renderer does not display SVG output. The palette is a content theme; it does not override the user's JupyterLab or Colab interface theme.

**Verification scope:** Original executable code cells were preserved during the visual redesign. All 35 notebook updates were committed. A representative SVG (Village Neighborhood) was rendered locally for visual inspection. Full Python execution, online-judge acceptance, and every client-specific rendering mode have not yet been verified.

## Chapter 1 — Getting Started
- [Chapter Exercises — 5 original exercises](Chapter_01/Chapter_Exercises.ipynb) — exercise register and working template; official solutions optional
- [01 Word Count](Chapter_01/01_Word_Count.ipynb)
- [02 Cone Volume](Chapter_01/02_Cone_Volume.ipynb)

## Chapter 2 — Making Decisions
- [Chapter Exercises — 5 original exercises](Chapter_02/Chapter_Exercises.ipynb) — exercise register and working template; official solutions optional
- [03 Winning Team](Chapter_02/03_Winning_Team.ipynb)
- [04 Telemarketers](Chapter_02/04_Telemarketers.ipynb)

## Chapter 3 — Definite Loops
- [Chapter Exercises — 7 original exercises](Chapter_03/Chapter_Exercises.ipynb) — exercise register and working template; official solutions optional
- [05 Three Cups](Chapter_03/05_Three_Cups.ipynb)
- [06 Occupied Spaces](Chapter_03/06_Occupied_Spaces.ipynb)
- [07 Data Plan](Chapter_03/07_Data_Plan.ipynb)

## Chapter 4 — Indefinite Loops
- [Chapter Exercises — 6 original exercises](Chapter_04/Chapter_Exercises.ipynb) — exercise register and working template; official solutions optional
- [08 Slot Machines](Chapter_04/08_Slot_Machines.ipynb)
- [09 Song Playlist](Chapter_04/09_Song_Playlist.ipynb)
- [10 Secret Sentence](Chapter_04/10_Secret_Sentence.ipynb)

## Chapter 5 — Lists
- [Chapter Exercises — 12 original exercises](Chapter_05/Chapter_Exercises.ipynb) — exercise register and working template; official solutions optional
- [11 Village Neighborhood](Chapter_05/11_Village_Neighborhood.ipynb)
- [12 School Trip](Chapter_05/12_School_Trip.ipynb)
- [13 Baker Bonus](Chapter_05/13_Baker_Bonus.ipynb)

## Chapter 6 — Designing Programs with Functions
- [14 Card Game — V1–V6, full code, per-version tests, and 3 flowcharts](Chapter_06/14_Card_Game.ipynb)
- [Card Game Optimization Map — 14 directions, OOP / preprocessing / streaming illustrated](Chapter_06/Card_Game_Optimization_Guide.md)
- [15 Action Figures](Chapter_06/15_Action_Figures.ipynb)
- [Chapter Exercises — 6 numbered exercises](Chapter_06/Chapter_Exercises.ipynb) — exercise register; official solutions optional

**Standalone Chapter 6 flowcharts:** [OOP](Chapter_06/visuals/14_Card_Game_V4_OOP.svg) · [Preprocessing](Chapter_06/visuals/14_Card_Game_V5_Preprocessing.svg) · [Streaming](Chapter_06/visuals/14_Card_Game_V6_Streaming.svg). Images are ASCII-safe SVG files and also embedded in the Notebook to avoid relying on one display method.

## Chapter 7 — Reading and Writing Files
- [16 Essay Formatting](Chapter_07/16_Essay_Formatting.ipynb)
- [17 Farm Seeding](Chapter_07/17_Farm_Seeding.ipynb)
- [Chapter Exercises — 7 numbered exercises](Chapter_07/Chapter_Exercises.ipynb) — exercise register; official solutions optional

## Chapter 8 — Organizing Values Using Sets and Dictionaries
- [18 Email Addresses](Chapter_08/18_Email_Addresses.ipynb)
- [19 Common Words](Chapter_08/19_Common_Words.ipynb)
- [20 Cities and States](Chapter_08/20_Cities_and_States.ipynb)
- [Chapter Exercises — 7 numbered exercises](Chapter_08/Chapter_Exercises.ipynb) — exercise register; official solutions optional

## Chapter 9 — Designing Algorithms with Complete Search
- [21 Lifeguards](Chapter_09/21_Lifeguards.ipynb)
- [22 Ski Hills](Chapter_09/22_Ski_Hills.ipynb)
- [23 Cow Baseball](Chapter_09/23_Cow_Baseball.ipynb)
- [Chapter Exercises — 10 numbered exercises](Chapter_09/Chapter_Exercises.ipynb) — exercise register; official solutions optional

## Chapter 10 — Big O and Program Efficiency
- [24 Longest Scarf](Chapter_10/24_Longest_Scarf.ipynb)
- [25 Ribbon Painting](Chapter_10/25_Ribbon_Painting.ipynb)
- [Chapter Exercises — 8 numbered exercises](Chapter_10/Chapter_Exercises.ipynb) — exercise register; official solutions optional

Source: Daniel Zingaro, *Learn to Code by Solving Problems* (No Starch Press). Examples and baseline listings referenced in each notebook. Teacher-only; do not distribute answer notebooks to students.

## Chapter exercise policy
All 73 numbered chapter-end exercises from Chapters 1–10 are indexed in textbook order (including Chapter 6's revisit/refactor assignment). Author-provided answers are optional: do not invent or mislabel a V1 for exercises without a verified official answer. The exercise notebooks are registers and optional working templates, not completed answer keys.

## Coverage and verification
25 main examples, 73 numbered exercise entries, all 10 chapters. Main-example V1 preserves the first complete printed textbook listing, even when the baseline is intentionally too slow. Textbook alternatives and our extensions are labeled. For USACO file-based problems, test harnesses use temporary directories. Notebook structure and repository paths were checked; local Python execution and judge acceptance have not yet been verified.
