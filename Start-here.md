<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/start-dark.svg"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/start-light.svg" width="100%" alt="In three steps"></picture>

[Install Weave](https://github.com/henildevs/deskweave/blob/main/docs/install.md) on both computers first: Linux, Mac or Windows 11. Both have to be in the same network.

On Windows this is an early version, and nobody has signed it. So Windows warns when you open the file. [What it means](https://github.com/henildevs/deskweave/blob/main/docs/install.md#windows-warns-at-the-first-start)

## 1. Open it on both

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/found-dark.png"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/found-light.png" width="100%" alt="Weave has found the other computer. The button says Connect"></picture>

They find each other. Press "Connect" on one of them.

## 2. Compare the code

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/code-dark.png"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/code-light.png" width="100%" alt="Both computers show the same code of eight characters"></picture>

Both show the same code? Say yes on both. If not, say no: then something else answered.

## 3. Say what it may do

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/device-dark.png"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/device-light.png" width="100%" alt="The switches for one device: mouse and keyboard, clipboard, files"></picture>

Nothing is shared until you turn it on. Each device has its own switches, and each computer decides for itself.

To use one mouse on both, turn on "Mouse and keyboard" here, and "Its mouse and keyboard" on the other computer.
Weave asks where the other computer stands: left, right, above or below. With GNOME and KDE your desktop then asks, too. On GNOME, turn on the switch there and press "Share".

Then push the pointer over the edge. **To bring it back at once, press the right Alt key twice, quickly.**

Is somebody else's mouse on your computer? Push your own mouse to the edge that leads to the other computer, and it is yours again. On Windows, a Mac and Linux with X11, moving your mouse is enough.

## Your phone

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/phone-dark.png"><img src="https://raw.githubusercontent.com/wiki/henildevs/deskweave/images/phone-light.png" width="100%" alt="The switches for a phone: notifications, clipboard, files"></picture>

1. Install [KDE Connect](https://kdeconnect.kde.org/download.html) on the phone. It is free, and needs no Google services.
2. In Weave, press "+", then "Connect a phone instead", and compare the code.
3. Turn on what you want.

<details><summary><b>Messages stop after a while, or do not come at all</b></summary><br>

Many phones put apps to sleep. Change this for KDE Connect:

| Phone | Settings |
|---|---|
| All | Allow notifications, and "Notification sync" in KDE Connect. On Android 13 and newer, if notification access is greyed out: App info, then the ⋮ menu, then *Allow restricted settings* |
| Samsung | Battery, then Background usage limits, then *Never sleeping apps*: add KDE Connect |
| vivo and others that are strict | Allow *Autostart* and *background activity*. Battery: *No restrictions* |

</details>

## If something does not work

<details><summary><b>It finds nobody</b></summary><br>

- Are both in the same network? A guest network often keeps devices apart.
- On a Mac, allow "Local Network" for Weave: System Settings, "Privacy & Security".
- On Windows, allow private networks for Weave: Windows Security, "Firewall & network protection". [Step by step](https://github.com/henildevs/deskweave/blob/main/docs/install.md#the-question-of-the-firewall)
- On Linux with a firewall, open the ports 1716 to 1764. [The commands](https://github.com/henildevs/deskweave/blob/main/docs/install.md#linux)

</details>

<details><summary><b>The mouse does not go over</b></summary><br>

- Both sides have to say yes: "Mouse and keyboard" on the one, "Its mouse and keyboard" on the other.
- A Mac also has to allow "Accessibility" for Weave: System Settings, "Privacy & Security".
- On Windows the pointer stays, on purpose, while the computer is locked, while it asks "Do you want to allow", or while a program opened as
  administrator is in front. The app says why.

</details>

<details><summary><b>GNOME shows an orange sign for sharing</b></summary><br>

Your computer is ready to be controlled by a computer that you allowed. The menu of the icon says by which one, and whether it does so right now. A minute after the
last one has gone, the sign goes, too. With GNOME 48 to 50 that takes ten minutes.

</details>

<details><summary><b>There is no icon in the panel</b></summary><br>

GNOME needs the extension "AppIndicator and KStatusNotifierItem Support". Ubuntu has it already.

On Windows it is behind the small arrow beside the clock. Drag it from there to the clock to see it always.

On a Mac there is no icon yet.

</details>

Something else? [Everything a device may use](https://github.com/henildevs/deskweave/blob/main/docs/features.md), or [tell us](https://github.com/henildevs/deskweave/issues).
