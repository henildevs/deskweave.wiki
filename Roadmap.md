The order of the work. The numbers are only names: they stay the same when the order changes.

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart TB
    subgraph A["1. Finish what is started"]
        direction LR
        M04["04 Mouse and keyboard"] --> M03["03 Clipboard"] --> M07["07 Files"] --> M06["06 Window"]
    end
    subgraph B["2. First release"]
        M18a["18a Mac and Linux"]
    end
    subgraph C["3 to 5. More computers, more screens"]
        direction LR
        M19["19 Windows"] --> M11["11 Screen sharing"] --> M15["15 Three or more devices"]
    end
    subgraph D["6. The rest"]
        direction LR
        M09["09 SMS and calls"] --> M10["10 Phone screen"] --> M12["12 Extended display"] --> M13["13 Sound"] --> M18b["18b More packaging"] --> M08["08 Phone extras"]
    end
    subgraph E["Only when users ask"]
        direction LR
        M14["14 Remote apps"] ~~~ M16["16 Shared folders, terminal"] ~~~ M17["17 Browser page"]
    end
    A --> B --> C --> D ~~~ E
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class M03,M04,M06,M07 wip
    class M18a focus
    class M08,M09,M10,M11,M12,M13,M15,M18b,M19 later
    class M14,M16,M17 proposed
```

Amber is in progress, the blue outline is next, a dashed outline waits until users ask for it.

## Foundations: pairing, networks, clipboard

| # | Milestone | What you get | Status | Links |
|---|---|---|---|---|
| 01 | Skeleton, control socket, CI, budgets | the background program and `deskweave status` | done | issue [#1](https://github.com/henildevs/deskweave/issues/1), PR [#2](https://github.com/henildevs/deskweave/pull/2) |
| 02 | Identity, connection, pairing | secure pairing with KDE Connect devices | done | issue [#3](https://github.com/henildevs/deskweave/issues/3), PR [#4](https://github.com/henildevs/deskweave/pull/4) |
| 02b | Every network, mDNS, downloads | finds devices on any network; downloadable builds | done | issue [#5](https://github.com/henildevs/deskweave/issues/5), PR [#6](https://github.com/henildevs/deskweave/pull/6) |
| 02c | Android app in an emulator | every PR tested against the real phone app | done | issue [#7](https://github.com/henildevs/deskweave/issues/7), PR [#8](https://github.com/henildevs/deskweave/pull/8) |
| 03 | Clipboard | copy on one device, paste on another (text) | done | issue [#9](https://github.com/henildevs/deskweave/issues/9), PR [#10](https://github.com/henildevs/deskweave/pull/10) |
| 03b | Clipboard images, payload transfers | pictures across devices; the transfer channel that files reuse | done | issue [#11](https://github.com/henildevs/deskweave/issues/11), PR [#12](https://github.com/henildevs/deskweave/pull/12) |

## 1. Finish what is started

| # | Milestone | What you get | Status |
|---|---|---|---|
| 04 | Mouse and keyboard | one mouse and keyboard across computers; replaces Deskflow | Linux and the Mac control each other; on GNOME a held window, marked text or scroll bar stays at home; there Weave asks less often for permission, and the mouse comes home when a part of the desktop crashes; tests by hand are next |
| 05 | X11 capture | X11 machines can control others | done, as part of 04 |
| 05c | A choice for each device | you decide what each computer or phone may do; you only see what fits | done |
| 06 | Window, icon, autostart | usable every day | all parts are in; tests by hand are next |
| 07 | Files | send, receive, drag across the edge | files and whole folders work, by a button or by dropping them on a device; dragging over the edge works from a Mac (tried on GitHub's Macs, by hand still to come), and a computer with Linux says what happens to the files; dragging from Linux is being built |

## 2. First release

| # | Milestone | What you get | Status |
|---|---|---|---|
| 18a | First release for Mac and Linux | installers for Linux and for both kinds of Mac, short instructions | in progress: the files for Linux and Mac and the way to a release are done; dragging files (07) comes before the first release |

There is no paid Apple account, so a Mac warns when the downloaded app is opened for the first time.

## 3 to 5. More computers, more screens

| # | Milestone | What you get | Status |
|---|---|---|---|
| 19 | Windows | the same program on Windows 11 | the [plan](https://github.com/henildevs/deskweave/blob/main/docs/plan/19-windows.md) is ready; without a window it already finds and connects with Linux; it comes out after the first release |
| 11 | Screen sharing | see and control the other computer, in your own network | later |
| 15 | Three or more devices | a whole desk of computers | later |

## 6. The rest

| # | Milestone | What you get | Status |
|---|---|---|---|
| 09 | SMS, calls, contacts | texts and calls from the computer | later |
| 10 | Phone screen, apps, camera, mic | phone on your screen, phone as webcam | later |
| 12 | Extended display | a second monitor from another device | later |
| 13 | Sound and mic | audio between computers | later |
| 18b | More packaging | what the first release shows to be missing | later |
| 08 | Notifications and small phone features | phone notifications, find my phone, media | notifications work; the rest comes last |
| 20 | Automatic updates | new versions by themselves | later, without a plan yet |

## Only when users ask

| # | Milestone | What you get |
|---|---|---|
| 14 | Remote apps in windows | the other computer's apps here |
| 16 | Shared folders, terminal | the other computer's files and shell |
| 17 | Browser page | iPhone and others without an app |

They are large, and mouse, clipboard, files and screens do not need them.

Each milestone gets a detailed plan in
[`docs/plan/`](https://github.com/henildevs/deskweave/tree/main/docs/plan) just before work starts, so it uses
the newest facts. The full list with references is
[`00-roadmap.md`](https://github.com/henildevs/deskweave/blob/main/docs/plan/00-roadmap.md).
