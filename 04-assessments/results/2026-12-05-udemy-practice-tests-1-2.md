# Udemy Practice Tests 1 & 2 — Baseline Result

**Date recorded:** 2026-12-05 · **Mode:** practice mode, **untimed** · **Analysis:** Claude in Chrome, verified by Claude Code against the TOGAF Standard 10th Ed. (C220, 2025)

This replaces the planned W0 baseline quiz.

## Score

| | Test 1 | Test 2 | Total |
|---|---|---|---|
| Correct | 28/40 (70%) | 29/40 (72.5%) | **57/80 (71%)** |

Pass mark is 60%. Target before the exam: **≥ 80%, timed** (60 min, no ESL extra time).
⚠️ Both tests were untimed — real exam speed is not yet measured.

## By domain

| Domain | Correct | Rate |
|---|---|---|
| **Architecture Governance & Architecture Board** | 4/8 | **50%** ⚠️ |
| **Enterprise Continuum & Architecture Repository** | 7/12 | **58%** ⚠️ |
| ADM Techniques (Principles, Gap, Risk, BTRA) | 6/9 | 67% |
| Deliverables | 4/6 | 67% |
| Views / Viewpoints / Artifacts / concept model | 6/9 | 67% |
| Applying the ADM (landscape levels, partitioning) | 3/4 | 75% |
| Documentation set structure | 4/5 | 80% |
| ADM Phases (incl. Requirements Management) | 17/21 | 81% |
| Building Blocks & Core Concepts | 6/6 | 100% |

**Question format:** negative questions (EXCEPT / NOT / FALSE): 5/9 = **56%** ⚠️ — below average.

## Weak area 1 — Architecture Governance & Architecture Board (50%)

- **Definition** — see verification note V1 below: the analysis was partly wrong here.
  - Part 0, Definition 4.14: Architecture Governance = *"The practice of monitoring and directing architecture-related work."*
  - Part 5, 3.1.1: *"the practice and orientation by which Enterprise Architectures and other architectures are managed and controlled at an enterprise-wide level."*
  - Q11: enterprise-wide EA is governed by **Architecture Governance**, not Corporate Governance.
- **Architecture Board responsibilities are control-focused** (Part 5, Ch. 4): consistency between sub-architectures, targets for re-use, enforcing compliance, granting dispensations, monitoring and control of the Architecture Contract, escalation of out-of-bounds decisions.
  - NOT Board responsibilities (missed twice): "helping management understand the value of EA"; "creating a high-level aspirational vision" (that is Phase A).

📖 Part 5 *EA Capability and Governance* — 3.1.1, 3.1.2, Ch. 4 (4.2–4.4)

## Weak area 2 — Enterprise Continuum & Architecture Repository (58%)

- **Direction** (Part 4, 6.5): left → right = **specialization** (generic → organization-specific: Foundation → Common Systems → Industry → Organization-Specific). Right → left = **generalization for re-use**. Both directions exist; read which one the question asks about. (Q12 asked about the Solutions Continuum moving toward specific.)
- **The diagram:** top row = Architecture Continuum, bottom row = Solutions Continuum; left = generic, right = specific.
- **8 Architecture Repository components** (Part 0, 3.10): Architecture Metamodel · Architecture Capability · Architecture Landscape · Standards Library · Reference Library · Governance Repository · Architecture Requirements Repository · Solutions Landscape.
  - *Architecture Capability* = parameters, structures, and processes that support governance **of the Architecture Repository itself**.
  - *Governance Repository* = record of governance activity **across the enterprise**.

📖 Part 0 *Introduction and Core Concepts* 3.10, 3.11 · Part 4 *Architecture Content* Ch. 6

## Other patterns

1. **42010 concept model (wrong in both tests):** a Viewpoint references Model Kinds; a Model Kind governs Architecture Models; a View incorporates Models. (Part 0, 3.16 Figure 3-10; Definition 4.58)
2. **Negative questions:** mark each option T/F first, then pick the F. (Test 2 Q6: "a principle has name, statement, rationale, implications" is TRUE.)
3. **Initial vs. final in the ADM:**
   - Phase E = *initial* Implementation and Migration Plan; Phase F = *finalizes* it.
   - Phase H objective: "Ensure that the Enterprise Architecture Capability meets current requirements" (not Preliminary).
   - BTRA is first conducted in **Phase A**; Phase E reviews its findings.
4. **Principle categories:** "Interoperability" is a **Technology** principle (Principle 21). Go through all 21 example principles in Part 2, 2.6.

## Verification notes (checked against the official PDFs)

| # | Claim in the analysis | Verdict |
|---|---|---|
| V1 | Governance definition is "a system by which architectures are directed and controlled"; Jing's "monitoring & directing" was wrong | ❌ **Incorrect.** "Directed and controlled" is the OECD definition of *corporate* governance, quoted in Part 5 3.1.1. The TOGAF definition (Part 0, 4.14) is literally "the practice of **monitoring and directing** architecture-related work". Jing's wording matches the official definition. Review the exact question: the error may have been elsewhere, or the question may use older (TOGAF 9) wording. |
| V2 | Test 1 Q22: "applies to all phases" might be correct | ✅ **Likely correct.** Ch. 13.1 objective: "Ensure that the Requirements Management process is sustained and operates for all **relevant** ADM phases"; Ch. 3 calls it "a continuous phase … reflected in all other phases". Check what the other options said. |
| V3 | Both continuums go generic → specific | ⚠️ **Partly.** True for specialization, but the standard also describes right → left generalization for re-use (Part 4, 6.5). |
| V4 | Board responsibilities, Repository components, Phase E/F, Phase H, BTRA, Interoperability | ✅ Confirmed. |

## Action list

- [ ] Part 5 Ch. 3–4 (≈1 h) — memorize the Board responsibilities list
- [ ] Enterprise Continuum diagram + 8 repository components
- [ ] 42010 concept model (Figure 3-10)
- [ ] Re-check Test 1 Q22 and Test 2 Q11 against the notes above
- [ ] Redo both tests **timed** (60 min each) — target ≥ 80%, watch negative questions
