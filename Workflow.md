<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/made-dark.svg"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/made-light.svg" width="100%" alt="How it is made"></picture>

Claude plans, writes and reviews the code, with a separate agent for each job. Every change is checked by machines. A person decides what matters, and tries it on real devices.

## Nobody checks their own work

Who wrote it does not review it.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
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
    classDef done fill:#4f6b3f,stroke:#4f6b3f,color:#FFFFFF
    classDef wip fill:#a8432b,stroke:#a8432b,color:#FFFFFF
    classDef focus stroke:#cf6547,stroke-width:2px
    classDef later color:#5d7487
    classDef proposed color:#5d7487,stroke:#5d7487,stroke-dasharray:4 3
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

</details>

## Every change takes the same path

Plan, code, review and checks, merge, and a try by hand.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
flowchart TB
    A["Plan, and its review"] --> B["Code and tests"]
    B --> C["Independent review"] & D["CI checks"]
    C & D --> E("Any problem?")
    E -- "yes" --> F["Fix everything in one round,<br/>with a test for each.<br/>The finder checks it"] --> E
    E -- "no" --> G["Merge"] --> H["Hands-on test by the owner"]
    classDef done fill:#4f6b3f,stroke:#4f6b3f,color:#FFFFFF
    classDef wip fill:#a8432b,stroke:#a8432b,color:#FFFFFF
    classDef focus stroke:#cf6547,stroke-width:2px
    classDef later color:#5d7487
    classDef proposed color:#5d7487,stroke:#5d7487,stroke-dasharray:4 3
    class G done
    class H focus
```

Each pull request has a short review page for people: what is new, what was found, what it costs.
It is on the pull request under *Artifacts*.

Before the merge one more look: is there a commit that no reviewer has seen? Then it is read first.

</details>

## First the plan

A mistake in a plan is cheap. One in the code is not.

<details><summary>Show the details</summary><br>

| Step | What it is for |
|---|---|
| The big decisions are in one place, [`docs/architecture.md`](https://github.com/henildevs/deskweave/blob/main/docs/architecture.md) | each plan has to fit them |
| What is doubtful is tried first, with a small program on a real system | a plan stands on what was measured, not on a guess |
| The plan says what it may cost, what can go wrong and what nobody knows yet | surprises show early |
| It is cut into parts that work alone, about 700 lines at most | a small change is read more carefully |
| Somebody who did not write it looks for what is missing | a mistake in a plan is cheap, one in the code is not |

</details>

## Several things at once

Up to three changes are written side by side, and go in one after the other.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
flowchart LR
    subgraph W["At the same time"]
        direction TB
        L1["Coding: feature A"]
        L2["Coding: repair B"]
        L3["Planning: feature C"]
        L4["Reviews of D"]
    end
    W --> Q["One line to the main branch:<br/>the next change goes up<br/>as soon as the one before is in"] --> M["Main branch,<br/>checked again after each merge"]
    classDef done fill:#4f6b3f,stroke:#4f6b3f,color:#FFFFFF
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

</details>

## More risk, more eyes

What touches the network, your files or your keyboard gets four reviewers.

<details><summary>Show the details</summary><br>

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

</details>

## Machines say no

A change that breaks a test, or makes Weave too large or too hungry, does not get in.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
flowchart TB
    PR(["Pull request"]) --> P["plan<br/>what changed?"]
    P --> A["lint, licences,<br/>every feature alone"]
    P --> B["tests<br/>Linux, Intel Mac, Windows"]
    P --> C["size, memory, CPU<br/>Linux, Intel Mac, Windows"]
    P --> D["real programs<br/>KDE Connect on desktop and Android,<br/>a GNOME desktop"]
    A & B & C & D --> OK{"all green?"}
    OK -- "yes" --> M(["can be merged"])
    OK -- "no" --> X(["blocked"])
    classDef done fill:#4f6b3f,stroke:#4f6b3f,color:#FFFFFF
    classDef wip fill:#a8432b,stroke:#a8432b,color:#FFFFFF
    classDef focus stroke:#cf6547,stroke-width:2px
    classDef later color:#5d7487
    classDef proposed color:#5d7487,stroke:#5d7487,stroke-dasharray:4 3
    class M done
```

Pull requests try GNOME 46, sway 1.9 and the newest KDE. Before each release, also the newest GNOME and sway, and a Mac that locks.

The checks run side by side. One that already passed with exactly the same files is not repeated, also not
after the merge. The full run repeats everything and adds Apple silicon. It is started by hand, and a release
is only built from a commit that passed it. The limits are on
[Architecture](Architecture#asleep-means-asleep).

</details>

## From here to you

How a release is made.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
flowchart TB
    A["Full run on one commit of main,<br/>with Apple silicon"] --> B["The files for Linux, Mac and Windows<br/>are built again from that commit"]
    B --> C["Each one is installed, started<br/>and removed on clean systems"]
    C --> D["A draft that nobody else sees:<br/>commit, checksums and origin are compared"]
    D --> E["Published"]
    classDef done fill:#4f6b3f,stroke:#4f6b3f,color:#FFFFFF
    class E done
```

What is published cannot be changed any more. A mistake is repaired by a new version. Early versions say so in their text.

</details>

## What this does not catch

Authors and reviewers are all Claude, and they can miss the same thing. We know of no other person who has read the code yet.

<details><summary>Show the details</summary><br>

- **Authors and reviewers are all Claude.** Each starts fresh, but they can miss the same thing. We know of no other person who has read the
  code yet.
- **Machines are not hands.** A real mouse, a trackpad, two screens or a strange network are tried by the owner, and that has
  only begun.
- **Each review sees one change.** The architecture as a whole gets its own review before screen sharing is built.
- **Some changes were larger than they should be.**

</details>

## Tried by hand

Machines cannot show how it feels on a real desk. These devices cover what people have.

<details><summary>Show the devices</summary><br>

| Device | Why it matters |
|---|---|
| A Linux laptop | main development platform |
| An Intel Mac | the Mac target |
| A LineageOS phone | the main phone target: KDE Connect from F-Droid, no Google services |
| A Samsung phone | Samsung's One UI, including older Android versions |
| A phone with a strict vendor Android, for example vivo OriginOS | aggressive background-app killing |

</details>

The rules for a review: [review.md](https://github.com/henildevs/deskweave/blob/main/docs/review.md)
