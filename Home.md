<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/hero-dark.svg"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/hero-light.svg" width="100%" alt="Deskweave. All your devices. One desk. Line drawings of a Linux laptop, a Mac monitor and an Android phone, woven together by one blue thread, with a pointer moving from the laptop screen to the monitor."></picture>

[![CI](https://img.shields.io/github/actions/workflow/status/henildevs/deskweave/ci.yml?branch=main&label=CI)](https://github.com/henildevs/deskweave/actions/workflows/ci.yml)
[![Foundations milestone](https://img.shields.io/github/milestones/progress/henildevs/deskweave/1?color=0969DA)](https://github.com/henildevs/deskweave/milestone/1)

Deskweave is one small Rust app that makes your computers and your Android phone work as one
desk. It is not ready to use yet: pairing works, and the rest is being built.

## What it will do

| | Feature | What you get |
|---|---|---|
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/feature-pointer-dark.svg"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/feature-pointer-light.svg" width="24" alt=""></picture> | One mouse and keyboard | Move the pointer off one screen and keep going on the next computer. |
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/feature-clipboard-dark.svg"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/feature-clipboard-light.svg" width="24" alt=""></picture> | One clipboard | Copy on one device, paste on another. Text and pictures. |
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/feature-files-dark.svg"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/feature-files-light.svg" width="24" alt=""></picture> | Files | Drag a file across the screen edge, or send it to your phone. |
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/feature-phone-dark.svg"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/feature-phone-light.svg" width="24" alt=""></picture> | Your phone on your computer | Notifications, texts, calls, and the phone's own screen. |
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/feature-screens-dark.svg"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/feature-screens-light.svg" width="24" alt=""></picture> | More screens | Use another device as a second monitor, or see and control it. |
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/feature-sound-dark.svg"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/feature-sound-light.svg" width="24" alt=""></picture> | Sound | Play audio or use a microphone across devices. |

## Runs on Linux, Intel Macs and Android

| | Platform | Details |
|---|---|---|
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/platform-linux-dark.svg"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/platform-linux-light.svg" width="24" alt="Linux"></picture> | Linux | X11 and Wayland |
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/platform-macos-dark.svg"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/platform-macos-light.svg" width="24" alt="macOS"></picture> | macOS 13 or newer | Intel Macs |
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/platform-android-dark.svg"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/platform-android-light.svg" width="24" alt="Android"></picture> | Android | including LineageOS |
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/platform-fdroid-dark.svg"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/platform-fdroid-light.svg" width="24" alt="F-Droid"></picture> | KDE Connect app | the phone side; free from F-Droid, no Google services, nothing else to install |

## Uses about 4 MB of memory while idle

```mermaid
%%{init: {"theme": "base", "xyChart": {"width": 760, "height": 240}, "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
xychart-beta horizontal
    x-axis ["TwinDesk (Electron)", "Deskweave on Linux", "Deskweave on Mac"]
    y-axis "Memory while idle, MB" 0 --> 160
    bar [150, 4.1, 1.7]
```

While idle it uses one thread and almost no CPU: 0 ms per 30 s on Linux, 10 ms on a Mac. The
background program is about 2.5 MB on disk. CI measures every change and rejects one that makes it heavier. The TwinDesk figure is
from its own README.

## No account and no cloud

Devices talk directly over your own network, encrypted. A device joins only after you pair it
and both screens show the same 8-character code.

## Follow the work

See [Status](Status) for this week and [Roadmap](Roadmap) for every milestone. How it works
inside: [Architecture](Architecture). How it gets made: [Workflow](Workflow).
