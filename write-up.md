# Design Rationale — The Daily Reflection Tree

## Why These Questions

The hardest constraint in this assignment isn't the code — it's writing questions that a
tired person at 7pm would actually stop and think about.

I started by ruling out anything that sounded like a performance review ("Did you hit your
targets?"), a therapy session ("How did that make you feel?"), or a motivational poster
("What's one thing you're grateful for?"). Those register as noise. People click through them.

Instead, I aimed for questions with a specific quality: **forced observation**. Each question
asks the employee to locate a specific moment — not rate their day generally, but recall an
actual decision, interaction, or instinct. "When something didn't go as planned, what was your
first instinct?" is harder to answer on autopilot than "How would you rate your day?".

### Axis 1 — Locus (Victim vs Victor)

The psychology here is Rotter's (1954) internal-external locus of control spectrum and
Dweck's (2006) growth vs fixed mindset. Both converge on the same insight: people with an
internal orientation believe their actions influence outcomes; people with an external
orientation believe outcomes are shaped by circumstances, luck, or others.

The key design challenge: **how do you surface this without asking "Do you feel in control?"**
— a question so transparent that everyone picks the "good" answer?

My solution was to route through the *word* they used for their day. If someone called it
"Frustrating" or "Tough," the first branch question asks about their *first instinct* when
things got hard — not about what happened. This sidesteps self-presentation bias.
The options ("Figure out what I could control" vs "Feel stuck, unsure what to do") are all
socially acceptable answers — no one feels shamed for picking "Feel stuck."

The second Axis 1 question then deepens the probe. For someone already on the external branch,
asking "What kept you there?" rather than "Why didn't you take control?" respects their
experience while still surfacing the pattern.

### Axis 2 — Orientation (Entitlement vs Contribution)

The source material here is Organ's (1988) Organizational Citizenship Behavior — the idea that
discretionary effort beyond formal job requirements is the real signal of contribution — and
Campbell et al.'s (2004) work on psychological entitlement as a stable, often invisible belief
that one deserves more than others.

The critical insight from the research: **entitlement is invisible from the inside**. It doesn't
feel like entitlement; it feels like fairness. Someone thinking "I deserved more credit" doesn't
experience themselves as entitled — they experience themselves as wronged.

This shaped my approach: instead of asking "Are you entitled?", I ask about what the employee
*did* with their feelings of unrecognition ("kept score in my head" vs "raised it directly with
someone" vs "stayed focused on the work"). The behavior reveals the orientation more honestly
than any direct self-assessment would.

The contribution branch also has a subtle trap: "I hoped it would be noticed." Catching this
option — which registers as contribution on the surface but is really recognition-seeking —
was important. I added a follow-up question specifically for employees who pick it: "What would
it feel like to do the exact same thing and have no one notice at all?" This is a genuine probe
of whether the giving was intrinsic or transactional.

### Axis 3 — Radius (Self-centrism vs Altrocentrism)

Maslow's (1969) later work on self-transcendence — the stage above self-actualization, often
left off the famous pyramid — argues that the healthiest orientation is outward: "What does the
world need from me?" rather than "What do I need?". Batson's (2011) work on perspective-taking
adds that this isn't automatic; it requires an active cognitive shift.

The opening question ("When you think about today's biggest challenge — who comes to mind?")
was deliberately designed with a progression from narrow (A: "Just me") to wide (D: "The
customers we ultimately serve"). The options are in order of expanding radius, which allows
the decision routing to be clean.

The most interesting branch here is the "Just me" branch. Rather than jumping to a lecture
about self-centrism, the first follow-up question opens a door: "Was there anyone affected
by how you handled it, even indirectly?" This often prompts a genuine reconsideration.
Many people who answer "Just me" actually haven't thought about ripple effects — not because
they're selfish, but because they hadn't zoomed out. The question does that zooming for them.

---

## How I Designed the Branching

### Trade-offs

**Depth vs breadth.** I chose to go two questions deep on each axis rather than covering
more ground shallowly. A 25-node tree that meaningfully changes based on your answers is
more valuable than a 40-node tree that feels like a survey.

**Routing complexity.** Each axis has two layers of branching: first by the employee's word
for their day (or primary interaction type), then by a deeper follow-up. Decision nodes
accumulate signals from both layers, so the final axis reflection is based on two data points,
not one. This prevents a single "lucky" answer from generating an unearned positive reflection.

**Non-symmetric options.** The options within each question are not balanced 2:2 between
the poles. Real people don't fall neatly into binary categories. Options like "I adapted on
the fly" and "I asked for help" both indicate internal locus through different mechanisms.
Multiple paths can lead to the same signal, which makes the tree feel natural rather than
formulaic.

**The tone of reflections.** Every reflection node was written to meet the employee where
they are, not where you want them to be. The external-locus reflection doesn't say
"You need to take more ownership." It says: "Somewhere in today, you made a call. Noticing
that call is where agency starts to grow." The difference is invitation vs judgment.

### What I Would Improve With More Time

1. **Session continuity.** Right now, each session is independent. With persistence, the tree
could reference previous sessions: "Last week you said today was 'Frustrating' — how does
today compare?" This would make the axis tracking genuinely useful over time.

2. **The bridge questions could carry more.** Currently the bridge nodes just transition.
They could do more work by explicitly connecting what was surfaced in Axis 1 to the framing
of Axis 2: "You said you pushed through alone earlier. Here's a related question about
what you gave today..."

3. **More options per question.** 4 options is a minimum. 5 or 6 would allow more nuanced
routing without overwhelming the employee. Particularly for Axis 2, there's a middle
ground between "genuinely gave" and "kept score" that I couldn't fully capture with 4 options.

4. **A weekly summary node.** After 5 sessions, the tool could show a pattern across the
week: "This week you leaned external on 3 of 5 days. Tuesday was different — what changed?"
This is where a deterministic system starts to feel genuinely powerful.

---

## Psychological Sources

- Rotter, J.B. (1954). *Social learning and clinical psychology.* Prentice-Hall.
- Dweck, C. (2006). *Mindset: The New Psychology of Success.* Random House.
- Organ, D.W. (1988). *Organizational Citizenship Behavior.* Lexington Books.
- Campbell, W.K. et al. (2004). Psychological entitlement. *Journal of Personality and Social Psychology*, 83(1).
- Maslow, A.H. (1969). The farther reaches of human nature. *Journal of Transpersonal Psychology*, 1(1).
- Batson, C.D. (2011). *Altruism in Humans.* Oxford University Press.
