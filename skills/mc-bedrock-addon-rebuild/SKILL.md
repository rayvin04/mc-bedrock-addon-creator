---
name: mc-bedrock-addon-rebuild
description: Clean-room rebuild or reimagine an existing Minecraft Bedrock Edition add-on from scratch so it is achievement-friendly, update-resilient, and cooperative—with mandatory transparent attribution to the original creator. Use when reimagining or modernizing an existing Minecraft Bedrock add-on concept. Do not use to copy, pirate, or redistribute someone else's files, or for Java Edition or AWS Bedrock.
---

# MC Bedrock Add-on Rebuilder

## Overview

Build a **clean-room rebuild or reimagining** of an existing Minecraft Bedrock Edition add-on concept—modernized to be **100% achievement-friendly**, **update-resilient**, and **cooperative**—while staying 100% fair, original, and transparent to the original creator.

**Core principle:** Reimplement from scratch with zero copied files, generate brand-new UUIDs and namespaces, upgrade to achievement-safe stable APIs, and prominently credit the original creator everywhere.

> **Disclaimer:** NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.

## When to Use

**Use when:**
- Reimagining an abandoned, experimental-only, or achievement-breaking Bedrock add-on as a clean, achievement-friendly pack written from scratch.
- Modernizing a gameplay concept to remove `player.json` overrides or `-beta` Script APIs.

**When NOT to Use:**
- Copying, cracking, de-obfuscating, or redistributing someone else's code, textures, models, or Marketplace content (**strictly refused**).
- Creating an entirely original add-on idea — use `mc-bedrock-addon-creator`.
- Auditing an existing pack without rebuilding it — use `mc-bedrock-addon-audit`.
- Java Edition mods/datapacks or AWS Bedrock.

## Non-Negotiable Fairness & Originality Rules

1. **Clean-Room Implementation Only:**
   - **Never copy or redistribute** the original add-on's JSONs, scripts, textures, 3D models, animations, or sounds (unless explicitly permitted by an open license *and* the user confirms full license compliance).
   - Write all definitions, stable scripts, and assets fresh from scratch.
   - Generate **brand-new UUIDv4s** and use the new creator's own lowercase `namespace` (never reuse original UUIDs or namespaces).
2. **Mandatory Original Creator Attribution:**
   - Explicitly declare the add-on as an **unofficial clean-room rebuild / reimagining**—never imply it is the original pack or endorsed by the original creator.
   - Include attribution in **three places**:
     1. `README.md` (prominent **Rebuild & Original Creator Attribution** section near the top)
     2. `CHANGELOG.md` (release note acknowledging the inspiration)
     3. `manifest.json` (`header.description` short credit line)
3. **All Standard Achievement-Safe & Update-Resilient Rules Apply:**
   - `"metadata": { "product_type": "addon" }` in BP & RP manifests, zero `-beta` APIs, zero experimental toggles, zero `player.json`, Survival obtainability, `camelCase` folder/script naming, and Mojang's official disclaimer.

## 3-Stage Rebuild Workflow

1. **Stage 1 — Interrogative Concept & Attribution Intake:**
   - Never guess if the rebuild request is vague. Ask clear questions to confirm:
     - Original add-on name, original creator's name/handle, and original URL (CurseForge, MCPEDL, GitHub).
     - Which gameplay mechanics are being reimagined and what should change/improve.
     - Survival obtainability, balance, and multiplayer behavior.
     - New creator's lowercase `namespace`, `camelCase` folder name, and author name.
   - Run the **Achievement-Safety Gate**: if an original feature required experimental toggles or `-beta` APIs, log `[ACHIEVEMENT-BLOCKER]` and propose an achievement-safe replacement before building.
2. **Stage 2 — Clean-Room Build & Mandatory Attribution:**
   - Scaffold fresh UUIDs (with `scaffold_addon.py` if available, or manually) and implement everything cleanly from scratch.
   - Include this exact attribution block near the top of `README.md`:
     ```markdown
     ## Rebuild & Original Creator Attribution
     > This add-on is an **unofficial, clean-room rebuild / reimagining** written from scratch. It contains no copied code or assets from the original pack.
     - **Inspired By / Reimagined From:** [<Original Add-on Name>](<Original URL>)
     - **Original Creator:** <Original Creator Name>
     - **Why Rebuilt:** Rebuilt from scratch to be 100% Achievement-Friendly, cooperative (no `player.json`), and update-resilient on Minecraft Bedrock Edition.
     ```
3. **Stage 3 — Audit & Package:**
   - Run `validate_and_package.py` (if available) plus a full manual audit.
   - Verify attribution appears in `README.md`, `CHANGELOG.md`, and `manifest.json`, and confirm zero original UUIDs, namespaces, or assets were reused.

## Common Mistakes

- ❌ **Copying the original pack's textures/scripts and tweaking a few lines** → ✅ **Write clean-room code and original assets from scratch**.
- ❌ **Hiding or omitting the original creator's name** → ✅ **Put Original Creator Attribution prominently near the top of `README.md` and in `manifest.json`**.
- ❌ **Reusing the original pack's UUIDs** → ✅ **Generate brand-new UUIDv4s** so both packs never collide.
- ❌ **Carrying over `-beta` APIs or `player.json` from the old pack** → ✅ **Re-architect with stable Script APIs and Custom Components** so achievements stay enabled.
