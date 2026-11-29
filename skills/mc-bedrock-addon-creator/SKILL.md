---
name: mc-bedrock-addon-creator
description: Plan, build, audit, and package achievement-friendly, update-resilient Minecraft Bedrock Edition add-ons (Behavior Packs, Resource Packs, and stable Script APIs). Use when creating or structuring a Minecraft Bedrock add-on from scratch or running the full Plan, Build, and Audit workflow. Do not use for Java Edition mods or datapacks, or for AWS Bedrock.
---

# MC Bedrock Add-on Creator

## Overview

Standardized end-to-end engineering workflow for **Minecraft Bedrock Edition** add-ons. Every add-on produced with this skill is **100% achievement-friendly**, **update-resilient**, **cooperative** (stacks safely with other packs), and compliant with **Mojang's Usage Guidelines**.

**Core principle:** Interrogate vague requirements before writing code, enforce achievement safety as a hard gate, build with stable non-`-beta` APIs and cooperative design, and audit every finished add-on before packaging.

> **Disclaimer:** NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.

## When to Use

**Use when:**
- Creating a new Minecraft Bedrock Edition add-on (Behavior Pack, Resource Pack, and/or Scripting API).
- Turning a rough gameplay idea into a Survival-balanced, `.mcaddon`-packaged release ready for CurseForge or GitHub.
- Standardizing an add-on workflow across multiple AI agents without manually specifying which phase to run.

**When NOT to Use:**
- **Java Edition** mods (Forge, Fabric, NeoForge) or Java datapacks.
- **AWS Bedrock** cloud AI services or infrastructure.
- **Standalone audits only** on an existing pack — use `mc-bedrock-addon-audit`.
- **Rebuilding/reimagining another creator's add-on** — use `mc-bedrock-addon-rebuild`.
- **Planning only** without generating files yet — use `mc-bedrock-addon-plan`.

## Non-Negotiable Rules

1. **Bedrock Edition Only:** Target Minecraft Bedrock Edition (BP/RP JSON + stable Script API).
2. **Achievement-Friendly (Hard Requirement):**
   - Both `BP/manifest.json` and `RP/manifest.json` must include `"metadata": { "product_type": "addon" }`.
   - Zero experimental world toggles (`Beta APIs`, `Holiday Creator Features`, `Upcoming Creator Features`, etc.).
   - Zero `-beta` script dependencies, zero `Allow Cheats: ON` or Creative-mode requirements. Everything must work and be obtainable in Survival.
   - If a requested feature cannot work without disabling achievements, log an `[ACHIEVEMENT-BLOCKER]` report during Stage 1 before writing any files and propose achievement-safe alternatives.
3. **Update Resilience (Forward & Backward Compatibility):**
   - Use only stable semver `@minecraft/server` and `@minecraft/server-ui` releases (never `-beta`).
   - Pin `min_engine_version` and per-file `format_version` to the **lowest stable version** that supports the add-on's actual features (default baseline: `[1, 21, 70]`).
   - Keep packs **cooperative**: never override `player.json` or `client.player.json`, and avoid vanilla entity/block overrides whenever stable Script API events or Custom Components work instead.
4. **Minecraft EULA & Usage Guidelines:**
   - Use only original or properly licensed assets and code. Never redistribute vanilla Mojang files or infringing third-party IP.
   - Never start an add-on or tool name with `"Minecraft"`, and always include Mojang's official unofficial-product disclaimer.
   - No pay-to-win server hooks, simulated gambling, prohibited content, or lag/world-corrupting loops.
5. **Naming Conventions (Brand-Neutral & `camelCase`):**
   - Do not hardcode personal branding. Ask the creator for their `namespace` and author name in Stage 1.
   - Use **`camelCase`** for add-on project folders (`betterTorches/`), script filenames (`copperLantern.js`), JS/TS symbols, and dynamic property suffixes (`<namespace>:playerScore`).
   - Use **lowercase `snake_case`** inside Bedrock JSON identifiers (`<namespace>:copper_lantern`) as required by Bedrock's schema parser.

## Automatic 3-Stage Workflow (Interrogative First)

```text
User Request
   │
   ▼
[Stage 1: Interrogative Plan] ──► Vague prompt? Stop & ask structured questions
   │                              Achievement risk? Log [ACHIEVEMENT-BLOCKER]
   ▼ (Plan clear & 100% Achievement-Safe)
[Stage 2: Build & Document]   ──► Scaffold UUIDs + BP/RP + Stable Scripts + Docs
   │
   ▼
[Stage 3: Audit & Package]    ──► Automated + Manual Audit ──► Fix issues ──► dist/<name>.mcaddon
```

By default, run all three stages automatically in order so the user does not have to track phases. If the user asks to stay in one stage, route directly to that stage's reference:

1. **Stage 1 — Interrogative Plan & Achievement Gate:** Read [references/phase-1-plan.md](references/phase-1-plan.md).
2. **Stage 2 — Build & Document:** Read [references/phase-2-build.md](references/phase-2-build.md), [references/compatibility-and-eula.md](references/compatibility-and-eula.md), and [references/curseforge-and-docs.md](references/curseforge-and-docs.md).
3. **Stage 3 — Audit & Package:** Read [references/phase-3-audit.md](references/phase-3-audit.md).

## Common Mistakes

- ❌ **Guessing vague prompts** (*"make a cool sword"*) and rushing into code → ✅ **Stop and interview the user** on triggers, Survival crafting, balance, visuals, and namespace first.
- ❌ **Omitting `"product_type": "addon"`** in `manifest.json` → ✅ **Include `"metadata": { "product_type": "addon" }`** in both BP and RP manifests so Bedrock 1.21.70+ keeps Achievements enabled.
- ❌ **Using `-beta` script versions** (`1.18.0-beta`) → ✅ **Pin stable semver** (`@minecraft/server` `1.16.0` / `2.0.0`) so updates never break the pack or lock achievements.
- ❌ **Overriding `BP/entities/player.json`** → ✅ **Use Script API events and Custom Components** so the pack stacks cleanly with other add-ons.
- ❌ **Using uppercase in Bedrock JSON IDs** (`myPack:CopperSword`) → ✅ **Use `camelCase` for folders/scripts** and **lowercase `snake_case` for JSON IDs** (`mypack:copper_sword`).
- ❌ **Using global single-player variables or 1-tick polling** → ✅ **Key state by `player.id`**, clean up on `playerLeave`, and use event listeners or Custom Components.

## Bundled Helper Scripts

Run these when Python 3 is available (fall back to manual steps from the references if Python is unavailable):

```bash
# Scaffold fresh UUIDv4s, linked BP/RP manifests, optional stable scripts, and CurseForge/GitHub docs
python scripts/scaffold_addon.py <addonFolderName> --name "<Display Name>" --namespace <namespace> --author "<Author>" [--with-scripts] [--min-engine 1.21.70]

# Audit for achievement blockers, -beta APIs, player.json, JSON errors, duplicate UUIDs, and package .mcaddon
python scripts/validate_and_package.py <path/to/addonFolder> [--no-package]
```

*(Resolve `scripts/` relative to this skill's directory, e.g., `.agents/skills/mc-bedrock-addon-creator/scripts/`.)*

## Verification Before Handoff

Before finishing any add-on, verify:
1. `validate_and_package.py` passes with zero `CRITICAL` errors.
2. Both `BP/manifest.json` and `RP/manifest.json` contain `"product_type": "addon"` and unique UUIDv4s.
3. Zero `-beta` dependencies, zero experimental toggles, and zero `player.json` overrides exist.
4. `README.md` (with Mojang's official disclaimer) and `CHANGELOG.md` are complete and `dist/<addonFolderName>.mcaddon` was created.

## Companion Skills

- `mc-bedrock-addon-plan` — Stay in Stage 1 (Interrogative Planning & Achievement-Safety Gate) only.
- `mc-bedrock-addon-audit` — Standalone audit for any existing Minecraft Bedrock add-on.
- `mc-bedrock-addon-rebuild` — Clean-room rebuild/reimagining of an existing add-on with mandatory Original Creator Attribution.
