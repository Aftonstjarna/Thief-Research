# Thief: The Dark Project Remastered — Research & Mods

This repository is the hub for my *Thief: The Dark Project Remastered* research wiki and standalone KEX/NewDark mods.

## Wiki

All reverse-engineering notes, binary findings, and configuration guides are stored in the **[Thief-Research Wiki](https://github.com/Aftonstjarna/Thief-Research/wiki)**:

- [Research notes](https://github.com/Aftonstjarna/Thief-Research/wiki/Research)
- [Detection mechanics and the Ghost achievement](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-DETECTION-AND-GHOST-ACHIEVEMENT)
- [Detection triggers, conversations, and creature audit](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-DETECTION-TRIGGERS-AND-CREATURES)
- [FM overrides, mod loading order, and `uber_mod_path`](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-FM-OVERRIDES-AND-MOD-LOADING)
- [HUD status bars, cHPBar, and DarkOverlay](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-HUD-HPBAR-AND-DARKOVERLAY)
- [First-person camera, vertical pitch, and head-offset mechanics](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-FIRST-PERSON-CAMERA-AND-PITCH)
- [Config stores, persistence, RmlUi Lua bindings, and `.cfg` mechanics](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-CFG-PERSISTENCE-AND-RMLUI-CONFIG)
- [Mods, KEX packaging, and config paths](https://github.com/Aftonstjarna/Thief-Research/wiki/Mods)

## Mods

| Mod | Links | Description |
|---|---|---|
| **Classic Character Contrast** | [Repo](https://github.com/Aftonstjarna/thief-classic-character-contrast) · [Latest Release](https://github.com/Aftonstjarna/thief-classic-character-contrast/releases/latest) | Per-character color and shadow grading for Remastered Graphics character models calibrated against original *Thief* textures, with toned-down environment-map reflections. |
| **Commitment Issues** | [Repo](https://github.com/Aftonstjarna/thief-commitment-issues) · [Latest Release](https://github.com/Aftonstjarna/thief-commitment-issues/releases/latest) | Restricts quicksaving and/or quickloading when below a configured health percentage or while an active hostile enemy is searching or fighting. |
| **Detection Notification** | [Repo](https://github.com/Aftonstjarna/thief-detect-notify) · [Latest Release](https://github.com/Aftonstjarna/thief-detect-notify/releases/latest) | Displays a `[DETECTED]` HUD message as soon as you are detected in a way that marks `Detected?` as `Yes` and disqualifies the Ghost achievement, plus optional `[CAUTION]` and `[DANGER]` status updates. |
| **Lockpick Toggle** | [Repo](https://github.com/Aftonstjarna/thief-lockpick-toggle) · [Latest Release](https://github.com/Aftonstjarna/thief-lockpick-toggle/releases/latest) | Adds a single hotkey to equip and toggle between Square and Triangle lockpicks, with owned-pick checking, optional HUD notices, and Mod Configuration Menu (MCM) support. |
| **Mid-Mission Stats** | [Repo](https://github.com/Aftonstjarna/thief-mid-mission-stats) · [Latest Release](https://github.com/Aftonstjarna/thief-mid-mission-stats/releases/latest) | Adds a hotkey to open Mission Stats and Campaign Stats during a mission, including Thief 2 fan mission stats when applicable. |
| **Mod Configuration Menu (MCM)** | [Repo](https://github.com/Aftonstjarna/thief-mcm) · [Latest Release](https://github.com/Aftonstjarna/thief-mcm/releases/latest) | Adds an in-game menu under Main Menu → Extras for editing `cam_user.cfg` engine tweaks and mod options alongside `user.bnd` keybinds. |
| **No Enemy Dark Glow** | [Repo](https://github.com/Aftonstjarna/thief-no-enemy-glow) · [Latest Release](https://github.com/Aftonstjarna/thief-no-enemy-glow/releases/latest) | Replaces `materials/ND-IR_rim.png` with solid black to remove the dark-room rim sheen on remastered characters and objects. |
| **Safe Autosave** | [Repo](https://github.com/Aftonstjarna/thief-safe-autosave) · [Latest Release](https://github.com/Aftonstjarna/thief-safe-autosave/releases/latest) | Periodically autosaves at mission start and on a configured interval while alive and within safe health and enemy alert thresholds, with optional per-mission slots and rotating hidden backups. |
| **Thief II: The Metal Age — Impatient Edition** (Very early, don't download unless you're ready to be a beta tester) | [Repo](https://github.com/Aftonstjarna/thief-2-impatient-edition) · [Releases](https://github.com/Aftonstjarna/thief-2-impatient-edition/releases) | Cross-platform GUI and CLI installer that packages your own *Thief II* installation into a patched `fms/thief_2.kpf` campaign for *Thief: The Dark Project Remastered* (with ported 64-bit Squirrel scripts, DML fixes, and asset conversion). |

---

> [!NOTE]
> The research notes, mods, and documentation linked here were created with AI assistance and reviewed and playtested by the maintainer.
