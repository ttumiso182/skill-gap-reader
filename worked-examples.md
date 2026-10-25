# Skill-Gap Reader — Worked Examples

Before writing any code, I decoded real South African job ads **by hand**, to
define what "correct output" should look like.

The tool I'm building (v1) does one thing: take **one job ad** and return the
skills that role **actually requires**, ranked by how central they are, each
flagged as something I **have** or a **gap** — so I can see exactly where I
stand against that ad.

These three worked examples are the spec for v1.

## How I read an ad
- A **skill** is what I need on day one. A **duty** is what I'd do once I'm in
  the job. The tool keeps skills and drops duties.
- Some ads are **eligibility-gated** (gate on degree, marks, experience,
  location) rather than **skills-gated** (gate on named technologies). The tool
  has to tell these two shapes apart.

---

## Example 1 — Nedbank: TalentForge Tech Graduate Programme
**Johannesburg · 24-month contract · closed 03 Nov 2026 · eligibility-gated**

Requirements, ranked (most central first):
1. Completed bachelor's (NQF7+) in CS / IT / IS / Data Science / Maths / related — HAVE (BICT Honours)
2. Aggregate ≥ 65% across the qualification — HAVE (77%, Cum Laude)
3. Recent grad / <24 months relevant work experience — HAVE (graduated 2025)
4. Willing to be based in Johannesburg — GAP* (I'm in Mbombela)

\*GAP #4 is a relocation decision, not a skill I lack.

How I separated real from boilerplate:
- The whole "Key Responsibilities" list (collaborate, maintain professional
  standards, build relationships, contribute to culture) is boilerplate — dropped.
- Named hard technical skills: almost NONE. "Exposed to engineering, data,
  security, infrastructure" is what you *gain*, not what you need.
- This is an **eligibility-gated** ad, not a skills-gated one.

---

## Example 2 — E&D Recruiters: Junior Software Developer
**Johannesburg (Rosebank / Parktown North) · CS degree · 0–2 yrs · skills-gated**

Required skills, ranked (most central first):
1. Python — HAVE
2. JavaScript — (confirm)
3. PHP — GAP?
4. SQL / MySQL databases — HAVE (BICT covered databases)
5. Web development — (confirm)
6. Linux (primary environment) — partial? (confirm)
7. CI/CD pipelines & automation — GAP?
8. Cloud-based development — partial / GAP?
9. Mobile development — HAVE (Flutter, from MedAdhere)
10. C++ — (confirm)
11. Basic network setup — (confirm)

Gates (not skills): CS degree — HAVE (BICT). 0–2 yrs — HAVE.

> Note: the have/gap flags above still need a final confirm pass from me.

How I separated real from boilerplate:
- Dropped "collaborating with electronic engineers" and "engaging in research
  to improve systems" — real duties, but not skills that gate entry.
- Everything ranked above is a named, checkable technology. That's the
  difference from a graduate programme — there's an actual stack.
- The same ad is reposted on PNet and Careers24 with experience drift
  (0–2 vs 1–2 yrs). Ads drift across sites — decode, then verify on the original.

---

## Example 3 — Boulder: Junior Data Scientist
**Pretoria (Hazelwood) · CS/DS/IT qualification · 0–1 yrs (not required) · skills-gated**

Required skills, ranked (most central first):
1. SQL (incl. SSMS — SQL Server) — HAVE
2. Power BI — GAP
3. Python — HAVE

Gates: CS/DS/IT qualification — HAVE (BICT). 0–1 yrs — HAVE (0, and it's "not required").

How I separated real from boilerplate:
- Dropped the duties — "maintain Power BI reports," "reconcile stock,"
  "monitor databases." Those are what I'd *do* on the job, not skills I need
  to walk in with.
- Kept only the three named tools: SQL, Power BI, Python.
- "Advantageous but not required" next to experience = that gate is soft, so
  0 years doesn't rule me out.

**Finding from this one:** my only real gap for this whole role is **Power BI**.
That single-skill clarity is exactly what the tool is meant to produce.
