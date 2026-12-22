CI tests everything it can on every pull request. Three hands-on checkpoints cover what only
real devices can show.

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart LR
    C1["Checkpoint 1, now<br/>pairing and clipboard<br/>about 20 minutes"] --> C2["Checkpoint 2, after 04b<br/>mouse and keyboard across<br/>the screen edge"] --> C3["Checkpoint 3, after 07 and 08<br/>files and notifications"]
    C3 --> C4["Later<br/>phone screen (10), screens (11, 12), sound (13)"]
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class C1 focus
    class C2,C3,C4 later
```

## Checkpoint 1: pairing and the clipboard on real devices

One computer and one phone are enough to start. All devices must be in the same network.

Steps to tick off, downloads, and a place for problems:
**[Hands-on test 1](https://github.com/henildevs/deskweave/issues/21)**.

## Five kinds of device cover the platforms

| Device | Why it matters |
|---|---|
| A Linux laptop | main development platform |
| An Intel Mac | the Mac target; Mac builds come from CI downloads |
| A LineageOS phone | the main phone target: KDE Connect from F-Droid, no Google services |
| A Samsung phone | Samsung's One UI, including older Android versions |
| A phone with a strict vendor Android, for example vivo OriginOS | aggressive background-app killing |

## Phones need these settings for KDE Connect

| Phone | Settings |
|---|---|
| All | Allow notifications. On Android 13 and newer, if notification access is greyed out: App info, then the ⋮ menu, then *Allow restricted settings*. |
| Samsung (One UI) | Battery, then Background usage limits, then *Never sleeping apps*: add KDE Connect. |
| Strict vendor Androids, for example vivo (OriginOS) | Allow *Autostart* and *background activity*. Battery: *No restrictions* for KDE Connect. |
