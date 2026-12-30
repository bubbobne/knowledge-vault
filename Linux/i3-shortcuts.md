---
owner: Daniele Andreis
created: 2026-12-30
updated: 2026-12-30
tags: [linux, i3, shortcuts, window-manager]
---

# i3 keyboard shortcuts — from login to shutdown

i3 is a tiling window manager. Open an application and i3 makes room for it. A **workspace** is a desktop for one activity. The **focused window** receives your keystrokes. A **container** groups windows so you can change their layout together.

These shortcuts match my i3 configuration. **Super** is the Windows logo key. Hold the keys joined by `+` together. In a sequence, release the first combination before pressing the next one.

## First session

1. **Start.** Turn on the computer. At the login screen, select **i3** in the session menu if needed, then sign in. A plain background with a bar at the top is a normal desktop.
2. **Get oriented.** The blue button at the top left marks the active workspace. Click a name or press `Super + 1` through `Super + 8`. Empty workspaces are available immediately. Selecting one does not launch an application.
3. **Open an app.** Press `Super + D`, type its name and press Enter. Press Esc to cancel. For a terminal, press `Super + Enter`.
4. **Work.** Use `Super + arrows` to select a nearby window or `Alt + Tab` to search all open windows. In the search menu, type part of a title and press Enter.
5. **Take a break.** Press `Super + Esc` to lock. Type your login password and press Enter to unlock, even if there is no visible password field.
6. **Finish.** Save your work. Press `Super + X`, select **Spegni**, press Enter, choose **Conferma** and press Enter again.

> **Forgot a shortcut?** Press `Super + F2` to search the shortcut list. Esc closes it. Selecting a line only closes the list.

## Keyboard layouts

Press `Super + I` to switch between the US keyboard with Italian accents and standard Italian. Press it again to switch back. The change applies to all windows.

In US mode, hold **Right Alt** and press **A, E, I, O, U** for **à, è, ì, ò, ù**. Use **Right Alt + D** for **é** and **Right Alt + Shift + E** for **È**. The XKB layout is `it` with variant `us`. To restore it directly, run `setxkbmap -layout it -variant us`.

## Layouts

Window titles and the labels in tabbed and stacking layouts use **Hack 14 pt**. To adjust them, edit the top-level `font pango:Hack 14` line in `~/.config/i3/config` and press `Super + Shift + C`. The separate font inside the `bar` block controls the top bar. Konsole uses a thin border in ordinary split mode, so its title appears when grouped in tabs or a stack.

| Shortcut | Layout | Effect |
|---|---|---|
| `Super + H` | Horizontal split | Open the next window beside the focused one. |
| `Super + V` | Vertical split | Open the next window below the focused one. |
| `Super + W` | Tabbed | Show one window at a time with titles side by side across the top. Switch with `Super + ← / →`. |
| `Super + S` | Stacking | Show one window at a time with titles in a vertical list. Switch with `Super + ↑ / ↓`. |
| `Super + E` | Toggle split | Return from tabs or stacking to a split. Press again to switch between rows and columns. |
| `Super + A` | Focus parent | Select the enclosing group. Repeat to move up another level. |
| `Super + F` | Fullscreen | Fill the screen with the selection. Press again to restore the layout. |

**H and V prepare the next split.** You may see no change until you open a window. **W, S and E** rearrange the current group immediately.

### Try it with three terminals

Start on an empty workspace, for example `Super + 8`. A, B and C below are three ordinary Konsole windows.

1. Press `Super + Enter` to open A.
2. Press `Super + H`, then `Super + Enter` to open B on the right.
3. With B focused, press `Super + V`, then `Super + Enter` to open C below B.

```text
After H + new window      After V + new window
┌────────┬────────┐       ┌────────┬────────┐
│        │        │       │        │   B    │
│   A    │   B    │       │   A    ├────────┤
│        │        │       │        │   C    │
└────────┴────────┘       └────────┴────────┘
```

4. With C focused, press `Super + W` to turn B and C into tabs. A stays visible.
5. Press `Super + S` to stack their titles, then `Super + E` to show both windows again.
6. To change the outer layout, focus C, press `Super + A` to select the B/C group, then `Super + W`. Click a window to focus it again.

### Keep one window visible while switching tools

Repeat the three-terminal exercise above. With C focused, press `Super + W`. A stays visible on the left. B and C share the right column as tabs. Switch between them with `Super + ← / →`. Press `Super + E` inside the group to see both again. This [split and tab layout](https://www.reddit.com/r/i3wm/comments/c75c70/) works well with an editor on the left and a shell and logs on the right.

- **Two displays**. Keep Dev on the Philips and AI on the laptop. For research, try Data on the Philips and Docs on the laptop.
- **One display**. Visit Dev, then AI. Use `Super + Tab` to alternate. Use `Alt + Tab` to find a window by title.
- **Quick checks**. Use `Super + T` for a short command and press it again to hide the terminal. Keep long SSH sessions on Console. Other [scratchpad examples](https://www.reddit.com/r/i3wm/comments/1yib2sf/debian_i3wm/) include calculators and notes.

## Workspaces and navigation

| Key with Super | Workspace | Typical use |
|---|---|---|
| `1` or `F1` | Dev | Editors, IDEs, Git |
| `2` | Web | Browser, documentation |
| `3` | AI | ChatGPT, Codex and local models |
| `4` | Console | Local shells, SSH, HPC jobs and monitoring |
| `5` | Docs | Zotero, Obsidian, papers |
| `6` | Data | Python, R, JupyterLab, QGIS |
| `7` | Office | Mail, calendar, LibreOffice |
| `8` | Temp | Short tasks and experiments |

Use **Docs** to read a paper and take notes, **Data** to reproduce its plots, and **AI** for a separate assistant session. Move a dedicated chat window with `Super + Shift + 3` or open a terminal on 3 and run `codex`. Keep 9 and 10 free for projects.

Some apps open on assigned workspaces. If Obsidian disappears after launch, check **5 Docs**. Browsers and ordinary terminals can stay wherever you open them.

| Shortcut | Action |
|---|---|
| `Super + Ctrl + ← / →` | Cycle through all eight named workspaces, including empty ones. |
| `Super + Tab` | Return to the previous workspace. Repeat to alternate between two. |
| `Super + Shift + number` | Send the focused window to a workspace. Press `Super + number` to follow it. |
| `Super + arrows` | Focus a window in that direction. |
| `Super + Shift + arrows` | Move the focused window in that direction. |
| `Super + Shift + Q` | Close the focused window. Save first. |

## Resize, float and hide windows

- **Resize** — Press `Super + R`, release both keys, then use arrows. Left shrinks width, right increases it. Up shrinks height, down increases it. Press Enter or Esc to finish.
- **Float** — Toggle `Super + Shift + Space`. Hold Super and drag with the left mouse button to move a floating window, or the right button to resize it.
- **Switch focus** — `Super + Space` switches between floating and tiled windows.
- **Scratchpad** — `Super + Shift + -` hides the selected window. Press `Super + -` to show it. Repeat to hide it or cycle through hidden windows. To return it to the tiled layout, show it and press `Super + Shift + Space`.

## On-demand layouts and ChatGPT

| Shortcut | Action |
|---|---|
| `Super + G` | Toggle a floating ChatGPT window in Chrome. The first press opens chatgpt.com. Sign in if prompted. Hiding keeps the conversation open. |
| `Super + F3` | Go to Dev and open Kate and Konsole if needed. An existing supported IDE can replace Kate. |
| `Super + F4` | Go to Docs and open Zotero and Obsidian if needed. |

Keep workspace 3 for longer AI sessions. The popup works independently from any workspace. To close it, focus it and press `Super + Shift + Q`. Both layouts start only on request. With exactly two top-level tiled windows, Dev gives the left one 65% of the width and Docs gives it 55%. Existing complex arrangements are preserved. Wait for the first application to open before switching workspaces.

## Sticky notes with Xpad

Xpad stores its notes separately from Obsidian. Only these instructions belong in the vault. The i3 configuration makes Xpad windows float and stay visible across workspaces on their monitor. No login launch was added.

Install Xpad and open a first note from a terminal in i3.

```sh
sudo pacman -S --needed xpad && i3-msg restart && xpad --new
```

| Shortcut | Action |
|---|---|
| `Super + Z` | Toggle existing notes. |
| `Super + Shift + Z` | Create a new sticky note. |

Use `xpad --show` to bring back hidden notes or `xpad --quit` to exit. See the [Xpad manual](https://man.archlinux.org/man/xpad.1.en).

## Applications and tools

| Shortcut | Action |
|---|---|
| `Super + D` | Search installed applications with Rofi. |
| `Super + Shift + D` | Open Dolphin file manager. |
| `Super + B` | Open LibreWolf. |
| `Super + Enter` | Open Konsole here. |
| `Super + Ctrl + Enter` | Open Konsole on workspace 4. Start SSH separately. |
| `Super + T` | Show or hide the quick terminal. Its shell keeps running while hidden. |
| `Super + M` | Open btop for local resource usage. Press Q to quit. |
| `Print Screen` (Stamp) | Drag over a region and release to copy it to the clipboard. Paste with Ctrl + V in a graphical app. |
| Volume and mute keys | Adjust output volume or toggle mute. The microphone mute key controls input. |

In Zsh, use `Ctrl + R` to search history, `Ctrl + T` to insert a file path and `Alt + C` to change directory with fzf. See [Linux terminal shortcuts](Linux%20shortcut.md).

## Wi-Fi, external displays and Bluetooth

| Shortcut | Opens |
|---|---|
| `Super + N` | NetworkManager connection list in Konsole |
| `Super + P` | KDE display settings for monitors and projectors |
| `Super + Shift + B` | KDE Bluetooth settings |

### Connect to Wi-Fi

1. Left-click the NetworkManager tray icon and select a wireless network, or press `Super + N` to open the keyboard-driven `nmtui-connect` list.
2. In the terminal, select the network with the arrow keys and press Enter. Use Tab to move between controls.
3. Enter the password if prompted and confirm. An asterisk marks an active connection. Press Esc to leave the list.
4. If Wi-Fi is off, right-click the network icon and enable Wi-Fi, or run `nmcli radio wifi on`.

At login, dex starts the native `nm-applet` through `~/.config/autostart/nm-applet.desktop`. The i3 launcher uses the light icons from `breeze-dark` on the dark top bar. The GTK override lives in `~/.config/i3/nm-tray/gtk-3.0/settings.ini`. To refresh just the tray applet, run `sh ~/.config/i3/nm-tray.sh --restart`. NetworkManager continues running. If its icon is missing, `Super + N` works independently. Run `nmcli device status` to check the network interfaces.

### Philips 275E1 at home

With the lid open, the Philips is the primary display to the right of the laptop. Closing the lid leaves only the Philips active. Reopening restores both displays. Disconnecting the Philips restores the laptop panel. i3 starts `~/.config/i3/philips.py` automatically. Run `bash ~/riattiva-monitor.sh` to reapply the layout and list active monitors.

### Give a presentation

Connect the display, press `Super + P` and select the external screen. Duplicate the laptop display for a shared view, or extend the desktop to keep notes on a separate screen. Apply the changes and confirm once the image is visible. If the external screen is missing, check its input source and cable.

### Pair a Bluetooth device

Press `Super + Shift + B`, enable Bluetooth and put the accessory in pairing mode. Add the device, select its name and confirm any matching code. For a previously paired device, select it and choose Connect. `Super + B` without Shift opens LibreWolf.

## KDE dark theme in i3

On login through SDDM, `~/.xprofile` sets `QT_QPA_PLATFORMTHEME=kde:gtk3` for i3 only. Qt applications such as Dolphin use the existing KDE Breeze Dark palette. GTK is the fallback where the KDE plugin is unavailable. GTK already prefers dark colours in this setup.

Save your work, log out with `Super + Shift + E`, confirm and select i3 at login. Restarting i3 alone does not reload the login environment. Open Dolphin with `Super + Shift + D` to check the colours. In a new terminal, `printenv QT_QPA_PLATFORMTHEME` should print `kde:gtk3`.

Some applications choose their own colours. If Obsidian stays light, open Settings → Appearance → Base color scheme and select Dark. In LibreWolf, select the Dark theme under Add-ons and Themes. This affects the browser interface. Websites may still choose their own colours.

### GTK icon contrast

For light icons on dark surfaces, both `~/.config/xsettingsd/xsettingsd.conf` and `~/.config/gtk-3.0/settings.ini` select `breeze-dark`. XSettings takes precedence during the session. The Xpad toolbar has a dark background and light icons in `~/.config/gtk-3.0/gtk.css`. The paper colour and auto-hide preference stay unchanged.

Run `sh ~/.config/i3/refresh-icons.sh` to reload XSettings, restart the network applet and reopen Xpad if running. Check for `breeze-dark` in the output. The original settings are in `~/.config/i3/backup-gtk-contrast/`.

## Reading the top bar

The top bar uses **Hack 16 pt**. Window titles remain at **Hack 14 pt**. To move the bar back down, change `position top` to `position bottom` inside the `bar` block in `~/.config/i3/config`. To restore the smaller text, change only that block’s font to `font pango:Hack 14`. Apply with `Super + Shift + R`. The left side shows workspaces. Light blue marks the focused one, dark blue marks an occupied workspace, and grey marks an empty one. The focused colour takes priority. A red highlight means a window requests attention.

The right side updates every three seconds. Here is an example, with illustrative numbers.

```text
WiFi 78% | CPU 12% | RAM 46% | Vol 35% | + 68% | 30/12  10:45
```

| Indicator | What it means | When to act |
|---|---|---|
| WiFi 78% | Wireless signal quality reported by the driver. This does not measure internet speed. | If calls break up as the signal drops, try moving closer to the access point. |
| LAN | A wired network interface is up. Disconnected interfaces are hidden. | If sites fail to load, check connectivity even when LAN appears. |
| CPU 12% | Share of local processor capacity in use across all cores over the sampling interval. A single busy core can coexist with a low total. | Brief spikes are common. If the desktop stays slow, press `Super + M` and check processes and individual cores. |
| RAM 46% | Estimated share of physical memory in use. Linux estimates how much memory is available to applications, including reclaimable cache. The bar shows 100 × (total − available) / total. | If usage stays high and applications slow down, inspect memory and swap in btop before starting another large job. |
| Vol 35% / Muto | Default audio output volume or mute state. | Use the volume keys. The microphone has a separate mute control. |
| In carica 68% / In scarica 68% | Charging / discharging. The bar shows charge, estimated remaining time and power in watts when available. i3 warns at 20% and 10% while discharging. Carica means full. Stato ignoto means the system cannot determine the status. | Plug in before a long job if charge is low. |
| 30/12 10:45 | Local day/month and 24-hour time. | The year and seconds are omitted to save space. |

**Local versus remote.** The bar and `Super + M` show this computer. To inspect an HPC job, check the scheduler on the cluster. A quiet local CPU tells you little about a remote calculation.

### What is worth changing?

Keep the bar short enough to read all seven workspace names. CPU and RAM percentages are useful during analysis. Open btop for exact memory amounts, processes and disk activity. If the bar feels crowded, try Hack 12 in the bar alone. This leaves Konsole unchanged.

- `~/.config/i3/config` — the `bar` block sets position, colours and `font pango:Hack 14`.
- `~/.config/i3/status.conf` — the `order` lines select indicators. The memory block uses `memory_used_method = "memavailable"` and `format = "RAM %percentage_used"`. Restore `format = "RAM %used"` for an amount instead.
- `~/.config/i3/workspaces.py` — keeps all seven workspace buttons visible.

After editing, press `Super + Shift + R` to restart i3 and its bar.

## Recovery and configuration

| Symptom or task | What to do |
|---|---|
| The bar disappeared | Try `Super + F` to leave fullscreen. |
| Shortcuts stopped working | Press Esc to leave resize mode or close a menu. |
| A window seems lost | Search with `Alt + Tab`, then check the scratchpad with `Super + -`. |
| Dev does not open by number | Click **1: Dev** or run `i3-msg 'workspace "1: Dev"'` in Konsole. |
| Reload changes to `~/.config/i3/config` | Press `Super + Shift + C`. |
| Restart i3 while keeping windows open | Press `Super + Shift + R`. |

To check the configuration before reloading, run `i3 -C -c ~/.config/i3/config`. Fix any reported errors first.

## Lock, suspend, log out or shut down

i3 uses xset and xss-lock to lock after 10 minutes of inactivity and on suspend.

Save open documents before ending the session. Check any running computations or SSH jobs before suspending or powering off.

| Goal | Keys or menu choice |
|---|---|
| Lock and keep working later | `Super + Esc` or `Super + X` → **Blocca** |
| Suspend | `Super + X` → **Sospendi** → **Conferma** |
| Log out and return to the login screen | `Super + Shift + E`, then click **Yes, exit i3** in the confirmation bar. This closes the session. |
| Battery limits | `Super + X` → **Batteria casa** (75–80%) or **Batteria viaggio** (100%) |
| Restart the computer | `Super + X` → **Riavvia** → **Conferma** |
| Shut down | `Super + X` → **Spegni** → **Conferma** |

Use the arrow keys and Enter in the session menu. Press Esc or choose **Annulla** to cancel. If the menu is unavailable, save your work, open Konsole and run `systemctl poweroff` to shut down immediately.

[Back to Linux](00_Index.md)
