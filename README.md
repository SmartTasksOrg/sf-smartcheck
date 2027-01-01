# sf-smartcheck — verify AI output before you sign off — catch confident, uncited claims

**Check an AI answer against its sources before it goes out with your name on it.**

```
pip install sf-smartcheck        # one command · imports out of the box
```

Keywords: AI hallucination check · citation coverage · verify LLM output · uncited claims · AI fact-check gate · human sign-off · content provenance.

🏛 **Maps to:** NIST AI RMF MEASURE · ISO 42001 · EU AI Act Art.50 (transparency) — supporting technical controls + audit evidence, **not** a compliance product (see COMPLIANCE-CROSSWALK.md; not legal advice).

---

<!-- smarttasks-stackmap -->
## ðŸ§± Where this fits in the stack

Position of **sf-smartcheck** in the SmartTasks / IAIso dependency graph, derived from the repos' own manifests. Full map: [dependency & link matrix](https://github.com/SmartTasksOrg/IAISO/blob/main/IAIso/DEPENDENCY_MATRIX.md).

**Supporting repos it depends on (upstream):** none declared â€” this repo stands alone at the base of its chain.

**Dependent repos that build on it (downstream):** none declared yet.

```mermaid
flowchart TD
  sf_smartcheck([sf-smartcheck]):::self
  fam([SmartTasks / IAIso family]) -.composes with.- sf_smartcheck
  classDef self fill:#0b6,stroke:#073,color:#fff;
```
<!-- /smarttasks-stackmap -->

## 🔎 Symptoms you may be seeing

- An AI answer **sounded confident and was wrong**, and it went out with your name on it.
- You **can't tell which claims are actually backed** by the sources provided.
- Review is **manual and inconsistent** — some answers get checked, most don't.
- You need a **gate in front of 'send'** that flags uncited or unsupported output.

## 👥 Who this is for

Anyone who ships AI-assisted writing — analysts, support, marketing, legal ops — and the reviewers accountable for it.

## ⚠️  The problem

An agent returns a fluent answer. Fluent is not the same as supported. The unsupported sentence is the one that ends up in front of a customer or a regulator.

## 🔥  The risk

| if this happens … | area | unchecked |
|---|---|:--:|
| confident but uncited claim | output integrity | ✕ ships |
| source says X, answer says Y | grounding / faithfulness | ✕ unseen |
| no record of what was checked | review evidence | ✕ none |

## ✅  The solution

```python
from sf_smartcheck.core import check
v = check(answer="Our refund window is 60 days.", sources="Policy: refunds within 30 days.")
# v.passed / v.issues / v.citation_coverage  -> flags the unsupported claim
```

## 🔌  Snaps into your stack

| you have | the one line |
|---|---|
| an answer + its sources | `check(answer, sources)` → Verdict |
| a CI or pre-send gate | fail the step when `v.passed` is False |
| a reviewer | `v.issues` lists what to look at |

## ▶  Reproduce *your* symptom in 60 seconds

```
python -m pytest tests/test_symptoms.py -q
python tests/test_symptoms.py
```

## 🔬  Proof

```
 ✓ imports out of the box
 ✓ check() returns a structured Verdict(passed, issues, citation_coverage)
 ✓ symptom tests pass — real check() on cited vs uncited answers
```

## 🧩 The rest of the stack — this is one control; the family is the moat

| the gap this package doesn't close alone | the sibling that does |
|---|---|
| lint the prompt first | **sf-smartprompt** |
| distill the inputs | **sf-smartfeed** |
| seal the verified result | **sf-smartseal** |

Closure is a property of the **stack** (24 installable packages + `iaiso-layer0-governor`, the out-of-process Layer-0 enforcer) plus the infra you run (egress proxy, the hypervisor/KVM host) — not of any single package.

Part of the IAIso / Smart family. Apache-2.0.

<!-- smarttasks-funding -->
## Supporting this work

Open-source work from **[SmartTasks.Cloud](https://smarttasks.cloud)**. We give back about 80% of
what we learn building SmartTasks - the vetted registry, [IAIso](https://github.com/SmartTasksOrg/IAISO)
and SmartFabric - as free, open tools, and we're for keeping a **human in the loop (HITL)**. Two ways
to keep it going:

- **[Fund the work](https://smarttasks.cloud/open-source)** - one-time or monthly, any amount helps
  keep these tools free. Already a monthly supporter? [Manage it here](https://smarttasks.cloud/open-source/manage).
- **[Rep the crew that keeps a human in the loop](https://smarttasks.cloud/shop)** - HITL merch
  (print-on-demand, U.S. shipping). The badge; the mission is the point.

Prefer not to spend anything? Sign up for updates on the same page - and share the work.
