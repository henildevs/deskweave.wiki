<!-- After each merge, change three things: the "Last updated" line, the "Right now" table, and
     one new row at the top of "Merged so far". Put the next plan's issue in its GitHub milestone
     so the badges move by themselves. Milestone statuses live only on the Roadmap page. -->

Last updated 2026-12-22, after plan 02b merged.

[![CI on main](https://img.shields.io/github/actions/workflow/status/henildevs/deskweave/ci.yml?branch=main&label=CI%20on%20main)](https://github.com/henildevs/deskweave/actions/workflows/ci.yml)
[![Foundations](https://img.shields.io/github/milestones/progress-percent/henildevs/deskweave/1?color=0969DA)](https://github.com/henildevs/deskweave/milestone/1)
[![Open issues](https://img.shields.io/github/issues/henildevs/deskweave?color=59636E)](https://github.com/henildevs/deskweave/issues)
[![Open pull requests](https://img.shields.io/github/issues-pr/henildevs/deskweave?color=59636E)](https://github.com/henildevs/deskweave/pulls)
[![Last commit](https://img.shields.io/github/last-commit/henildevs/deskweave/main?color=59636E)](https://github.com/henildevs/deskweave/commits/main)

## Right now: 02c, the real Android app in CI

| | Details |
|---|---|
| Building | 02c: CI runs the real KDE Connect Android app in an emulator. Issue [#7](https://github.com/henildevs/deskweave/issues/7) |
| Who | Antigravity cloud agent with Gemini Helium High; Claude reviews |
| Next | 03: clipboard |
| Due now | [Checkpoint 1](Testing-checkpoints): pairing over real Wi-Fi, with the 02b builds |
| Open decisions | Apple Developer ID, before 04: Mac permissions that survive updates, the Mac webcam, notarized releases. Install options, by 18: GitHub releases only, or also `.deb` and Homebrew. Final name and icon, before any public release: "Deskweave" is a working name. |

## Merged so far

| PR | Milestone | Review notes |
|---|---|---|
| [#6](https://github.com/henildevs/deskweave/pull/6) | 02b Every network, mDNS, downloadable builds | CI got faster: interop about 65 s (was 126 s), macos-intel about 205 s (was 249 s) |
| [#4](https://github.com/henildevs/deskweave/pull/4) | 02 Identity, connection, pairing | attack tests proven by breaking the code on purpose; one cancel-safety bug fixed in review |
| [#2](https://github.com/henildevs/deskweave/pull/2) | 01 Skeleton, control socket, CI, budgets | two small requested changes |

Every milestone: [Roadmap](Roadmap). Measured memory, CPU and size:
[Architecture](Architecture#idle-means-asleep-one-thread-no-polling).
