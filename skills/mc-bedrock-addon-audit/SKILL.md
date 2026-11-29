---
name: mc-bedrock-addon-audit
description: Audit any existing Minecraft Bedrock Edition add-on (Behavior Pack, Resource Pack, or .mcaddon folder) for achievement safety, update resilience, cooperative compatibility, script quality, EULA compliance, and missing files. Use when reviewing or troubleshooting an existing Minecraft Bedrock add-on. Do not use for Java Edition or AWS Bedrock.
---

# MC Bedrock Add-on Auditor

## Overview

Perform a structured, defect-first, read-only audit on **any** Minecraft Bedrock Edition add-on—whether built with `mc-bedrock-addon-creator`, written by hand, or downloaded for review. Catch achievement blockers, update-breaking dependencies, cooperative conflicts, script leaks, missing assets, and EULA issues.

**Core principle:** Report every concrete defect with exact file paths, severity, and actionable fixes—do not modify files unless the user explicitly asks you to apply fixes.

> **Disclaimer:** NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.

## When to Use

**Use when:**
- Auditing a finished or in-progress Minecraft Bedrock add-on before releasing on CurseForge or GitHub.
- Checking why an existing Bedrock add-on disables achievements, breaks after a Minecraft update, or conflicts with other packs.
- Reviewing a third-party or older Bedrock pack before using it in a Survival world or Realm.

**When NOT to Use:**
- Building a brand-new add-on from scratch — use `mc-bedrock-addon-creator`.
- Clean-room rebuilding an existing add-on into your own pack — use `mc-bedrock-addon-rebuild`.
- Java Edition mods/datapacks or AWS Bedrock.

## Audit Procedure

1. **Clarify Scope if Ambiguous:** If the target add-on folder is unclear, or it is unclear whether the user wants a read-only audit vs. auto-fixes, ask first.
2. **Run Automated Validator (When Available):** If `mc-bedrock-addon-creator` is installed and Python 3 is available, run:
   ```bash
   python .agents/skills/mc-bedrock-addon-creator/scripts/validate_and_package.py <path/to/addonFolder> --no-package
   ```
3. **Deep Manual Audit Across All 5 Pillars:**
   - **A. Achievement Safety (`CRITICAL`):**
     - `"metadata": { "product_type": "addon" }` present in every `manifest.json`.
     - Zero `-beta` script dependencies (`@minecraft/server` `*-beta`, `@minecraft/server-net`).
     - Zero experimental world toggles required.
     - Items/blocks obtainable in Survival without cheats or Creative.
   - **B. Update Resilience & Cooperative Design (`CRITICAL` / `WARNING`):**
     - `min_engine_version` is the lowest stable version actually required (not unnecessarily pinned to a bleeding-edge patch).
     - Valid JSON across every file and unique UUIDv4s across all manifests.
     - Zero `entities/player.json` or `entity/player.entity.json` / `client.player.json` overrides.
     - Minimal/justified vanilla overrides; custom IDs properly namespaced (`<namespace>:lowercase_id`).
   - **C. Script Quality & Multiplayer Safety (`WARNING`):**
     - Stable `@minecraft/server` / `@minecraft/server-ui` imports only (no legacy `mojang-*`).
     - State keyed by `player.id` with `world.afterEvents.playerLeave` cleanup (no single-player globals).
     - Event-driven or Custom Components rather than heavy `system.runInterval(..., 1)` entity scans.
   - **D. Assets, Localization & Wiring (`WARNING`):**
     - Referenced textures exist and are registered in `item_texture.json` / `terrain_texture.json`.
     - `RP/texts/languages.json` and `RP/texts/en_US.lang` define clean display names.
     - BP↔RP `dependencies` UUIDs and versions match.
   - **E. EULA, Attribution & Documentation (`WARNING` / `INFO`):**
     - Name does not start with `"Minecraft"`; Mojang official disclaimer included in `README.md`.
     - Original/licensed assets only; if rebuilt/reimagined from another add-on, Original Creator Attribution is clear.
     - Clean `README.md` + separate `CHANGELOG.md`.
4. **Return a Severity-Grouped Report:**
   - **CRITICAL (Must Fix):** Achievement blockers, broken JSON, duplicate UUIDs, `player.json`, EULA/IP violations.
   - **WARNING (Should Fix):** Update-resilience risks, vanilla overrides, multiplayer leaks, missing localization/docs.
   - **INFO (Nice to Have):** Polish, showcase tips, minor optimizations.

## Common Mistakes

- ❌ **Silently editing files during an audit** → ✅ **Report findings first** and only apply fixes when requested.
- ❌ **Checking only `manifest.json`** → ✅ **Inspect scripts, JSON identifiers, textures, lang files, and docs** too.
- ❌ **Vague feedback (*"scripts could be cleaner"*)** → ✅ **Cite exact `file:line` and concrete fixes**.
