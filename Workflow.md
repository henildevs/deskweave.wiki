An architect writes the plans and reviews. An agent writes the code. CI checks every change.
The loop repeats once per [Roadmap](Roadmap) milestone.

## Four parties share one GitHub repo

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart LR
    You(["Owner"])
    Arch(["Claude Opus 5.5<br/>architect and reviewer"])
    Agent(["Antigravity cloud agent<br/>Gemini Helium High"])
    CI(["GitHub Actions<br/>CI checks"])
    GH[("GitHub<br/>henildevs/deskweave")]

    You -- "decisions, priorities,<br/>hands-on tests" --> Arch
    Arch -- "plans and issues<br/>(as henildevs)" --> GH
    Arch -- "starts each task<br/>(agy CLI)" --> Agent
    Agent -- "code, tests, PR<br/>(as henildevs)" --> GH
    GH -- "every push" --> CI
    CI -- "pass or fail, budgets" --> GH
    GH -- "PR ready" --> Arch
    Arch -- "review, fixes, merge<br/>(as henilptel)" --> GH
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class GH focus
```

| Who | Does | Never does |
|---|---|---|
| Owner | Decides priorities, answers what only the owner can, tests on real devices | Pastes prompts or babysits the loop |
| Claude (Opus 5.5, in Claude Code) | Researches, decides everything technical, writes plans in [`docs/plan/`](https://github.com/henildevs/deskweave/tree/main/docs/plan), starts the agent, reviews, fixes small findings, approves and squash-merges as `henilptel` | Writes the feature code itself |
| Antigravity agent | Implements a plan exactly, writes and ports tests, gets CI green, opens the PR as `henildevs` | Makes design decisions, merges, touches `main` |
| GitHub Actions | Builds, lints, tests, measures, talks to real KDE Connect | Lets anything into `main` that fails |

GitHub does not let an account approve its own pull request, so there are two accounts. `main`
needs a PR, 1 approval, 5 green checks, an up-to-date branch and resolved conversations, and
takes squash merges only.

## Each milestone runs the same loop

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart TD
    A["Research<br/>TwinDesk and KDE Connect sources"] --> B["Write plan<br/>docs/plan/NN-*.md"]
    B --> C["Open issue"]
    C --> D{"Quota left?<br/>agy usage"}
    D -- "no" --> W["Wait for reset<br/>then resume"] --> D
    D -- "yes" --> E["Start cloud agent<br/>Helium High"]
    E --> F["Agent codes and tests<br/>draft PR"]
    F --> G{"CI green?"}
    G -- "no" --> F
    G -- "yes" --> H["Agent marks PR ready"]
    H --> I["Watcher wakes Claude"]
    I --> J["Review"]
    J --> K{"Problems?"}
    K -- "small" --> L["Claude fixes on the branch<br/>as henilptel"] --> G
    K -- "big" --> M["Claude sends the agent<br/>exact instructions"] --> F
    K -- "none" --> N["Approve and squash-merge"]
    N --> O["Lessons into the next plans"] --> A
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class N done
```

The watcher checks every 5 minutes. It wakes Claude when a PR is marked ready, resumes the same
cloud conversation when the agent's session ends early or the quota resets, and runs a general
check every 6 hours.

## CI blocks any change that fails a check

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart LR
    PR(["Pull request"]) --> L["lint<br/>format and clippy"]
    PR --> D["deny<br/>licences and advisories"]
    PR --> LX["linux<br/>tests and budgets"]
    PR --> MX["macos-intel<br/>tests and budgets"]
    PR --> IO["interop<br/>real KDE Connect desktop"]
    PR -.-> AN["android<br/>real KDE Connect app<br/>in an emulator (02c)"]
    L & D & LX & MX & IO --> OK{"all green?"}
    OK -- "yes" --> M(["can be merged"])
    OK -- "no" --> X(["blocked"])
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class AN proposed
    class M done
```

Budgets are hard limits on memory, CPU, threads and size; the numbers are on
[Architecture](Architecture#idle-means-asleep-one-thread-no-polling).

## Reviews break the code on purpose

| Review step | What it checks |
|---|---|
| Gates | all checks green, changed files match the plan, exact dependency versions |
| Read every line | security first |
| Break it on purpose | each test must catch its own bug |
| Numbers | memory, CPU, threads, size |
| Paperwork | TwinDesk tests mapped, the agent's questions answered |

In plan 02 each deliberate break failed exactly the tests meant to catch it:

| Broken on purpose | Tests that failed |
|---|---|
| TLS signature check removed | the two stolen-certificate tests |
| Certificate pinning removed | the changed-certificate test |
| Unpaired packets accepted | the unpaired-ping test |
