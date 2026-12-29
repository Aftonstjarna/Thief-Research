# Thief: The Dark Project Remastered — Research & Mods

This repository is the hub for my *Thief: The Dark Project Remastered* research wiki and standalone KEX/NewDark mods.

## Wiki

All reverse-engineering notes, binary findings, and configuration guides are published on the **[Thief-Research Wiki (GitHub Pages)](https://aftonstjarna.github.io/Thief-Research/)** and the editable **[GitHub Wiki](https://github.com/Aftonstjarna/Thief-Research/wiki)** ([Master Research Index](https://aftonstjarna.github.io/Thief-Research/Research/)):

### Gameplay, AI, and Stealth

- [AI senses, vision cones, and creature profiles](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-AI-Senses-and-Creature-Profiles)
- [BreathSim, drowning, body carry, and the Strange Bedfellows raft](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-BreathSim-Drowning-and-Strange-Bedfellows-Raft)
- [Combat backstabs, arrow sticking, and mission stats](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-Combat-Backstabs-Arrow-Sticking-and-Stats)
- [Detection mechanics and the Ghost achievement](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-Detection-and-Ghost-Achievement)
- [Detection triggers, conversations, and creature audit](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-Detection-Triggers-and-Creatures)
- [Footsteps, surface materials, and AI sound propagation](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-Footsteps-Materials-and-Sound-Propagation)
- [Physics bash damage, thrown hammers, and the Holy Symbol](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-Physics-Bash-Damage-Hammers-and-Holy-Symbol)
- [Squirrel cheats, physics control, and AI suppression](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-Squirrel-Cheats-Physics-and-AI-Control)
- [The Sword: The "666 Route"](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-The-Sword-666-Route)

### Engine, Camera, HUD, and Media

- [Dormant multiplayer stack, New Sky, and engine bugs](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-Dormant-Multiplayer-and-Engine-Bugs)
- [First-person camera, vertical pitch, and head-offset mechanics](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-First-Person-Camera-and-Pitch)
- [HUD status bars, cHPBar, and DarkOverlay](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-HUD-HPBar-and-DarkOverlay)
- [Remastered character materials, textures, and OG color comparison](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-Character-Materials-and-Color-Grading)
- [Subtitles, `.SUB` lookup tables, and `base.kpf` localization](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-Subtitles-and-Localization)

### Configuration and Modding

- [Config stores, persistence, RmlUi Lua bindings, and `.cfg` mechanics](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-Cfg-Persistence-and-RmlUi-Config)
- [FM overrides, mod loading order, and `uber_mod_path`](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-FM-Overrides-and-Mod-Loading)
- [Native 64-bit OSM ABI & script loading](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-Native-64bit-OSM-ABI-and-Script-Loading)
- [Non-vanilla MCM settings & Thief 2 movement binds](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-MCM-Non-Vanilla-Settings-and-Movement-Binds)
- [Squirrel runtime, services, and overlay API](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-Squirrel-Runtime-and-API)
- [Thief II FM compatibility & KEX engine quirks](https://github.com/Aftonstjarna/Thief-Research/wiki/Research-Thief2-FM-Compatibility-and-Engine-Quirks)

### Mods and Setup

- [Mods, KEX packaging, and config paths](https://github.com/Aftonstjarna/Thief-Research/wiki/Mods)

## Mods

| Mod | Links | Description |
|---|---|---|
| **Classic Character Contrast** | [Repo](https://github.com/Aftonstjarna/thief-classic-character-contrast) · [Latest Release](https://github.com/Aftonstjarna/thief-classic-character-contrast/releases/latest) | Per-character color and shadow grading for Remastered Graphics character models calibrated against original *Thief* textures, with toned-down environment-map reflections. |
| **Commitment Issues** | [Repo](https://github.com/Aftonstjarna/thief-commitment-issues) · [Latest Release](https://github.com/Aftonstjarna/thief-commitment-issues/releases/latest) | Restricts quicksaving and/or quickloading when below a configured health percentage or while an active hostile enemy is searching or fighting. |
| **Detection Notification** | [Repo](https://github.com/Aftonstjarna/thief-detect-notify) · [Latest Release](https://github.com/Aftonstjarna/thief-detect-notify/releases/latest) | Displays a `[DETECTED]` HUD message as soon as you are detected in a way that marks `Detected?` as `Yes` and disqualifies the Ghost achievement, plus optional `[CAUTION]` and `[DANGER]` status updates. |
| **Director Tools** | [Repo](https://github.com/Aftonstjarna/thief-director-tools) · [Latest Release](https://github.com/Aftonstjarna/thief-director-tools/releases/latest) | Video capture and sandbox toolkit with Godmode, AI Disable, AI Sleep toggle, free-flight Noclip, Zero Gravity, configurable Superspeed (`100%`–`500%`), optional HUD notices, and MCM hotkey support. |
| **Lockpick Toggle** | [Repo](https://github.com/Aftonstjarna/thief-lockpick-toggle) · [Latest Release](https://github.com/Aftonstjarna/thief-lockpick-toggle/releases/latest) | Adds a single hotkey to equip and toggle between Square and Triangle lockpicks, with owned-pick checking, optional HUD notices, and Mod Configuration Menu (MCM) support. |
| **Mid-Mission Stats** | [Repo](https://github.com/Aftonstjarna/thief-mid-mission-stats) · [Latest Release](https://github.com/Aftonstjarna/thief-mid-mission-stats/releases/latest) | Adds a hotkey to open Mission Stats and Campaign Stats during a mission, including Thief 2 fan mission stats when applicable. |
| **Mod Configuration Menu (MCM)** | [Repo](https://github.com/Aftonstjarna/thief-mcm) · [Latest Release](https://github.com/Aftonstjarna/thief-mcm/releases/latest) | Adds an in-game menu under Main Menu → Extras for editing `cam_user.cfg` engine tweaks and mod options alongside `user.bnd` keybinds. |
| **No Enemy Dark Glow** | [Repo](https://github.com/Aftonstjarna/thief-no-enemy-glow) · [Latest Release](https://github.com/Aftonstjarna/thief-no-enemy-glow/releases/latest) | Replaces `materials/ND-IR_rim.png` with solid black to remove the dark-room rim sheen on remastered characters and objects. |
| **Safe Autosave** | [Repo](https://github.com/Aftonstjarna/thief-safe-autosave) · [Latest Release](https://github.com/Aftonstjarna/thief-safe-autosave/releases/latest) | Periodically autosaves at mission start and on a configured interval while alive and within safe health and enemy alert thresholds, with optional per-mission slots and rotating hidden backups. |
| **Thief II: The Metal Age — Impatient Edition** *(Very early, don't download unless you're ready to be a beta tester)* | [Repo](https://github.com/Aftonstjarna/thief-2-impatient-edition) · [Releases](https://github.com/Aftonstjarna/thief-2-impatient-edition/releases) | Cross-platform GUI and CLI installer that packages your own *Thief II* installation into a patched `fms/thief_2.kpf` campaign for *Thief: The Dark Project Remastered* (with ported 64-bit Squirrel scripts, DML fixes, and asset conversion). |
| **Transparent Water Crystal** | [Repo](https://github.com/Aftonstjarna/thief-transparent-water-crystal) · [Latest Release](https://github.com/Aftonstjarna/thief-transparent-water-crystal/releases/latest) | Restores deep-blue translucent glass shading to the remastered Water Crystal (`ND-wcrystal.mtl`) while keeping reflections and water shimmer. |

---

## How GitHub Pages Mirroring Works

The [Deploy GitHub Pages](.github/workflows/deploy-pages.yml) workflow runs automatically on every wiki edit (`gollum`), on pushes to `main`, or via manual dispatch. It checks out `Thief-Research.wiki.git`, runs `scripts/prepare_docs.py` to rewrite wiki links, align section anchors, and generate the navigation tree from `_Sidebar.md`, builds the site with `mkdocs build --strict`, and attaches `tablesort.js` for client-side column sorting.

### Local Preview

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
python3 scripts/prepare_docs.py \
  --wiki-dir /path/to/Thief-Research.wiki \
  --out-dir docs \
  --base-config mkdocs.base.yml \
  --out-config mkdocs.generated.yml
.venv/bin/mkdocs serve -f mkdocs.generated.yml
```

---

> [!NOTE]
> The research notes, mods, and documentation linked here were created with AI assistance and reviewed and playtested by the maintainer.
