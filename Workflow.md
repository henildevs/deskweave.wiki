Claude plans, writes and reviews the code, with separate agents for each job. CI checks every
change. The owner decides what matters and tests on real devices.

## Nobody reviews their own work

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart TB
    You(["Owner"])
    Arch(["Architect<br/>Claude"])
    Dev(["Coding agents<br/>one or two at a time"])
    Rev(["Review agents<br/>one to four"])
    GH[("GitHub<br/>henildevs/deskweave")]
    CI(["GitHub Actions<br/>CI checks"])

    You -- "decisions,<br/>hands-on tests" --> Arch
    Arch -- "reviewed plan" --> Dev
    Dev -- "code and tests" --> GH
    GH -- "every push" --> CI
    GH -- "the changes only" --> Rev
    Rev -- "findings" --> Arch
    Arch -- "fixes, approval,<br/>merge" --> GH
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class GH focus
```

| Who | Does |
|---|---|
| Owner | Decides priorities, answers what only the owner can, tests on real devices |
| Architect | Writes the plans in [`docs/plan/`](https://github.com/henildevs/deskweave/tree/main/docs/plan), writes or hands out the code, fixes what reviews find, signs off |
| Coding agents | Each implements one plan in its own copy of the code, so that two features can grow at once |
| Review agents | Start fresh: they get the plan and the changes, not the author's reasoning |
| GitHub Actions | Builds, tests, measures, and talks to the real KDE Connect programs |

Code comes from the account `henildevs`. Review fixes, approval and the merge come from `henilptel`,
because GitHub does not let an account approve its own pull request.

## Every change takes the same path

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart TB
    A["Plan"] --> B["Plan review"] --> C["Code and tests"] --> D["Independent<br/>review"]
    D --> E{"Findings?"}
    E -- "yes" --> F["Fix, with a test.<br/>The finder checks it"] --> E
    E -- "no" --> G{"CI green?"}
    G -- "no" --> F
    G -- "yes" --> H["Merge"] --> I["Hands-on test<br/>by the owner"]
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class H done
    class I focus
```

Each pull request has a short review page for people: what is new, what was found, what it costs.
It is on the pull request under *Artifacts*.

## The risk decides how many reviewers look at it

| The change touches | Reviewers |
|---|---|
| network, pairing, clipboard, input, files, permissions, or a new feature | all four |
| other program code | correctness, tests |
| a dependency, thread, timer or buffer | lightness, security |
| CI and build scripts | tests, security |
| only text | none |

| Reviewer | Asks |
|---|---|
| Correctness | Does it do what the plan says, also when something fails? |
| Security | What can a dishonest device or program do with it? |
| Tests | Break the code on purpose: does a test notice? |
| Lightness | Does it need this much code, memory and disk? |

The complete rules are in [`docs/review.md`](https://github.com/henildevs/deskweave/blob/main/docs/review.md).

## CI blocks any change that fails a check

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart TB
    PR(["Pull request"]) --> P["plan<br/>what changed?"]
    P --> A["lint, licences,<br/>every feature alone"]
    P --> B["tests<br/>Linux and Intel Mac"]
    P --> C["size, memory, CPU<br/>Linux and Intel Mac"]
    P --> D["real KDE Connect<br/>desktop and Android app"]
    A & B & C & D --> OK{"all green?"}
    OK -- "yes" --> M(["can be merged"])
    OK -- "no" --> X(["blocked"])
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class M done
```

The checks run side by side. One that already passed with exactly the same files is not repeated.
Apple Silicon is tested after each merge. The limits are on
[Architecture](Architecture#idle-means-asleep-one-thread-no-polling).
