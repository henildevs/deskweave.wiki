# Roadmap

```mermaid
flowchart TB
    subgraph F["Foundations"]
        direction LR
        M01["01 Skeleton (done)"] --> M02["02 Pairing (done)"] --> M02b["02b Networks (in progress)"] --> M02c["02c Android test (next)"] --> M03["03 Clipboard (later)"]
    end
    subgraph D["Computers as one desk"]
        direction LR
        M04["04 Mouse + keyboard"] --> M05["05 X11 capture"] --> M06["06 Tray + settings"] --> M07["07 Files"] --> M08["08 Notifications"] --> M09["09 SMS + calls"]
    end
    subgraph P["Phone via ADB"]
        direction LR
        M10["10 Phone screen, apps, camera, mic"]
    end
    subgraph S["Screens + sound"]
        direction LR
        M11["11 Screen share"] --> M12["12 Extended display"] --> M13["13 Sound"] --> M14["14 Remote apps"]
    end
    subgraph L["Later"]
        direction LR
        M15["15 3+ devices"] --> M16["16 Folders, terminal"] --> M17["17 iPhone web page"] --> M18["18 Release"]
    end
    F --> D --> P --> S --> L
```

| # | Milestone | What you get | Status |
|---|---|---|---|
| 01 | Skeleton, control socket, CI, budgets | the background program and `deskweave status` | done (PR #2) |
| 02 | Identity, connection, pairing | secure pairing with KDE Connect devices | done (PR #4) |
| 02b | Every network, mDNS, downloads | finds devices on any network; downloadable builds | in progress (issue #5) |
| 02c | Android app in an emulator | every PR tested against the real phone app | next |
| 03 | Clipboard | copy on one device, paste on another | later |
| 04 | Mouse and keyboard | **replaces Deskflow** | later |
| 05 | X11 capture | X11 machines can control others | later |
| 06 | Tray, settings window, autostart | usable every day | later |
| 07 | Files | send, receive, drag across the edge | later |
| 08 | Notifications and small phone features | phone notifications, find my phone, media | later |
| 09 | SMS, calls, contacts | texts and calls from the computer | later |
| 10 | Phone screen, apps, camera, mic | phone on your screen, phone as webcam | later |
| 11 | Screen sharing | see and control the other computer | later |
| 12 | Extended display | a second monitor from another device | later |
| 13 | Sound and mic | audio between computers | later |
| 14 | Remote apps in windows | the other computer's apps here | later |
| 15 | Three or more devices | mesh | later |
| 16 | Shared folders, terminal, ReZume | | later |
| 17 | Browser page | iPhone and others without an app | later |
| 18 | Packaging and release | installers, signing | later |

Each milestone gets a detailed plan in
[`docs/plan/`](https://github.com/henildevs/deskweave/tree/main/docs/plan) just before work
starts, so its details use the newest facts.
