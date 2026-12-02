# Simulation rules

Status: **approved line of reference** (owner decisions, 2026-12-02). The short standing conditions are in the root `CLAUDE.md`, section "Test simulations"; this document holds the full rules.

## 1. Two kinds of simulation

| Kind | Who acts | Goal |
|---|---|---|
| **Stress test** | A developer | Break the harness. Errors may be fixed when safe (with a test, no weakened test or gate check, no norm value touched, no git write unless asked); otherwise they go to the backlog |
| **End-user simulation** | A person who is not a developer: client, owner, architect, installer or engineer, as the case needs | Learn what a user understands, completes, cannot complete, does not know, expects Harness to derive, and where they get confused or blocked |

When a request is unclear, ask which kind it is.

## 2. Where simulations live

1. Every simulation lives inside the repository, under `tmp/` (git-ignored, never committed). `E:\tmp\` no longer exists.
2. `tmp/` is the zone of execution: simulations, benchmarks, runs, release validations, complete projects. `.local/` is the zone of analysis: UX, Discovery, architecture, design, findings and conceptual simulation.
3. The official form accepts a project folder only outside the repository or under `tmp/`, so a project created through it is under `tmp/`. `.local/` cannot host one.
4. Findings and review documents of a simulation go to `.local/sim-NNN/`, the same number as the simulation.
5. Fictional data only: never a real client, site, load, plan or supplier; never `projects/` of the repository.

## 3. Numbering

1. Format `sim-NNN`: `sim-001` to `sim-999`. Correlative, consecutive, never reused, never skipped.
2. The first number under this rule is `sim-019`: the highest number in the legacy history is `sim-18`, and a number that was ever used is never reused.
3. **The next number is computed, never remembered:** list every `sim-*` folder in `tmp/`, in `tmp/simulaciones/` and the index, take the highest number and add one.
4. A simulation folder is `tmp/sim-NNN/`, directly under `tmp/`, until a reorganisation policy exists. The project inside follows the layout: `inputs/`, `deliverables/`, hidden `.epc/`.
5. Material that is not a simulation (benchmark runs, release validations, worktrees, historical tests, reference documents) gets no `sim-NNN` number. Its naming is decided in the reorganisation policy.

## 4. Before running

| Step | What |
|---|---|
| Fresh copy | Re-read the repository from a clean copy of the branch under test (code, `CLAUDE.md`, `BACKLOG.md`); record the commit hash |
| Persona | Write who is acting, what they know, what they do not know, what they expect Harness to derive, what they want. Before running. Without a persona the test is a developer test |
| Expectations | Write the expected results before running; the verdict is given against them, not against whether something was produced |
| Request | In the persona's own words, saved as a `.md` in the project's `inputs/minutes/` |
| Number | Section 3.3, and reserve it in the index before the run |
| Mode | `--mode edit` (ADR-0035). Norm records stay `pending review`; no norm value is changed or marked verified; the output carries the "EDIT MODE: norm values not verified, not for production" mark. Simulated sign-off only on fictional edit-mode projects, with a test actor id, never the owner's name |
| External services | A fictional site may be sent to PVGIS; the location of a real project is never sent to an external service without the owner's go-ahead |

## 5. While running

1. Use only the designed interfaces: the official form (the landing page and its API), the agents, the skills and the `epc` CLI or MCP for what a real user does with them. For a project creation test the form is the only route that builds the answers, the loads and the engine inputs.
2. Do not invent: no private scripts for the project, layouts, layer names, file names or formats outside the design. A thin client that only sends what the page would send is allowed; anything that builds project content is not.
3. Act as the persona. Complete only what they know; mark what they do not. Do not use knowledge the persona lacks to get past a block.
4. **No self-fixes.** Do not fix the harness while simulating: the goal is to find bugs. Every temporary workaround and every bug or gap is written in the log: what was tried, what failed, the workaround, the expected behaviour.
5. Record at each step what the user sees, what is asked, what they answer, what they cannot answer, what is missing and what the system concluded. Each discipline is Ready, Partially Ready or Blocked, with the reason; none starts silently with a missing critical fact.
6. A simulation produces the same classes of output a real project would: discovery report, study plan, findings, assumptions, risks, decision gates, information requests, deliverables, readiness per discipline. Where the platform does not yet produce one, the step is walked by hand and marked so.
7. A simulation of project creation follows the minimum sequence: create the project; generate the form; fill only what a person really knows; mark what they do not; see what Harness understood; review the Discovery; review the proposal; approve or reject; only then engineering. Steps that do not exist are walked by hand and the missing capability is logged.

## 6. The legacy history

1. Everything in `tmp/` and `.local/` that existed on 2026-12-02 is LEGACY until a reorganisation policy is approved by the owner.
2. Do not move, delete, rename or reorganise it; analyse only. Known conditions: duplicated numbers (`sim-01` to `sim-04` and `sim-14`), folders without a number (`sim13_building`, `sim_pv_01`), benchmark runs, release validations and a registered git worktree under `tmp/`.
3. The `sim-14` of Project 02 (`tmp/simulaciones/sim-14`) is a historical legacy conflict with the earlier `tmp/sim-14`: not renumbered, modified or touched.
4. New simulations never write into legacy folders.

## 7. What each simulation leaves behind

| What | Where |
|---|---|
| The project | `tmp/sim-NNN/` |
| The dialogue: request, questions of the form, answers, decisions | `inputs/minutes/` of the project, as a `.md` |
| The log: steps, workarounds (tried, failed, workaround, expected), gaps and bugs (evidence, expected), driver slips marked as the operator's own | `tmp/sim-NNN/LOG.md` |
| The findings, in English | `.local/sim-NNN/` |
| The report to the owner | In the conversation, in Spanish: verified facts separated from assumptions; which stages produced output, what failed or is not supported, times, where the files are |

## 8. The index

1. One index lists every simulation: number, persona, project, repository commit, kind, result, new gaps, which earlier gaps now pass or still fail, location. It is `tmp/SIMULATIONS_INDEX.md`; the legacy indexes are not edited.
2. A simulation is added **before** it starts (the number is reserved) and completed when it ends. A number in the index is never reused, even for an aborted simulation.
3. Never delete an earlier simulation unless the owner asks.

## 9. A simulation is neither a release nor an approval

1. A simulation never changes `main`, `dev` or any branch, and the standing release authorisation does not apply to it.
2. Its output is never evidence that a norm value is verified, that a structure is approved or that a design is certified. The standing status lines of the root `CLAUDE.md` apply.
3. It passes or fails against expectations written before it runs.

## 10. Decisions recorded (owner, 2026-12-02)

OD-S1: first number `sim-019`. OD-S2: folder directly under `tmp/`. OD-S3: findings in `.local/sim-NNN/`. OD-S4: index `tmp/SIMULATIONS_INDEX.md`. OD-S5: benchmark runs and release validations are not simulations and get their own rule in the reorganisation policy. OD-S6: the root `CLAUDE.md` carries the standing conditions and points here. The exit criterion for the first real PV project is in the root `CLAUDE.md`, section "Project definition", and is not repeated here.
