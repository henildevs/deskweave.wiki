Eighteen milestones in five phases. Each phase is a
[GitHub milestone](https://github.com/henildevs/deskweave/milestones), so the badges below
update by themselves as issues close.

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart TB
    subgraph F["Foundations"]
        direction LR
        M01["01 Skeleton"] --> M02["02 Pairing"] --> M02b["02b Every network"] --> M02c["02c Android test"] --> M03["03 Clipboard"]
    end
    subgraph D["Computers as one desk"]
        direction LR
        M04["04 Mouse and keyboard"] --> M05["05 X11 capture"] --> M06["06 Tray and settings"] --> M07["07 Files"] --> M08["08 Notifications"] --> M09["09 SMS and calls"]
    end
    subgraph P["Phone via ADB"]
        direction LR
        M10["10 Phone screen, apps, camera, mic"]
    end
    subgraph S["Screens and sound"]
        direction LR
        M11["11 Screen sharing"] --> M12["12 Extended display"] --> M13["13 Sound"] --> M14["14 Remote apps"]
    end
    subgraph L["Later"]
        direction LR
        M15["15 Three or more devices"] --> M16["16 Folders, terminal"] --> M17["17 iPhone web page"] --> M18["18 Release"]
    end
    F --> D --> P --> S --> L
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class M01,M02,M02b,M02c,M03,M05 done
    class M04,M06,M07,M08 wip
    class M09,M10,M11,M12,M13,M14,M15,M16,M17,M18 later
```

Green is done, amber is in progress, the blue outline is next.

## Foundations: pairing, networks, clipboard

[![Foundations](https://img.shields.io/github/milestones/progress/henildevs/deskweave/1?color=0969DA)](https://github.com/henildevs/deskweave/milestone/1)

| # | Milestone | What you get | Status | Links |
|---|---|---|---|---|
| 01 | Skeleton, control socket, CI, budgets | the background program and `deskweave status` | done | issue [#1](https://github.com/henildevs/deskweave/issues/1), PR [#2](https://github.com/henildevs/deskweave/pull/2) |
| 02 | Identity, connection, pairing | secure pairing with KDE Connect devices | done | issue [#3](https://github.com/henildevs/deskweave/issues/3), PR [#4](https://github.com/henildevs/deskweave/pull/4) |
| 02b | Every network, mDNS, downloads | finds devices on any network; downloadable builds | done | issue [#5](https://github.com/henildevs/deskweave/issues/5), PR [#6](https://github.com/henildevs/deskweave/pull/6) |
| 02c | Android app in an emulator | every PR tested against the real phone app | done | issue [#7](https://github.com/henildevs/deskweave/issues/7), PR [#8](https://github.com/henildevs/deskweave/pull/8) |
| 03 | Clipboard | copy on one device, paste on another (text) | done | issue [#9](https://github.com/henildevs/deskweave/issues/9), PR [#10](https://github.com/henildevs/deskweave/pull/10) |
| 03b | Clipboard images, payload transfers | pictures across devices; the transfer channel that files reuse | done | issue [#11](https://github.com/henildevs/deskweave/issues/11), PR [#12](https://github.com/henildevs/deskweave/pull/12) |

## Computers as one desk: input, files, phone basics

[![Computers as one desk](https://img.shields.io/github/milestones/progress/henildevs/deskweave/2?color=59636E)](https://github.com/henildevs/deskweave/milestone/2)

| # | Milestone | What you get | Status |
|---|---|---|---|
| 04 | Mouse and keyboard | one mouse and keyboard across computers; replaces Deskflow | in progress: Linux drives Linux and the Mac; the Mac driving others comes later |
| 05 | X11 capture | X11 machines can control others | done, as part of 04 |
| 05c | A choice for each device | you decide what each computer or phone may do; you only see what fits | in, with its switches in the window |
| 06 | Tray, settings window, autostart | usable every day | the window, the icon and starting by itself are in; the first test by hand is next |
| 07 | Files | send, receive, drag across the edge | in progress: sending and receiving work |
| 08 | Notifications and small phone features | phone notifications, find my phone, media | notifications work, with pop-ups on Linux; battery, ring, media, commands and touchpad are planned and come last |
| 09 | SMS, calls, contacts | texts and calls from the computer | later |

## Phone via ADB: the phone screen on your computer

[![Phone via ADB](https://img.shields.io/github/milestones/progress/henildevs/deskweave/3?color=59636E)](https://github.com/henildevs/deskweave/milestone/3)

| # | Milestone | What you get | Status |
|---|---|---|---|
| 10 | Phone screen, apps, camera, mic | phone on your screen, phone as webcam | later |

## Screens and sound between computers

[![Screens and sound](https://img.shields.io/github/milestones/progress/henildevs/deskweave/4?color=59636E)](https://github.com/henildevs/deskweave/milestone/4)

| # | Milestone | What you get | Status |
|---|---|---|---|
| 11 | Screen sharing | see and control the other computer | later |
| 12 | Extended display | a second monitor from another device | later |
| 13 | Sound and mic | audio between computers | later |
| 14 | Remote apps in windows | the other computer's apps here | later |

## Later: more devices, iPhone, release

[![Later](https://img.shields.io/github/milestones/progress/henildevs/deskweave/5?color=59636E)](https://github.com/henildevs/deskweave/milestone/5)

| # | Milestone | What you get | Status |
|---|---|---|---|
| 15 | Three or more devices | mesh | later |
| 16 | Shared folders, terminal, ReZume | | later |
| 17 | Browser page | iPhone and others without an app | later |
| 18 | Packaging and release | installers, signing | later |

Each milestone gets a detailed plan in
[`docs/plan/`](https://github.com/henildevs/deskweave/tree/main/docs/plan) and one issue just
before work starts, so it uses the newest facts. The full list with references is
[`00-roadmap.md`](https://github.com/henildevs/deskweave/blob/main/docs/plan/00-roadmap.md).
