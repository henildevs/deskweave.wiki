# Testing checkpoints

CI tests everything it can on every pull request. These checkpoints cover what only real
hardware can show.

```mermaid
flowchart LR
    C1["1 · after 02b<br/>pairing over real Wi-Fi"] --> C2["2 · after 04<br/>mouse + keyboard across<br/>(replaces Deskflow)"] --> C3["3 · after 06<br/>daily use for a few days"]
    C3 --> C4["later<br/>phone screen (10), screens (11-12), sound (13)"]
```

## Test devices

| Device | Why it matters |
|---|---|
| Linux laptop | main development platform |
| Intel Mac | the Mac target; Mac builds come from CI downloads |
| LineageOS phone | the main phone target: KDE Connect from F-Droid, no Google services |
| Samsung phone | Samsung's One UI, including older Android versions |
| A phone with a strict vendor Android (for example vivo OriginOS) | aggressive background-app killing |

## Phone settings KDE Connect needs

| Phone | Settings |
|---|---|
| All | allow notifications; on Android 13+, if notification access is greyed out: App info → ⋮ → *Allow restricted settings* |
| Samsung (One UI) | Battery → Background usage limits → **Never sleeping apps** → add KDE Connect |
| vivo (OriginOS) | allow **Autostart** and **background activity**; battery → **No restrictions** for KDE Connect |

## Checkpoint 1, after 02b (about 15 minutes)

Exact copy-paste steps are posted here when 02b is merged. In short:

1. Download the Linux and Intel Mac builds from the merged PR's CI run.
2. Start `deskweaved` on both; `deskweave status` shows the addresses.
3. Pair Linux ↔ Mac: `deskweave pair <id>` on one, `deskweave accept <id>` on the other; both
   show the same 8-character code.
4. Pair each phone: KDE Connect app → our computer → *Request pairing* → `deskweave accept`.
5. `deskweave ping <id>` both ways; the app's *Send ping* button.
6. If something does not show up, check the firewall: TCP and UDP port 1716 on Linux (`ufw`) and
   the macOS firewall prompt.
