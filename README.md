# The Daily Reflection Tree

A deterministic end-of-day reflection agent for DT Fellowship assignment.

---

## What This Is

A structured decision-tree-based reflection tool that walks an employee through
three psychological axes at the end of their workday:

| Axis | Spectrum |
|------|----------|
| Axis 1: Locus | Victim ↔ Victor |
| Axis 2: Orientation | Entitlement ↔ Contribution |
| Axis 3: Radius | Self-centrism ↔ Altrocentrism |

**No LLM at runtime.** The tool is fully deterministic — same answers always produce
the same path and reflection. All intelligence is encoded in the tree structure.

---

## Repository Structure

```
/tree/
  reflection-tree.json     ← Part A: the complete tree data (47 nodes)
  tree-diagram.md          ← Part A: Mermaid visual diagram

/agent/
  agent.py                 ← Part B: Python CLI agent

/transcripts/
  persona-1-victor-transcript.md   ← Victor/Contributing/Altrocentric path
  persona-2-victim-transcript.md   ← Victim/Entitled/Self-centric path

write-up.md                ← Design rationale (2 pages)
README.md                  ← This file
```

---

## Reading the Tree (Part A)

Open `tree/reflection-tree.json`. Each node has:

| Field | Purpose |
|-------|---------|
| `id` | Unique node identifier |
| `parentId` | Parent node (builds tree hierarchy) |
| `type` | `start`, `question`, `decision`, `reflection`, `bridge`, `summary`, `end` |
| `text` | What the employee sees. `{NODE_ID.answer}` gets replaced at runtime. |
| `options` | For questions: pipe-separated choices. For decisions: routing rules. |
| `target` | Override next node (used by bridges and reflections). |
| `signal` | What axis signal to record: e.g. `axis1:internal` |

### Decision Node Routing Rules

Decision nodes use one of two rule types:

```
answer=OptionA|OptionB:TARGET_NODE_ID
axis1.dominant=internal:TARGET_NODE_ID
```

The engine evaluates rules in order and takes the first match.

### Tracing a Path Manually

Example — "Productive" day, strong internal locus:

```
START
→ A1_OPEN (answer: "Productive")
→ A1_D1 (Productive matches → A1_Q_AGENCY_HIGH)
→ A1_Q_AGENCY_HIGH (answer: "I adapted when things shifted" → signal: axis1:internal)
→ A1_D2_HIGH (Adapted matches → A1_Q2_STRONG_INT)
→ A1_Q2_STRONG_INT (answer: "I adjusted my approach" → signal: axis1:internal)
→ A1_D3 (axis1.dominant = internal → A1_R_INT)
→ A1_R_INT (reflection shown)
→ BRIDGE_1_2
→ A2_OPEN ...
```

---

## Running the Agent (Part B)

**Requirements:** Python 3.8+. No external packages needed.

```bash
cd agent
python agent.py
```

The agent:
- Loads `../tree/reflection-tree.json` automatically
- Walks every node in sequence
- Branches deterministically based on answers
- Interpolates `{placeholders}` with the employee's actual answers
- Produces a personalized summary at the end

### Sample Transcripts

See `/transcripts/` for two complete walkthroughs:
- **Persona 1** (Priya): Productive day, adapted well, helped a colleague, thought about customers
- **Persona 2** (Rajan): Frustrating day, felt stuck, kept mental score on recognition, stayed self-focused

The comparison table at the bottom of `persona-2-victim-transcript.md` shows exactly how
the same tree branched differently for each persona.

---

## Design Philosophy

The tree was designed around one constraint: **it must work for a tired person at 7pm**.

This meant:
- No question that sounds like a performance review
- No option that's obviously "the good answer"
- Reflections that meet people where they are, not where you want them to be
- A conversation that flows — not three independent surveys

See `write-up.md` for the full design rationale and psychological sources.
