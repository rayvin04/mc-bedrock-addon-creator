---
name: mc-bedrock-addon-plan
description: Interrogate vague ideas, plan a Minecraft Bedrock Edition add-on, and run the Achievement-Safety Gate before writing any code or files. Use when the user wants to stay in the planning stage first, brainstorm Survival mechanics, clarify an underspecified idea, or verify whether an idea can work without disabling achievements. Do not use for Java Edition or AWS Bedrock.
---

# MC Bedrock Add-on Planner

## Overview

Run **Stage 1 (Interrogative Planning & Achievement-Safety Gate)** only. Turn vague or ambitious ideas into a rock-solid, **100% achievement-friendly**, **update-resilient** Minecraft Bedrock Edition specification—without scaffolding or writing any code until the user explicitly approves moving to build.

**Core principle:** Never guess what a vague prompt means, and never silently accept a feature that disables Minecraft Bedrock Achievements.

> **Disclaimer:** NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.

## When to Use

**Use when:**
- The user wants to brainstorm, refine, or scope a Minecraft Bedrock add-on before writing files.
- A prompt is vague or broad (e.g., *"add magic"*, *"better tools"*, *"make survival harder"*) and needs structured design interviews.
- The user wants to check whether an idea is possible **without disabling achievements**.

**When NOT to Use:**
- The user wants you to immediately plan, build, audit, and package an add-on end-to-end — use `mc-bedrock-addon-creator`.
- Auditing an existing pack — use `mc-bedrock-addon-audit`.
- Java Edition mods/datapacks or AWS Bedrock.

## Procedure

1. If installed alongside `mc-bedrock-addon-creator`, read [../mc-bedrock-addon-creator/references/phase-1-plan.md](../mc-bedrock-addon-creator/references/phase-1-plan.md) for extended reference details.
2. **Interrogate Vague Prompts First:** Ask focused, grouped questions (offering sensible recommended defaults) only for what is still missing:
   - **Exact Mechanics & Triggers:** What happens in-game? Triggered by item use, sneaking, block break, hit, passive effect, or UI form? Cooldowns, durability, limits?
   - **Survival Obtainability & Balance:** How do players obtain it **without cheats** (crafting recipe, loot drop, villager trade, interaction)? Vanilla-balanced or endgame?
   - **Multiplayer & Edge Cases:** Per-player state/cooldowns, shared blocks, griefing/PvP behavior?
   - **Visuals, Audio & Scope:** Custom textures/geometry/sounds/UI, or lightweight vanilla-style assets?
   - **Naming & Identity:** Lowercase JSON `namespace` (e.g., `myaddon` -> `myaddon:copper_lantern`), `camelCase` folder name (`betterTorches`), author name, and minimum Bedrock version (default baseline `[1, 21, 70]`).
3. **Run the Achievement-Safety Gate:** Verify the design requires:
   - `"metadata": { "product_type": "addon" }` in BP & RP manifests.
   - **Zero** experimental toggles (`Beta APIs`, `Holiday Creator Features`, `Upcoming Creator Features`, etc.).
   - **Zero** `-beta` script dependencies (`@minecraft/server` stable semver only).
   - **Zero** cheats (`Allow Cheats: ON`, `/give`, Creative mode).
   - **Zero** `player.json` / `client.player.json` overrides.
4. **Log `[ACHIEVEMENT-BLOCKER]` if Needed:** If any requested feature cannot work without disabling achievements, stop and emit:
   ```text
   [ACHIEVEMENT-BLOCKER]
   Feature: <Requested feature>
   Reason: <Exact reason it disables achievements>
   Impact: Implementing this as requested will disable Minecraft Bedrock achievements on the world.
   Achievement-Safe Alternatives:
     1. <Concrete stable BP/RP or stable Script API alternative>
     2. <Scope adjustment or fallback>
   Action Required: Choose an achievement-safe alternative to proceed, or re-scope this feature.
   ```
5. **Present the Final Plan & Pause:** Output the folder/namespace plan, packs & stable API versions, `min_engine_version` rationale, Achievement-Safety verdict, and planned file list—then stop and wait for user feedback before building.

## Common Mistakes

- ❌ **Starting to write files immediately** → ✅ **Stay strictly in planning** until the user says to build.
- ❌ **Asking 15 questions the user already answered** → ✅ **Acknowledge stated details** and ask only high-leverage missing questions with recommended defaults.
- ❌ **Ignoring achievement blockers until coding** → ✅ **Surface `[ACHIEVEMENT-BLOCKER]` upfront** with concrete achievement-safe alternatives.
