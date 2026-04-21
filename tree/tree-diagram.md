```mermaid
flowchart TD
    START([START\nOpening]) --> A1_OPEN

    subgraph AXIS1["AXIS 1: LOCUS — Victim vs Victor"]
        A1_OPEN[Q: One word for today?\nProductive / Tough / Mixed / Frustrating]
        A1_D1{Decision}
        A1_Q_AGENCY_HIGH[Q: What made it go well?]
        A1_Q_AGENCY_LOW[Q: First instinct when hard?]
        A1_D2_HIGH{Decision}
        A1_D2_LOW{Decision}
        A1_Q2_STRONG_INT[Q: When unexpected, what did you do?]
        A1_Q2_MIXED_INT[Q: Where was your decision point?]
        A1_Q2_MIXED_EXT[Q: What small decision did you make?]
        A1_Q2_STRONG_EXT[Q: What kept you stuck?]
        A1_D3{Decision on axis1.dominant}
        A1_R_INT[R: You owned your response — that's agency]
        A1_R_EXT[R: Hard days pull attention outward. Find the call.]
        A1_R_MIX[R: Some moments driven, some driving. Find the hinges.]
    end

    A1_OPEN --> A1_D1
    A1_D1 -->|Productive/Mixed| A1_Q_AGENCY_HIGH
    A1_D1 -->|Tough/Frustrating| A1_Q_AGENCY_LOW
    A1_Q_AGENCY_HIGH --> A1_D2_HIGH
    A1_D2_HIGH -->|Prepared/Adapted| A1_Q2_STRONG_INT
    A1_D2_HIGH -->|Team/Lucky| A1_Q2_MIXED_INT
    A1_Q_AGENCY_LOW --> A1_D2_LOW
    A1_D2_LOW -->|Controlled/Pushed| A1_Q2_MIXED_EXT
    A1_D2_LOW -->|Waited/Stuck| A1_Q2_STRONG_EXT
    A1_Q2_STRONG_INT --> A1_D3
    A1_Q2_MIXED_INT --> A1_D3
    A1_Q2_MIXED_EXT --> A1_D3
    A1_Q2_STRONG_EXT --> A1_D3
    A1_D3 -->|internal| A1_R_INT
    A1_D3 -->|external| A1_R_EXT
    A1_D3 -->|mixed| A1_R_MIX

    A1_R_INT --> BRIDGE_1_2
    A1_R_EXT --> BRIDGE_1_2
    A1_R_MIX --> BRIDGE_1_2

    BRIDGE_1_2([BRIDGE 1→2\nShift to what you gave]) --> A2_OPEN

    subgraph AXIS2["AXIS 2: ORIENTATION — Entitlement vs Contribution"]
        A2_OPEN[Q: Most significant interaction today?]
        A2_D1{Decision}
        A2_Q_CONTRIB_HIGH[Q: Why did you step in?]
        A2_Q_CONTRIB_MID[Q: Did you hold back?]
        A2_Q_ENTITLE[Q: What did you do with that feeling?]
        A2_D2_CONTRIB{Decision}
        A2_Q2_GENUINE[Q: Did you see the impact?]
        A2_Q2_RECOGNITION[Q: What if no one noticed?]
        A2_Q2_MID[Q: What stopped you?]
        A2_Q2_ENTITLE[Q: Did you give something uncredited?]
        A2_D3{Decision on axis2.dominant}
        A2_R_CONTRIB[R: You gave beyond what was required]
        A2_R_ENTITLE[R: Entitlement looks like fairness from inside]
        A2_R_MIX[R: Mix of giving and keeping score — normal]
    end

    A2_OPEN --> A2_D1
    A2_D1 -->|Helped someone| A2_Q_CONTRIB_HIGH
    A2_D1 -->|Did what was asked| A2_Q_CONTRIB_MID
    A2_D1 -->|Deserved more / Frustrated| A2_Q_ENTITLE
    A2_Q_CONTRIB_HIGH --> A2_D2_CONTRIB
    A2_D2_CONTRIB -->|Genuine reasons| A2_Q2_GENUINE
    A2_D2_CONTRIB -->|Hoped to be noticed| A2_Q2_RECOGNITION
    A2_Q_CONTRIB_MID --> A2_Q2_MID
    A2_Q_ENTITLE --> A2_Q2_ENTITLE
    A2_Q2_GENUINE --> A2_D3
    A2_Q2_RECOGNITION --> A2_D3
    A2_Q2_MID --> A2_D3
    A2_Q2_ENTITLE --> A2_D3
    A2_D3 -->|contribution| A2_R_CONTRIB
    A2_D3 -->|entitlement| A2_R_ENTITLE
    A2_D3 -->|neutral/mixed| A2_R_MIX

    A2_R_CONTRIB --> BRIDGE_2_3
    A2_R_ENTITLE --> BRIDGE_2_3
    A2_R_MIX --> BRIDGE_2_3

    BRIDGE_2_3([BRIDGE 2→3\nWho else was in this day?]) --> A3_OPEN

    subgraph AXIS3["AXIS 3: RADIUS — Self-centrism vs Altrocentrism"]
        A3_OPEN[Q: Biggest challenge — who comes to mind?]
        A3_D1{Decision}
        A3_Q_SELF[Q: Anyone affected by how you handled it?]
        A3_Q_TEAM[Q: What did you do with team awareness?]
        A3_Q_OTHER[Q: What did you do with that perspective?]
        A3_D2_SELF{Decision}
        A3_Q2_NARROW[Q: Someone you haven't checked in with?]
        A3_Q2_EXPAND[Q: How does interdependence change today?]
        A3_Q2_TEAM[Q: Someone you noticed but didn't acknowledge?]
        A3_Q2_OTHER[Q: Does your work connect to end users?]
        A3_D3{Decision on axis3.dominant}
        A3_R_ALTO[R: Wider frame today — that's real perspective]
        A3_R_TEAM[R: Team in your frame. That matters.]
        A3_R_SELF[R: Mostly internal today. One glance outward tomorrow.]
    end

    A3_OPEN --> A3_D1
    A3_D1 -->|Just me| A3_Q_SELF
    A3_D1 -->|My team| A3_Q_TEAM
    A3_D1 -->|Colleague/Customer| A3_Q_OTHER
    A3_Q_SELF --> A3_D2_SELF
    A3_D2_SELF -->|Fully contained/Hadn't thought| A3_Q2_NARROW
    A3_D2_SELF -->|Others affected/Downstream| A3_Q2_EXPAND
    A3_Q_TEAM --> A3_Q2_TEAM
    A3_Q_OTHER --> A3_Q2_OTHER
    A3_Q2_NARROW --> A3_D3
    A3_Q2_EXPAND --> A3_D3
    A3_Q2_TEAM --> A3_D3
    A3_Q2_OTHER --> A3_D3
    A3_D3 -->|altrocentric| A3_R_ALTO
    A3_D3 -->|team| A3_R_TEAM
    A3_D3 -->|self| A3_R_SELF

    A3_R_ALTO --> SUMMARY
    A3_R_TEAM --> SUMMARY
    A3_R_SELF --> SUMMARY

    SUMMARY[SUMMARY\nAxis tallies + interpolated reflection] --> END([END\nRest well. Same time tomorrow.])

    style AXIS1 fill:#f0f4ff,stroke:#6366f1
    style AXIS2 fill:#f0fff4,stroke:#22c55e
    style AXIS3 fill:#fff7f0,stroke:#f97316
    style START fill:#1e293b,color:#fff
    style END fill:#1e293b,color:#fff
    style SUMMARY fill:#7c3aed,color:#fff
    style BRIDGE_1_2 fill:#e2e8f0
    style BRIDGE_2_3 fill:#e2e8f0
```
