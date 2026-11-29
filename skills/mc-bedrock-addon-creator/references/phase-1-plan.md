# Stage 1: Interrogative Planning & Achievement-Safety Gate

Always complete this stage before creating add-on files (unless the user already provided an unambiguous, complete specification and approved the plan).

## 1. Interrogative Clarification Protocol (Especially for Vague Prompts)

**Do NOT guess or invent core gameplay details when a prompt is vague, brief, or hard to understand** (e.g., *"make a cool sword"*, *"add magic"*, *"improve farming"*, *"make survival harder"*). A vague prompt produces generic, broken, or misaligned add-ons.

Instead, act as a sharp game-design interviewer:
- **Stop and ask before building:** Pause after reading the request and ask structured, easy-to-answer questions grouped by topic.
- **Offer concrete options/defaults** where helpful so the user can pick quickly (e.g., *"Should it be crafted on a Crafting Table, smelted, or dropped by a mob? (Recommended: Crafting Table)"*).
- **Ask follow-up questions** if the user's reply still leaves critical ambiguities—do not rush to Stage 2 until you can describe the exact Survival experience without guessing.
- **Skip redundant questions:** If the user already specified a detail clearly, acknowledge it and ask only what is missing.

### Core Areas to Clarify

1. **Exact Gameplay & Mechanics:** What specifically happens in-game? What triggers it (right-click/use, sneaking, breaking a block, hitting a mob, passive aura, UI menu)? What are its limits, cooldowns, durability, or costs?
2. **Survival Obtainability & Balance:** How does a Survival player obtain it **without cheats** (crafting recipe ingredients, loot drop, villager trade, world interaction)? Should it feel vanilla-balanced or overpowered?
3. **Multiplayer & Edge Cases:** How should it behave with multiple players online (per-player cooldowns/storage, shared blocks, PvP/griefing protection)?
4. **Visuals, Audio & Polish:** Does it need custom textures, 3D geometry, particles, sounds, or UI forms, or lightweight vanilla-style assets?
5. **Creator Identity & Naming:** What lowercase `namespace` should JSON identifiers use (e.g., `myaddon` -> `myaddon:copper_lantern`), what `camelCase` folder name (`betterTorches`), and what author name should appear in manifests/docs?
6. **Minimum Target Version:** Does it rely on blocks, mobs, or stable Script APIs from a recent Bedrock update, or should it target the lowest stable achievement-friendly baseline (`[1, 21, 70]`)?

## 2. Achievement-Safety Gate (Mandatory Check)

Evaluate every requested feature against Bedrock's achievement rules:

| Feature / Mechanism | Achievement-Safe? | Notes |
| :--- | :---: | :--- |
| Standard BP + RP with `"metadata": { "product_type": "addon" }` | Yes | Required in both `BP/manifest.json` and `RP/manifest.json`. |
| Stable `@minecraft/server` & `@minecraft/server-ui` (non-`-beta`) | Yes | Use only released semver versions (e.g., `"1.16.0"` or `"2.0.0"`). |
| Custom items, blocks, entities, recipes, loot tables, spawn rules (stable schemas) | Yes | Must not require experimental toggles. |
| Custom Item/Block Components (stable Script API) | Yes | Preferred over vanilla overrides or tick loops. |
| Any `-beta` script module (`@minecraft/server` `*-beta`, `@minecraft/server-net`) | **NO** | Requires `Beta APIs` experiment -> disables achievements & breaks on updates. |
| Experimental toggles (`Holiday Creator Features`, `Upcoming Creator Features`, `Molang Features`, etc.) | **NO** | World experiment toggles disable achievements. |
| Mechanics requiring `/give`, `/function` via chat, `Allow Cheats: ON`, or Creative | **NO** | Cheats permanently disable achievements in Survival worlds. |

## 3. `[ACHIEVEMENT-BLOCKER]` Error Logging Format

If **any** requested feature cannot be implemented without disabling achievements, **stop before scaffolding** and output this exact structured block:

```text
[ACHIEVEMENT-BLOCKER]
Feature: <Name of the requested feature>
Reason: <Exact technical reason it disables achievements — e.g., requires Beta APIs / experimental toggle / cheats>
Impact: Implementing this as requested will disable Minecraft Bedrock achievements on the world.
Achievement-Safe Alternatives:
  1. <Concrete alternative using stable BP/RP or stable Script API>
  2. <Simpler fallback or scope adjustment>
Action Required: Choose an achievement-safe alternative to proceed, or confirm if you want to cancel/re-scope this feature.
```

Never silently enable experimental toggles or `-beta` APIs to "make it work."

## 4. Plan Summary Output

Before moving to Stage 2, present a concise plan covering:
- **Folder & Namespace:** `<camelCaseFolder>/` and `<namespace>:`
- **Packs & Modules:** BP / RP / stable Script API versions
- **Version Baseline:** `min_engine_version` and JSON `format_version` rationale
- **Achievement-Safety Verdict:** Confirmed 100% Achievement-Safe (or `[ACHIEVEMENT-BLOCKER]` logged)
- **File List:** Planned JSONs, scripts, textures/lang, `README.md`, and `CHANGELOG.md`
