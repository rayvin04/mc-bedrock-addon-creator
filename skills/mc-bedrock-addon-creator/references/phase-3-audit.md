# Stage 3: Audit & Package

Run this audit automatically at the end of every build, or standalone whenever auditing an existing Bedrock add-on.

## 1. Run the Automated Validator First

When Python 3 is available, run:

```bash
python .agents/skills/mc-bedrock-addon-creator/scripts/validate_and_package.py <path/to/addonFolder>
```

Use `--no-package` if you only want to audit an existing add-on without building a `.mcaddon` archive.

## 2. Manual Deep Audit Checklist

Automated checks catch structural errors; also inspect the add-on's logic and design against every category below:

### A. Achievement Safety (Critical)
- [ ] `"metadata": { "product_type": "addon" }` is present in both `BP/manifest.json` and `RP/manifest.json`.
- [ ] Zero `-beta` script dependencies in `manifest.json`.
- [ ] Zero reliance on experimental world toggles (`Beta APIs`, `Holiday Creator Features`, `Upcoming Creator Features`, etc.).
- [ ] Every custom item/block/feature is obtainable and usable in Survival with Cheats OFF.

### B. Update Resilience & Cooperative Design (High)
- [ ] `min_engine_version` is the lowest stable version required by the add-on's actual features (not unnecessarily pinned to a bleeding-edge patch).
- [ ] Each JSON file uses a stable `format_version` matching its component syntax.
- [ ] Zero `player.json` or `client.player.json` overrides.
- [ ] No unnecessary overrides of vanilla entities, blocks, items, or global tables (`blocks.json`, `loot_tables/entities/...`) where additive/scripted approaches work.
- [ ] All custom identifiers, recipes, dynamic properties, and tags are properly namespaced (`<namespace>:...`).

### C. Script Quality & Multiplayer Safety (If Scripts Exist)
- [ ] Imports only from stable `@minecraft/server` / `@minecraft/server-ui` APIs matching `manifest.json` versions.
- [ ] No assumptions of single-player (state keyed by `player.id`, cleaned up on `playerLeave`).
- [ ] No heavy global `system.runInterval(..., 1)` loops scanning all entities unnecessarily; uses events or Custom Components where possible.
- [ ] Errors handled gracefully without crashing the script runtime.

### D. Assets, Localization & UX
- [ ] All referenced textures exist and are registered in `item_texture.json` / `terrain_texture.json`.
- [ ] `RP/texts/languages.json` and `RP/texts/en_US.lang` define clean display names (no raw `item.ns:foo.name` strings in-game).
- [ ] `BP` and `RP` dependency UUIDs and versions match each other.

### E. EULA, Attribution & Documentation
- [ ] No Mojang/Minecraft trademark as the primary/first name; official unofficial-product disclaimer is present.
- [ ] Original or properly licensed assets/code only.
- [ ] If rebuilt/reimagined from another add-on, clear attribution to the original creator is prominent in `README.md` and `manifest.json` description.
- [ ] `README.md` (CurseForge/GitHub ready) and `CHANGELOG.md` are accurate and complete.

## 3. Audit Report Format

Always report findings grouped by severity:
- **CRITICAL (Must Fix):** Achievement blockers, broken JSON, missing/duplicate UUIDs, EULA/IP violations.
- **WARNING (Should Fix):** Update-resilience risks, `player.json` or vanilla overrides, multiplayer leaks, missing localization.
- **INFO (Nice to Have):** Documentation polish, screenshot placeholders, performance optimizations.

In the full Creator flow, fix all **CRITICAL** and **WARNING** items and re-run `validate_and_package.py` until it passes cleanly before handing off the `.mcaddon`.
