# Five checks from my engineering work

[Portfolio](https://github.com/Kunneaa) · [Explore the Power BI layout](https://kunneaa.github.io/power-bi-report-map/)

I picked one question from each project that could change whether I trust its output. Each example describes a test I ran locally. The totals cover the corresponding suite. Coverage applies to the code named in each section.

The public repository checks the format of these summaries. The underlying suites and source data stay private.

## Telecom churn

**When should holdout metrics appear?**

The cross-validation test returned no final model or test metrics. A separate final-fit test returned the trained pipeline and a holdout metric.

**95 tests passed** · 99.25% coverage · Python modules

*Scope.* Some fits raised convergence warnings. These checks cover experiment behavior. Full notebook training was outside this run.

## Vietnamese video search

**Can a subtitle search preserve Vietnamese tones?**

Search handled decomposed Unicode, extra whitespace and case changes while preserving distinctions between tones. It returned the original subtitle with its timestamps. Invalid ranges were rejected.

**6 tests passed** · 86.96% coverage · Shared subtitle utilities

*Scope.* The frontend also built successfully. The full video index and retrieval service were outside this run.

## Conveyor design calculator

**What happens to a maintained catalog on restart?**

The startup check recorded zero writes to an existing catalog. Separate checks rejected unfiltered updates and deletes and verified that database exceptions stayed out of client messages.

**3 tests passed** · 93.20% coverage · Database adapter

*Scope.* These tests used a database double. They do not establish behavior under load or with a live database.

## Risk-aware path planning

**Can the planner take an illegal shortcut?**

The planner rejected blocked diagonal corners. The path cost matched an independent shortest-path implementation on 100 reproducible test grids.

**7 tests passed** · 100.00% coverage · Path planner

*Scope.* These checks cover a simulation. The grids are test fixtures and provide no evidence about real-world driving safety.

## Explainable physics QA

**Can the system return an answer outside the approved plan?**

The tests rejected results that fell outside the compiled plan and checked unit handling in the offline path. The suite also passed 1,353 subtests.

**62 tests passed** · 84.62% coverage · Python source tree

*Scope.* One optional local language-model test was skipped. These results do not measure live model accuracy.
