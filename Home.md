# Deskweave

**Your computers and your phone, working as one desk, in one light Rust app.**

One mouse and keyboard across computers, a shared clipboard, files, screens, sound and
notifications, plus Android phones (LineageOS included, no Google services needed) through the
stock KDE Connect app.

```mermaid
flowchart LR
    L["Linux laptop<br/>X11 or Wayland"] <-->|"mouse, keyboard,<br/>clipboard, files, screen"| M["Intel Mac<br/>macOS 13+"]
    L <-->|"notifications, SMS, calls,<br/>files, phone screen"| P["Android / LineageOS<br/>KDE Connect app"]
    M <-->|"same"| P
```

## Why it exists

| | TwinDesk (the reference) | Deskweave |
|---|---|---|
| Built with | Electron (a bundled browser) | Rust, one tiny background program |
| Idle memory | about 150 MB | **3.9 MB** on Linux, **1.5 MB** on an Intel Mac (measured) |
| Phone side | its own Android app | the stock KDE Connect app from F-Droid |
| Licence | GPL-3.0 | GPL-3.0-only |

TwinDesk defines **what** Deskweave must do and how it is tested; Deskweave is a new
implementation, not a fork.

## Pages

- [Workflow](Workflow): how it gets built, in diagrams
- [Roadmap](Roadmap): every milestone and where we are
- [Status](Status): what is happening right now, and the measured numbers
- [Testing checkpoints](Testing-checkpoints): when and how to test on real machines and phones

The contracts that the coding agent and CI follow live in the repository, next to the code:
[`AGENTS.md`](https://github.com/henildevs/deskweave/blob/main/AGENTS.md),
[`docs/architecture.md`](https://github.com/henildevs/deskweave/blob/main/docs/architecture.md),
[`docs/plan/`](https://github.com/henildevs/deskweave/tree/main/docs/plan).
