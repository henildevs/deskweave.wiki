<h1 align="center">Deskweave</h1>

<p align="center"><b>All your devices. One desk.</b><br/>
Your computers and your phone working together, in one tiny app.</p>

```mermaid
flowchart LR
    L["Linux laptop"]
    M["Mac"]
    P["Android phone"]
    L <-->|"one mouse and keyboard<br/>shared clipboard<br/>drag files across"| M
    M <-->|"notifications, texts, calls<br/>phone screen on your Mac"| P
    P <-->|"same on Linux"| L
    style L fill:#1240e0,color:#fff,stroke:#1240e0
    style M fill:#1240e0,color:#fff,stroke:#1240e0
    style P fill:#1240e0,color:#fff,stroke:#1240e0
```

## What it does

| | |
|---|---|
| **One mouse and keyboard** | Push the pointer off the edge of one screen and keep going on the next computer. |
| **One clipboard** | Copy on one device, paste on another. Text and pictures. |
| **Files** | Drag a file across the screen edge, or send it to your phone. |
| **Your phone, on your computer** | Notifications, texts, calls, photos, and the phone's own screen. |
| **More screens** | Use another device as a second monitor, or see and control it. |
| **Sound** | Play audio or use a microphone across devices. |

## Featherweight

```mermaid
%%{init: {"xyChart": {"height": 280}, "themeVariables": {"xyChart": {"plotColorPalette": "#1240e0"}}}}%%
xychart-beta
    title "Memory used while idle (MB)"
    x-axis ["TwinDesk (Electron)", "Deskweave on Linux", "Deskweave on Mac"]
    y-axis "MB" 0 --> 160
    bar [150, 3.9, 1.5]
```

A background program that sleeps when nothing happens: **0 ms of CPU while idle, one thread,
2 MB to download.** Extra parts load only while you use them. Every change is measured, and one
that makes it heavier is rejected automatically.

## Works with

| Linux | Mac | Android |
|---|---|---|
| X11 and Wayland | macOS 13 or newer, Intel | including LineageOS, no Google services needed |

Phones use the free **KDE Connect** app from F-Droid. Nothing extra to install on the phone.

## Private by design

No account. No cloud. Devices talk directly over your own network, encrypted, and only after
you pair them by comparing the same 8-character code on both screens.

## Where it is

```mermaid
flowchart LR
    A["Pairing<br/>done"] --> B["Networks<br/>being built"] --> C["Clipboard"] --> D["Mouse and keyboard"] --> E["Files, phone,<br/>screens, sound"] --> F["Release"]
    style A fill:#2e7d32,color:#fff,stroke:#2e7d32
    style B fill:#f9a825,color:#000,stroke:#f9a825
```

Not ready to use yet. See the [Roadmap](Roadmap) and [Status](Status).

---

[How it is built](Workflow) · [Roadmap](Roadmap) · [Status](Status) · [Testing](Testing-checkpoints) · [Source code](https://github.com/henildevs/deskweave)

Open source under GPL-3.0. Inspired by [TwinDesk](https://github.com/InukaAsith/TwinDesk).
