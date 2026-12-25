<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/works-dark.svg"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/works-light.svg" width="100%" alt="How it works"></picture>

- **Direct.** Your devices talk to each other in your own network. No account, no server.
- **Private.** What your devices send each other is encrypted, and only those that you connected may do anything.
- **Light.** One small program waits, and sleeps until something happens. It needs about 7 MB of memory on Linux, 4 MB on a Mac and 13 MB on Windows; [TwinDesk](https://github.com/InukaAsith/TwinDesk) names 150 MB in its README. [The numbers](Progress)

In the drawings, a dashed edge means: planned, not built yet. An orange edge shows what the drawing is about.

## All devices speak one language

It is the protocol of KDE Connect. So your phone needs no app of ours.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
flowchart TB
    LX["Linux computer<br/>deskweaved"]
    MAC["Mac or Windows computer<br/>deskweaved"]
    PH["Android phone<br/>KDE Connect app"]
    LX <==>|"KDE Connect 8 over TLS<br/>TCP 1716-1764<br/>plus deskweave.* packets"| MAC
    LX <==>|"fast input lane<br/>UDP, AES-256-GCM<br/>keys from the TLS exporter"| MAC
    LX <==>|"KDE Connect 8 over TLS<br/>TCP 1716-1764"| PH
    MAC <==>|"KDE Connect 8 over TLS<br/>TCP 1716-1764"| PH
    LX <==>|"files and pictures<br/>TCP 1739-1764"| PH
    LX -.->|"ADB and scrcpy-server (10)"| PH
    DISC[["Discovery on the local network<br/>UDP 1716 broadcast<br/>mDNS _kdeconnect._udp, port 5353"]]
    PH ~~~ DISC
    classDef done fill:#4f6b3f,stroke:#4f6b3f,color:#FFFFFF
    classDef wip fill:#a8432b,stroke:#a8432b,color:#FFFFFF
    classDef focus stroke:#cf6547,stroke-width:2px
    classDef later color:#5d7487
    classDef proposed color:#5d7487,stroke:#5d7487,stroke-dasharray:4 3
    class LX,MAC focus
```

The phone runs the unchanged KDE Connect app. Computers add their own `deskweave.*` packets,
which other KDE Connect clients ignore. Dotted arrows are proposed. All computers are connected
in the same way, also two of the same kind; the diagram draws it once.

</details>

## A small part stays on

The window is a program of its own, and runs only while you look at it.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
flowchart TB
    subgraph PC["One computer, one user"]
        CLI["deskweave<br/>command line"]
        SOCK[["control socket ctl.sock<br/>newline JSON<br/>folder 0700, socket 0600"]]
        DW["deskweaved<br/>always on, one thread"]
        UI["deskweave-ui<br/>Slint, only while open (06)"]
        MD["deskweave-media<br/>only during a session (10-13)"]
        CLI <--> SOCK
        UI <--> SOCK
        MD <-.-> SOCK
        SOCK <--> DW
        DW -.->|"session keys only"| MD
    end
    NET(["other devices"])
    DW <==> NET
    MD -.-> NET
    classDef done fill:#4f6b3f,stroke:#4f6b3f,color:#FFFFFF
    classDef wip fill:#a8432b,stroke:#a8432b,color:#FFFFFF
    classDef focus stroke:#cf6547,stroke-width:2px
    classDef later color:#5d7487
    classDef proposed color:#5d7487,stroke:#5d7487,stroke-dasharray:4 3
    class DW focus
    class MD proposed
```

Slint, wgpu, codecs and WebRTC are never linked into `deskweaved`. On Windows the control socket is a named pipe that only
you can open, and the icon, the clipboard and the mouse have threads of their own.

</details>

## Inside the small part

It finds devices, connects them, and lets only the allowed ones through to the features.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
flowchart TB
    subgraph FIND["find devices"]
        direction LR
        NW["netwatch<br/>OS network events"] --> NETIF["netif<br/>adapters, broadcast targets"] --> DISC["discovery<br/>UDP 1716"]
        NW --> MDNS["mdns<br/>responder and browser"]
    end
    subgraph CONN["connect and pair"]
        direction LR
        LINK["link and packet<br/>handshake, one task per link,<br/>newline JSON packets"] --> TLS["tls<br/>verifiers that really check<br/>handshake signatures"] --> DEV["devices<br/>registry"] --> PAIR["pairing<br/>state machine,<br/>8-character code"] --> TRUST["trust<br/>one file per<br/>paired device"] --> FS["fsutil<br/>private atomic writes"]
    end
    subgraph HELP["used by the modules above"]
        direction LR
        ID["identity<br/>device ID, P-384 key,<br/>certificate"] ~~~ LIM["limits<br/>rate limiter,<br/>pair-failure lockout"] ~~~ DAE["daemon<br/>control socket server"] ~~~ CORE["deskweave-core<br/>ipc, paths"]
    end
    FEAT["features, only for paired devices you allow<br/>kvm: mouse and keyboard (04)<br/>clipboard (03)<br/>files (07)<br/>notifications (08)<br/>icon in the Linux panel<br/>or beside the clock of Windows (06)"]
    FIND --> CONN
    CONN --- HELP
    CONN -->|"paired links only"| FEAT
    classDef done fill:#4f6b3f,stroke:#4f6b3f,color:#FFFFFF
    classDef wip fill:#a8432b,stroke:#a8432b,color:#FFFFFF
    classDef focus stroke:#cf6547,stroke-width:2px
    classDef later color:#5d7487
    classDef proposed color:#5d7487,stroke:#5d7487,stroke-dasharray:4 3
    class TLS focus
```

Module names match the files in [`crates/`](https://github.com/henildevs/deskweave/tree/main/crates).
The TLS layer is our own because `kdeconnect-proto` accepts any handshake signature.

</details>

## Every connection is checked

Both sides prove who they are before anything else is said.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
sequenceDiagram
    participant A as Opener (TCP client)
    participant B as Acceptor (TCP server)
    rect rgb(255, 255, 255)
    A->>B: TCP connect, 5 s limit
    Note over B: rate limit by address
    A->>B: plain-text identity with targetDeviceId
    Note over B: within 1 s, at most 8192 bytes<br/>target is us, protocol 8<br/>rate limit by device ID
    rect rgb(242, 243, 238)
    Note over A,B: TLS with roles swapped: the opener is the TLS server
    B->>A: TLS handshake, 5 s limit
    A->>B: encrypted identity
    B->>A: encrypted identity
    end
    Note over A,B: both sides check: handshake signature valid,<br/>certificate CN equals deviceId,<br/>paired device: certificate equal byte for byte,<br/>no protocol downgrade, not ourselves
    Note over A,B: link registered in the device registry
    end
```

Built in 02. A failed check closes the connection and logs why.

</details>

## Connecting needs two people to say yes

Or one person at both computers. The code shows that nobody sits in between.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
stateDiagram-v2
    [*] --> NotPaired
    NotPaired --> Requested: we send pair with timestamp
    NotPaired --> RequestedByPeer: they send pair with timestamp
    Requested --> Paired: they accept
    Requested --> NotPaired: they reject, we cancel, or 30 s pass
    RequestedByPeer --> Paired: we accept
    RequestedByPeer --> NotPaired: we reject, they cancel, or 30 s pass
    Paired --> NotPaired: unpair, either side
    Paired --> RequestedByPeer: new request, old trust removed
    note right of RequestedByPeer
        Ignored if the clocks differ by more than 30 minutes,
        or the address had 5 failures in 10 minutes.
        A reject, cancel or timeout here counts as a failure.
    end note
    note left of Paired
        Both screens show the same
        8-character code while pairing.
    end note
    classDef focus stroke:#cf6547,stroke-width:2px
    class Paired focus
```

Built in 02 as a pure state machine, tested without sockets.

</details>

## Five walls

Who comes from the network has to get through all of them.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
flowchart TB
    IN(["incoming connection"]) --> L1["limits<br/>1 per 500 ms per address and per device<br/>at most 42 unpaired links<br/>identity within 1 s, at most 8192 bytes<br/>packets up to 1 MiB<br/>lockout after 5 pair failures in 10 min"]
    L1 --> L2["TLS<br/>handshake signature checked, rustls with ring"]
    L2 --> L3["identity<br/>CN equals deviceId<br/>paired devices: certificate pinned"]
    L3 --> L4["paired only<br/>unpaired devices may send only identity and pair"]
    L4 --> L5[("on disk<br/>files 0600 in 0700 folders, atomic writes")]
    L1 & L2 & L3 -.->|"fails"| X(["closed and logged"])
    L4 -.->|"anything else"| Y(["dropped"])
    classDef done fill:#4f6b3f,stroke:#4f6b3f,color:#FFFFFF
    classDef wip fill:#a8432b,stroke:#a8432b,color:#FFFFFF
    classDef focus stroke:#cf6547,stroke-width:2px
    classDef later color:#5d7487
    classDef proposed color:#5d7487,stroke:#5d7487,stroke-dasharray:4 3
    class L2 focus
```

All five are built (02). A test proves that a stolen certificate without its private key is
refused.

</details>

## Where your things are

In your own folders. Only your account can read the keys.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
flowchart LR
    subgraph LNX["Linux"]
        LC["config folder<br/>$XDG_CONFIG_HOME/deskweave<br/>or ~/.config/deskweave"]
        LD["data folder<br/>$XDG_DATA_HOME/deskweave<br/>or ~/.local/share/deskweave"]
        LR["runtime folder<br/>$XDG_RUNTIME_DIR/deskweave"]
    end
    subgraph MACOS["macOS"]
        MCD["config and data folder<br/>~/Library/Application Support/deskweave"]
        MR["runtime folder<br/>$TMPDIR/deskweave"]
    end
    subgraph WIN["Windows"]
        WCD["config and data folder<br/>%LOCALAPPDATA%\deskweave"]
        WR["no runtime folder:<br/>a named pipe in place of the socket"]
    end
    CFG["config.json<br/>device name<br/>announceTo, mdns"]
    IDF["identity/<br/>key.pem, cert.pem"]
    TRU["trusted/<br/>one .json per paired device"]
    SOCK["ctl.sock<br/>control socket"]
    LC --> CFG
    LD --> IDF
    LD --> TRU
    LR --> SOCK
    MCD --> CFG
    MCD --> IDF
    MCD --> TRU
    MR --> SOCK
    WCD --> CFG
    WCD --> IDF
    WCD --> TRU
    classDef done fill:#4f6b3f,stroke:#4f6b3f,color:#FFFFFF
    classDef wip fill:#a8432b,stroke:#a8432b,color:#FFFFFF
    classDef focus stroke:#cf6547,stroke-width:2px
    classDef later color:#5d7487
    classDef proposed color:#5d7487,stroke:#5d7487,stroke-dasharray:4 3
    class IDF focus
```

`DESKWEAVE_CONFIG_DIR`, `DESKWEAVE_DATA_DIR` and `DESKWEAVE_RUNTIME_DIR` override each folder.

</details>

## The phone

Messages, files and copied text go through KDE Connect. The screen of the phone comes later.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
flowchart LR
    PH(["Android phone"])
    KC["through the KDE Connect app, over TLS<br/><br/>ping (02)<br/>clipboard (03)<br/>share and files (07)<br/>notifications, battery, find my phone,<br/>media control, touchpad and keyboard,<br/>run command (08)<br/>SMS, call alerts, contacts (09)"]
    AD["through ADB and scrcpy-server,<br/>in deskweave-media<br/><br/>answer and end calls (09)<br/>phone screen (10)<br/>phone apps in windows (10)<br/>camera as webcam (10)<br/>mic and sound (10)"]
    PH --- KC
    PH --- AD
    classDef done fill:#4f6b3f,stroke:#4f6b3f,color:#FFFFFF
    classDef wip fill:#a8432b,stroke:#a8432b,color:#FFFFFF
    classDef focus stroke:#cf6547,stroke-width:2px
    classDef later color:#5d7487
    classDef proposed color:#5d7487,stroke:#5d7487,stroke-dasharray:4 3
    class AD proposed
```

There is no Weave phone app. Built so far: ping, clipboard, files and notifications. The rest comes last:
Weave is first of all for computers.

</details>

## Screens and sound

Not built yet. This is the idea.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
flowchart TB
    subgraph VD["extended display (12)"]
        direction LR
        V1["GNOME<br/>Mutter RecordVirtual"] ~~~ V2["wlroots<br/>headless output"] ~~~ V3["X11<br/>spare XRandR output"] ~~~ V4["macOS<br/>CGVirtualDisplay"]
    end
    subgraph CAP["capture"]
        direction LR
        C1["Wayland<br/>PipeWire via ashpd"] ~~~ C2["X11<br/>x11rb"] ~~~ C3["macOS<br/>ScreenCaptureKit"]
    end
    subgraph SND["sound and mic (13)"]
        direction LR
        A1["cpal capture"] --> A2["Opus encode"]
    end
    ENC["encode H.264<br/>gpu-video: Vulkan Video, VideoToolbox<br/>openh264 fallback"]
    RTC["str0m WebRTC<br/>plain UDP"]
    subgraph OUT["on the other computer"]
        direction LR
        DEC["decode, then render<br/>winit and wgpu"] ~~~ PLAY["Opus decode<br/>cpal playback"]
    end
    VD --> CAP --> ENC --> RTC
    SND --> RTC
    RTC --> OUT
    classDef done fill:#4f6b3f,stroke:#4f6b3f,color:#FFFFFF
    classDef wip fill:#a8432b,stroke:#a8432b,color:#FFFFFF
    classDef focus stroke:#cf6547,stroke-width:2px
    classDef later color:#5d7487
    classDef proposed color:#5d7487,stroke:#5d7487,stroke-dasharray:4 3
    class V1,V2,V3,V4,C1,C2,C3,A1,A2,ENC,RTC,DEC,PLAY proposed
```

All of it runs in `deskweave-media`, one process per session.

</details>

## Asleep means asleep

Nothing looks around every second. The system wakes Weave when there is something to do.

<details><summary>Show the details</summary><br>

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1b1f22", "primaryBorderColor": "#93a9b8", "secondaryColor": "#f2f3ee", "tertiaryColor": "#f2f3ee", "lineColor": "#5d7487", "textColor": "#1b1f22", "clusterBkg": "#f2f3ee", "clusterBorder": "#93a9b8", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#f2f3ee", "noteBorderColor": "#93a9b8", "noteTextColor": "#1b1f22", "actorBkg": "#FFFFFF", "actorBorder": "#93a9b8", "actorTextColor": "#1b1f22", "actorLineColor": "#93a9b8", "signalColor": "#5d7487", "signalTextColor": "#1b1f22", "labelBoxBkgColor": "#f2f3ee", "labelBoxBorderColor": "#93a9b8", "labelTextColor": "#1b1f22", "loopTextColor": "#1b1f22", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#5d7487", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1b1f22", "xAxisLabelColor": "#5d7487", "yAxisLabelColor": "#5d7487", "xAxisTitleColor": "#5d7487", "yAxisTitleColor": "#5d7487", "xAxisLineColor": "#93a9b8", "yAxisLineColor": "#93a9b8", "xAxisTickColor": "#93a9b8", "yAxisTickColor": "#93a9b8", "plotColorPalette": "#cf6547"}}}}%%
flowchart TB
    subgraph D["deskweaved: one thread"]
        RT["tokio current_thread<br/>no blocking pool"]
        EV["wakes only on events<br/>socket data, OS network change,<br/>control request"]
        TM["timers only while something is pending<br/>pairing 30 s, network-change burst 2 s"]
        KA["quiet idle links<br/>TCP keepalive, no app pings"]
        RT --> EV
        RT --> TM
        RT --> KA
    end
    subgraph H["separate processes, on demand"]
        UI["deskweave-ui<br/>Slint"]
        MD["deskweave-media<br/>codecs, WebRTC, wgpu"]
    end
    D -.->|"starts when needed"| H
    classDef done fill:#4f6b3f,stroke:#4f6b3f,color:#FFFFFF
    classDef wip fill:#a8432b,stroke:#a8432b,color:#FFFFFF
    classDef focus stroke:#cf6547,stroke-width:2px
    classDef later color:#5d7487
    classDef proposed color:#5d7487,stroke:#5d7487,stroke-dasharray:4 3
    class MD proposed
```

A paired device may do nothing until you allow it. CI enforces these limits on every pull request:

| Measured in CI | Linux | Limit | Intel Mac | Limit | Windows | Limit |
|---|---|---|---|---|---|---|
| Memory while idle, all of it | 6.7 MiB | 7.5 MiB | 3.9 MiB | 8 MiB | 12.3 MiB | 13 MiB |
| Memory while idle, only its own | 0.5 MiB | 1 MiB | not checked | | 2.2 MiB | 2.4 MiB |
| CPU used over 30 s idle | 0 ms | 20 ms | 0 ms | 20 ms | 0 ms | 20 ms |
| Threads | 1 | exactly 1 | not checked | | not checked | |
| Background program size | 5.2 MiB | 5.5 MiB | 2.5 MiB | 4 MiB | 2.60 MiB | 2.63 MiB |
| App: size | 9.2 MiB | 9.5 MiB | 5.7 MiB | 9.5 MiB | 5.7 MiB | 6 MiB |
| App: memory while open | 14.1 MiB | 20 MiB | 16.9 MiB | 18 MiB | 24.5 MiB | 27 MiB |

A change that goes over a limit fails CI. "All of it" includes the
program file itself and system libraries that other programs share. Measured on 25 December 2026, right before version 0.2.0. [The newest numbers](Progress)

</details>

The whole truth is in [architecture.md](https://github.com/henildevs/deskweave/blob/main/docs/architecture.md) and [protocol.md](https://github.com/henildevs/deskweave/blob/main/docs/protocol.md). The numbers in brackets are from the [roadmap](Roadmap).
