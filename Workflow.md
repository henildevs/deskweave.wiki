Claude plans, writes and reviews the code, with separate agents for each job. CI checks every
change. The owner decides what matters and tests on real devices.

## Nobody reviews their own work

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart TB
    You(["Owner"])
    Arch(["Architect<br/>Claude"])
    Dev(["Coding agents<br/>up to three at a time"])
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
| Owner | Decides priorities, answers what only the owner can, tests on real devices. What the owner finds comes first |
| Architect | Writes the plans in [`docs/plan/`](https://github.com/henildevs/deskweave/tree/main/docs/plan), writes or hands out the code, fixes what reviews find, signs off |
| Coding agents | Each implements one plan in its own copy of the code. Up to three work at once, on different files |
| Review agents | Start fresh: they get the plan and the changes, not the author's reasoning |
| GitHub Actions | Builds, tests, measures, and talks to the real KDE Connect programs |

Code comes from the account `henildevs`. Review fixes, approval and the merge come from `henilptel`,
because GitHub does not let an account approve its own pull request.

## Every change takes the same path

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart TB
    A["Plan, and its review"] --> B["Code and tests"]
    B --> C["Independent review"] & D["CI checks"]
    C & D --> E("Any problem?")
    E -- "yes" --> F["Fix everything in one round,<br/>with a test for each.<br/>The finder checks it"] --> E
    E -- "no" --> G["Merge"] --> H["Hands-on test by the owner"]
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class G done
    class H focus
```

Each pull request has a short review page for people: what is new, what was found, what it costs.
It is on the pull request under *Artifacts*.

Before the merge one more look: is there a commit that no reviewer has seen? Then it is read first.

## A plan has to hold before there is code

| Step | What it is for |
|---|---|
| The big decisions are in one place, [`docs/architecture.md`](https://github.com/henildevs/deskweave/blob/main/docs/architecture.md) | each plan has to fit them |
| What is doubtful is tried first, with a small program on a real system | a plan stands on what was measured, not on a guess |
| The plan says what it may cost, what can go wrong and what nobody knows yet | surprises show early |
| It is cut into parts that work alone, about 700 lines at most | a small change is read more carefully |
| Somebody who did not write it looks for what is missing | a mistake in a plan is cheap, one in the code is not |

## Several changes grow at once

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart LR
    subgraph W["At the same time"]
        direction TB
        L1["Coding: feature A"]
        L2["Coding: repair B"]
        L3["Planning: feature C"]
        L4["Reviews of D"]
    end
    W --> Q["One line to the main branch:<br/>the next change goes up<br/>as soon as the one before is in"] --> M["Main branch,<br/>checked again after each merge"]
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    class M done
```

What saves time, without leaving anything out:

| Habit | Why it helps |
|---|---|
| All checks that a Linux computer can do run here first, with one command | most mistakes are found in about three minutes, before GitHub is asked |
| Reviewers and CI work side by side | nobody waits for the other |
| All findings are fixed in one round, with one upload | each upload starts the checks again |
| A change that needs another one is built on top of it | it does not wait for the merge |
| A reviewed change merges by itself when every check is green | no waiting for somebody to look |
| After a merge, only what has not passed yet runs again | the Macs are free for the next change |
| Tests that fail by chance are repaired like any other mistake | a red check should mean a real mistake |
| Trial runs happen in a fork | they do not take the machines away from the checks here |
| Builds while coding use a newer, faster compiler. CI and releases use the stable one | what people get is built only with the stable one |

**Where it still waits:** at most five Macs of GitHub work for this project at a time, and the ones with Apple
silicon often come late. On 23 December, 6 of the last 29 pull request runs that ran to their end
failed: some found real mistakes, some failed by chance. How long a step takes is measured on [Progress](Progress).

## The risk decides how many reviewers look at it

| The change touches | Reviewers |
|---|---|
| network, pairing, clipboard, input, files, permissions, or a new feature | all four |
| other program code | correctness, tests |
| a dependency, thread, timer or buffer | lightness, security |
| CI and build scripts | tests, security |
| the rules themselves | security |
| only tests | tests |
| only a plan | one, before any code |
| other text | none |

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
    P --> B["tests<br/>Linux, Intel Mac, Windows"]
    P --> C["size, memory, CPU<br/>Linux, Intel Mac, Windows"]
    P --> D["real programs<br/>KDE Connect on desktop and Android,<br/>a GNOME desktop"]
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

The checks run side by side. One that already passed with exactly the same files is not repeated, also not
after the merge. The full run repeats everything and adds Apple silicon. It is started by hand, and a release
is only built from a commit that passed it. The limits are on
[Architecture](Architecture#idle-means-asleep-one-thread-no-polling).

## From the main branch to a release

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart TB
    A["Full run on one commit of main,<br/>with Apple silicon"] --> B["The files for Linux and Mac<br/>are built again from that commit"]
    B --> C["Each one is installed, started<br/>and removed on clean systems"]
    C --> D["A draft that nobody else sees:<br/>commit, checksums and origin are compared"]
    D --> E["Published"]
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    class E done
```

What is published cannot be changed any more. A mistake is repaired by a new version. Early versions say so in their text.

## What this does not catch

- **Authors and reviewers are all Claude.** Each starts fresh, but they can miss the same thing. We know of no other person who has read the
  code yet.
- **Machines are not hands.** A real mouse, a trackpad, two screens or a strange network are tried by the owner, and that has
  only begun.
- **Each review sees one change.** The architecture as a whole gets its own review before screen sharing is built.
- **Some changes were larger than they should be.**
