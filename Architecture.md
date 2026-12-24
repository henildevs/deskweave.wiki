Every part below is marked by how far it has got. Numbers in brackets are
[Roadmap](Roadmap) milestones. The source of truth is
[`docs/architecture.md`](https://github.com/henildevs/deskweave/blob/main/docs/architecture.md)
and [`docs/protocol.md`](https://github.com/henildevs/deskweave/blob/main/docs/protocol.md).

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart LR
    B["built<br/>merged"] ~~~ P["proposed<br/>later milestones"]
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class P proposed
```

## Every device speaks KDE Connect protocol 8

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart TB
    LX["Linux computer<br/>deskweaved"]
    MAC["Mac<br/>deskweaved"]
    PH["Android phone<br/>KDE Connect app"]
    LX <==>|"KDE Connect 8 over TLS<br/>TCP 1716-1764<br/>plus deskweave.* packets"| MAC
    LX -.->|"fast input lane (04)<br/>UDP, AES-256-GCM<br/>keys from the TLS exporter"| MAC
    LX <==>|"KDE Connect 8 over TLS<br/>TCP 1716-1764"| PH
    MAC <==>|"KDE Connect 8 over TLS<br/>TCP 1716-1764"| PH
    LX -.->|"payloads (07): TCP 1739-1764<br/>ADB and scrcpy-server (10)"| PH
    DISC[["Discovery on the local network<br/>UDP 1716 broadcast<br/>mDNS _kdeconnect._udp, port 5353"]]
    PH ~~~ DISC
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class LX,MAC focus
```

The phone runs the unchanged KDE Connect app. Computers add their own `deskweave.*` packets,
which other KDE Connect clients ignore. Dotted arrows are proposed. The Mac links work the same
way as the Linux ones; the diagram draws them once.

## One small process stays on; heavy parts start only when needed

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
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
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class DW focus
    class MD proposed
```

Slint, wgpu, codecs and WebRTC are never linked into `deskweaved`.

## Inside deskweaved: small modules on one thread

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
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
    FEAT["features, only for paired devices you allow<br/>kvm: mouse and keyboard (04)<br/>clipboard (03)<br/>files (07)<br/>notifications (08)<br/>icon in the Linux panel (06)"]
    FIND --> CONN
    CONN --- HELP
    CONN -->|"paired links only"| FEAT
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class TLS focus
```

Module names match the files in [`crates/`](https://github.com/henildevs/deskweave/tree/main/crates).
The TLS layer is our own because `kdeconnect-proto` accepts any handshake signature.

## A connection is checked before it is used

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
sequenceDiagram
    participant A as Opener (TCP client)
    participant B as Acceptor (TCP server)
    rect rgb(255, 255, 255)
    A->>B: TCP connect, 5 s limit
    Note over B: rate limit by address
    A->>B: plain-text identity with targetDeviceId
    Note over B: within 1 s, at most 8192 bytes<br/>target is us, protocol 8<br/>rate limit by device ID
    rect rgb(221, 244, 255)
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

## Pairing needs a request, an accept and a matching code

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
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
    classDef focus stroke:#0969DA,stroke-width:2px
    class Paired focus
```

Built in 02 as a pure state machine, tested without sockets.

## Five layers stand between the network and your keys

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart TB
    IN(["incoming connection"]) --> L1["limits<br/>1 per 500 ms per address and per device<br/>at most 42 unpaired links<br/>identity within 1 s, at most 8192 bytes<br/>packets up to 1 MiB<br/>lockout after 5 pair failures in 10 min"]
    L1 --> L2["TLS<br/>handshake signature checked, rustls with ring"]
    L2 --> L3["identity<br/>CN equals deviceId<br/>paired devices: certificate pinned"]
    L3 --> L4["paired only<br/>unpaired devices may send only identity and pair"]
    L4 --> L5[("on disk<br/>files 0600 in 0700 folders, atomic writes")]
    L1 & L2 & L3 -.->|"fails"| X(["closed and logged"])
    L4 -.->|"anything else"| Y(["dropped"])
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class L2 focus
```

All five are built (02). A test proves that a stolen certificate without its private key is
refused.

## Keys and settings live in your user folders

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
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
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class IDF focus
```

`DESKWEAVE_CONFIG_DIR`, `DESKWEAVE_DATA_DIR` and `DESKWEAVE_RUNTIME_DIR` override each folder.

## The phone: KDE Connect for everyday features, ADB for the screen

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
flowchart LR
    PH(["Android phone"])
    KC["through the KDE Connect app, over TLS<br/><br/>ping (02)<br/>clipboard (03)<br/>share and files (07)<br/>notifications, battery, find my phone,<br/>media control, touchpad and keyboard,<br/>run command (08)<br/>SMS, call alerts, contacts (09)"]
    AD["through ADB and scrcpy-server,<br/>in deskweave-media<br/><br/>answer and end calls (09)<br/>phone screen (10)<br/>phone apps in windows (10)<br/>camera as webcam (10)<br/>mic and sound (10)"]
    PH --- KC
    PH --- AD
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class AD proposed
```

There is no Weave phone app. Built so far: ping, clipboard, files and notifications. The rest comes last:
Weave is first of all for computers.

## Screens and sound will stream over WebRTC (proposed, 11 to 13)

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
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
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class V1,V2,V3,V4,C1,C2,C3,A1,A2,ENC,RTC,DEC,PLAY proposed
```

All of it runs in `deskweave-media`, one process per session.

## Idle means asleep: one thread, no polling

```mermaid
%%{init: {"theme": "base", "flowchart": {"wrappingWidth": 320}, "fontFamily": "-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryTextColor": "#1F2328", "primaryBorderColor": "#D1D9E0", "secondaryColor": "#F6F8FA", "tertiaryColor": "#F6F8FA", "lineColor": "#59636E", "textColor": "#1F2328", "clusterBkg": "#F6F8FA", "clusterBorder": "#D1D9E0", "edgeLabelBackground": "#FFFFFF", "noteBkgColor": "#F6F8FA", "noteBorderColor": "#D1D9E0", "noteTextColor": "#1F2328", "actorBkg": "#FFFFFF", "actorBorder": "#D1D9E0", "actorTextColor": "#1F2328", "actorLineColor": "#D1D9E0", "signalColor": "#59636E", "signalTextColor": "#1F2328", "labelBoxBkgColor": "#F6F8FA", "labelBoxBorderColor": "#D1D9E0", "labelTextColor": "#1F2328", "loopTextColor": "#1F2328", "sequenceNumberColor": "#FFFFFF", "transitionColor": "#59636E", "xyChart": {"backgroundColor": "#FFFFFF", "titleColor": "#1F2328", "xAxisLabelColor": "#59636E", "yAxisLabelColor": "#59636E", "xAxisTitleColor": "#59636E", "yAxisTitleColor": "#59636E", "xAxisLineColor": "#D1D9E0", "yAxisLineColor": "#D1D9E0", "xAxisTickColor": "#D1D9E0", "yAxisTickColor": "#D1D9E0", "plotColorPalette": "#0969DA"}}}}%%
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
    classDef done fill:#1A7F37,stroke:#1A7F37,color:#FFFFFF
    classDef wip fill:#9A6700,stroke:#9A6700,color:#FFFFFF
    classDef focus stroke:#0969DA,stroke-width:2px
    classDef later color:#59636E
    classDef proposed color:#59636E,stroke:#59636E,stroke-dasharray:4 3
    class MD proposed
```

A paired device may do nothing until you allow it. CI enforces these limits on every pull request:

| Measured in CI | Limit | Linux | Intel Mac |
|---|---|---|---|
| Memory while idle, all of it | 7.5 MiB on Linux, 8 MiB on Mac | 6.8 MiB | 3.8 MiB |
| Memory while idle, only its own | 1 MiB | 0.5 MiB | not checked |
| CPU used over 30 s idle | 20 ms | 0 ms | 0 ms |
| Threads | exactly 1 | 1 | not checked |
| Background program size | 5.5 MiB on Linux, 4 MiB on Mac | 5.2 MiB | 2.5 MiB |
| Window: size | 9.5 MiB | 9.1 MiB | under the limit |
| Window: memory while open | 20 MiB | 14.2 MiB | not checked |

A change that goes over a limit fails CI. "All of it" includes the
program file itself and system libraries that other programs share. Numbers of version 0.1.0, from 24 December 2026.
