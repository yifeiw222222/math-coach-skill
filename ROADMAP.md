<div align="center">

# math-mistake-analyst.skill Roadmap

### Build a deep math mistake analyst for every learner

<br>

We are turning this project into a skill generator for a synthetic math mistake analysis agent.

The goal is not to clone one real teacher.
The goal is to synthesize question banks, teaching notes, correction cases,
and mistake-pattern research into one agent that can actually diagnose, guide, practice, and report.

*Last updated: 2026-04-22*

</div>

---

## What's Done (Current Refactor Target)

| Capability | Status |
|------------|:------:|
| Core skill architecture (`SKILL.md` + prompts + writer) | In Progress |
| Math mistake diagnosis interaction model | In Progress |
| Multi-source synthesis model | In Progress |
| Incremental evolution and correction | In Progress |
| Version control and rollback | In Progress |

---

## What's Next

### Phase 1 — Core Math Mistake Analyst MVP

- `/create-math-mistake-analyst` full creation workflow
- Intake optimized for school stage, math domains, error taxonomy, and tutoring style
- `Method + Persona` dual-model architecture for mistake diagnosis and student interaction
- First runnable artifact under `math_mistake_analysts/{slug}`

### Phase 2 — Better Error Taxonomy and Knowledge Organization

- Structured `knowledge_sources` with source roles and weighting
- Stable mistake taxonomy across reading, concept, formula, calculation, reasoning, and expression errors
- Better organization for `knowledge/lesson_notes/`, `knowledge/problem_sets/`, and `knowledge/error_patterns/`
- Stable markdown indexing across school stages, chapters, and material types
- Support for topic + error-tag based exercise matching

### Phase 3 — Deeper Socratic Coaching Behavior

- Stronger “diagnose first, guide later” interaction loops
- Better hint ladders for students who are partly stuck vs completely stuck
- Clearer mastery checks: this problem vs this type of problem
- Better handling of anxiety, frustration, and repeated failure

### Phase 4 — Student Records and Teacher Insight

- Per-student longitudinal records under `students/`
- Better aggregation for high-frequency errors and mastery trends
- Manual daily report generation under `reports/daily/`
- Teacher-facing summaries that convert directly into lesson-planning actions

### Phase 5 — Scheduling, Evaluation, and Real-World Testing

- Optional scheduling / trigger integration for daily report generation
- Regression scripts for common mistake scenarios
- Side-by-side evaluation across different source mixes
- Feedback loop from real student correction sessions and teacher usage

---

## Guiding Principles

- Do not clone one person; synthesize a high-quality analyst
- Do not answer too early; diagnose before hinting
- Do not replace thinking; use Socratic questions to keep the student involved
- Do not flatten conflicts; keep school stage, topic, and student state visible
- Do not stop at diagnosis; close the loop with practice and teacher insight
