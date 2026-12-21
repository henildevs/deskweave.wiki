# Status

*Updated by the architect after every merge.* Last update: **2026-12-21, after plan 02 merged.**

## Right now

| | |
|---|---|
| Agent is working on | **02b**: every network, network changes, mDNS, downloadable builds ([issue #5](https://github.com/henildevs/deskweave/issues/5)) |
| Model | Gemini Helium High, Antigravity cloud agent |
| Next | 02c: the real KDE Connect Android app in an emulator |
| Needs you | Nothing tonight. Before plan 04: decide on an Apple Developer ID. |

## Measured (CI, every pull request)

| | Linux | Intel Mac | Limit |
|---|---|---|---|
| Background program memory, idle | 3.9 MB | 1.5 MB | 6 MB / 8 MB |
| CPU while idle (30 s) | 0 ms | 0 ms | 20 ms |
| Threads | 1 | not checked | 1 |
| Program size | 2.2 MB | 2.1 MB | 4 MB |

## Merged so far

| PR | Milestone | Review notes |
|---|---|---|
| [#2](https://github.com/henildevs/deskweave/pull/2) | 01 Skeleton, control socket, CI, budgets | two small requested changes |
| [#4](https://github.com/henildevs/deskweave/pull/4) | 02 Identity, connection, pairing | attack tests proven by breaking the code on purpose; one cancel-safety bug fixed in review |

## Open decisions for you

| Decision | Matters at |
|---|---|
| Apple Developer ID (paid yearly): Mac permissions that survive updates, the Mac webcam feature, notarized releases | plan 04, 10, 18 |
| How you want to install it (GitHub releases only, or also `.deb` / Homebrew) | plan 18 |
| Final name and icon ("Deskweave" is a working name) | before any public release |
