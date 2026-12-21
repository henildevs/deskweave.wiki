<!-- After each merge, change three things: the "Last updated" line, the "Right now" table, and
     one new row at the top of "Merged so far". Put the next plan's issue in its GitHub milestone
     so the badges move by themselves. Milestone statuses live only on the Roadmap page. -->

Last updated 2026-12-22, after plan 03b merged: the Foundations phase is done.

[![CI on main](https://img.shields.io/github/actions/workflow/status/henildevs/deskweave/ci.yml?branch=main&label=CI%20on%20main)](https://github.com/henildevs/deskweave/actions/workflows/ci.yml)
[![Foundations](https://img.shields.io/github/milestones/progress-percent/henildevs/deskweave/1?color=0969DA)](https://github.com/henildevs/deskweave/milestone/1)
[![Open issues](https://img.shields.io/github/issues/henildevs/deskweave?color=59636E)](https://github.com/henildevs/deskweave/issues)
[![Open pull requests](https://img.shields.io/github/issues-pr/henildevs/deskweave?color=59636E)](https://github.com/henildevs/deskweave/pulls)
[![Last commit](https://img.shields.io/github/last-commit/henildevs/deskweave/main?color=59636E)](https://github.com/henildevs/deskweave/commits/main)

## Right now: 04a, mouse and keyboard (receiving side)

| | Details |
|---|---|
| Building | 04a: another computer's mouse and keyboard drive this one, over the fast input lane. Issue [#13](https://github.com/henildevs/deskweave/issues/13); starts when the agent's quota resets |
| Who | Antigravity cloud agent with Gemini Helium High; Claude reviews |
| Next | 04b: capturing on Linux (screen edges, X11, Wayland); 04c: the Mac |
| Due now | [Checkpoint 1](Testing-checkpoints): pairing over real Wi-Fi, with the 02b builds |
| Open decisions | Apple Developer ID, before 04: Mac permissions that survive updates, the Mac webcam, notarized releases. Install options, by 18: GitHub releases only, or also `.deb` and Homebrew. Final name and icon, before any public release: "Deskweave" is a working name. |

## Merged so far

| PR | Milestone | Review notes |
|---|---|---|
| [#12](https://github.com/henildevs/deskweave/pull/12) | 03b Clipboard images, payload transfers | pictures both ways with real KDE Connect over a certificate-pinned channel; review found an untested pin check and a macOS clipboard race, both fixed |
| [#10](https://github.com/henildevs/deskweave/pull/10) | 03 Clipboard, text | works on X11, Wayland, GNOME (through XWayland) and Intel macOS, and with real KDE Connect; still one thread; tests proven by breaking the code on purpose |
| [#8](https://github.com/henildevs/deskweave/pull/8) | 02c Android app in an emulator | the real KDE Connect app pairs, pings, reconnects and unpairs on every PR; passed three runs in a row |
| [#6](https://github.com/henildevs/deskweave/pull/6) | 02b Every network, mDNS, downloadable builds | CI got faster: interop about 65 s (was 126 s), macos-intel about 205 s (was 249 s) |
| [#4](https://github.com/henildevs/deskweave/pull/4) | 02 Identity, connection, pairing | attack tests proven by breaking the code on purpose; one cancel-safety bug fixed in review |
| [#2](https://github.com/henildevs/deskweave/pull/2) | 01 Skeleton, control socket, CI, budgets | two small requested changes |

Every milestone: [Roadmap](Roadmap). Measured memory, CPU and size:
[Architecture](Architecture#idle-means-asleep-one-thread-no-polling).
