<p align="center">
  <img src="assets/cover.jpg" alt="MC Bedrock Add-on Creator — AI Agent Skills for Minecraft Bedrock Edition" width="100%" />
</p>

<h1 align="center">MC Bedrock Add-on Creator</h1>

<p align="center">
  <strong>Achievement-friendly, update-resilient, cooperative AI agent skills for Minecraft Bedrock Edition add-ons.</strong>
</p>

<p align="center">
  <a href="https://github.com/rayvin04/mc-bedrock-addon-creator/actions/workflows/validate.yml">
    <img src="https://github.com/rayvin04/mc-bedrock-addon-creator/actions/workflows/validate.yml/badge.svg" alt="Validate Skills CI" />
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Edition-Minecraft%20Bedrock-10b981?style=for-the-badge" alt="Minecraft Bedrock" />
  <img src="https://img.shields.io/badge/Achievements-100%25%20Friendly-f59e0b?style=for-the-badge" alt="Achievement Friendly" />
  <img src="https://img.shields.io/badge/Experimental%20Toggles-None%20Required-38bdf8?style=for-the-badge" alt="No Experiments" />
  <img src="https://img.shields.io/badge/License-MIT-a855f7?style=for-the-badge" alt="MIT License" />
</p>

---

## What It Does

**MC Bedrock Add-on Creator** is an open-source suite of AI agent skills that standardizes how AI coding assistants (Antigravity, Claude Code, Codex, Cursor, and other Agent Skills-compatible tools) plan, build, audit, and cleanly rebuild **Minecraft Bedrock Edition** add-ons.

Instead of rushing into fragile code that breaks on the next Minecraft patch or silently disables Survival Achievements, these skills enforce a disciplined **Interrogative Plan → Achievement-Safe Build → Automated Audit** pipeline—complete with deterministic Python scaffolding and validation scripts.

<p align="center">
  <img src="assets/workflow.jpg" alt="How MC Bedrock Add-on Creator Works — Plan, Build, Audit, and Rebuild" width="100%" />
</p>

---

## Key Features

- **100% Achievement-Friendly by Default:** Enforces `"metadata": { "product_type": "addon" }` in both `BP` and `RP` manifests, forbids `-beta` Script APIs and experimental world toggles, and ensures every item/feature is obtainable in Survival with Cheats OFF.
- **Planning-Phase `[ACHIEVEMENT-BLOCKER]` Gate:** If an idea cannot work without disabling achievements, the agent stops *before* writing code, logs a structured `[ACHIEVEMENT-BLOCKER]` report, and proposes achievement-safe alternatives.
- **Interrogative Planning for Vague Prompts:** Never guesses when a request is broad or ambiguous (*"make a cool sword"*)—stops and interviews the creator on mechanics, Survival recipes, multiplayer edge cases, visuals, and namespace first.
- **Update-Resilient & Cooperative:** Uses only stable semver `@minecraft/server` / `@minecraft/server-ui` releases, pins the lowest necessary `min_engine_version` & `format_version`, and forbids `player.json` overrides so add-ons survive updates and stack cleanly with other packs.
- **Automated Scaffolding, Auditing & `.mcaddon` Packaging:** Includes optional Python 3 helper scripts (`scaffold_addon.py` and `validate_and_package.py`) to guarantee unique UUIDv4s, catch critical defects, and package ready-to-import `.mcaddon` files.
- **CurseForge, GitHub & Mojang EULA Ready:** Generates clean `README.md` + `CHANGELOG.md` templates with Mojang's official disclaimer, plus clean-room rebuild attribution rules so original creators are always respected.

---

## Included Skills

| Skill | Purpose | Standalone? |
| :--- | :--- | :---: |
| **`mc-bedrock-addon-creator`** | Full automated **Plan → Build → Audit → Package** workflow with all reference guides and Python helper scripts. | Primary |
| **`mc-bedrock-addon-plan`** | Stay in Stage 1 only—interrogate vague ideas, design Survival loops, and run the Achievement-Safety Gate without writing code yet. | Yes |
| **`mc-bedrock-addon-audit`** | Read-only defect-first audit for **any** existing Minecraft Bedrock add-on (checks achievements, `-beta`, `player.json`, UUIDs, scripts, and EULA). | Yes |
| **`mc-bedrock-addon-rebuild`** | Clean-room rebuild or reimagining of an existing add-on concept from scratch—upgraded to be achievement-friendly with **mandatory Original Creator Attribution**. | Yes |

---

## How to Install & Use

### Quick Install with `npx skills`

Install the entire suite into your project workspace *(recommended so it only activates in your Minecraft add-ons folder)*:

```bash
npx skills add rayvin04/mc-bedrock-addon-creator
```

Or install a single skill for a specific agent:

```bash
# Main automated creator skill
npx skills add rayvin04/mc-bedrock-addon-creator --skill mc-bedrock-addon-creator

# Audit any existing Bedrock add-on (e.g., for Claude Code)
npx skills add rayvin04/mc-bedrock-addon-creator --skill mc-bedrock-addon-audit --agent claude-code

# Planning & Achievement-Safety Gate only
npx skills add rayvin04/mc-bedrock-addon-creator --skill mc-bedrock-addon-plan

# Clean-room rebuild/reimagine skill
npx skills add rayvin04/mc-bedrock-addon-creator --skill mc-bedrock-addon-rebuild
```

> **Tip:** Add `--global` if you want the skills available across all workspaces, or omit `--global` to keep them scoped strictly to your Minecraft Bedrock add-ons workspace.

### Using the Skills

Once installed, your AI agent will **automatically apply** `mc-bedrock-addon-creator` whenever you ask to build a Minecraft Bedrock add-on—moving through **Plan → Build → Audit** automatically without requiring you to name each stage.

You can also invoke any companion skill explicitly when you only want one step:
- *"Use `mc-bedrock-addon-plan` to design a backpack add-on before writing code."*
- *"Use `mc-bedrock-addon-audit` to check why `myOldAddon/` disables achievements."*
- *"Use `mc-bedrock-addon-rebuild` to cleanly reimagine an old experimental tree-capitator concept so it works with Achievements ON."*

---

## Use Cases

- Building Survival-friendly Quality-of-Life (QoL) Bedrock add-ons for Realms and multiplayer servers without losing Achievements.
- Auditing downloaded or legacy Behavior/Resource Packs for missing `"product_type": "addon"`, `-beta` dependencies, or `player.json` conflicts.
- Standardizing folder layout (`camelCase` projects/scripts, lowercase `snake_case` Bedrock JSON IDs), CurseForge documentation, and `.mcaddon` releases across a team or multiple AI agents.
- Modernizing abandoned experimental add-on concepts via ethical, clean-room reimplementation with transparent creator credit.

---

## Example Walkthroughs

### 1. Interrogative Planning on a Vague Prompt
> **User:** *"Make a cool fire sword add-on for Bedrock."*
>
> **Agent (Stage 1 — Plan):** Instead of guessing and dumping generic files, the agent pauses and asks focused questions with recommended defaults:
> - **Trigger & Effect:** Should it ignite targets on hit (like Fire Aspect), shoot a fireball on right-click with a cooldown, or both? *(Recommended: ignite on hit + right-click flame dash on 8s cooldown)*
> - **Survival Recipe & Balance:** Mid-game (iron + blaze powder) or late-game (diamond + magma cream)?
> - **Identity:** What lowercase `namespace` (e.g., `embercraft`), `camelCase` folder (`emberBlade`), and author name should we use?

### 2. `[ACHIEVEMENT-BLOCKER]` Gate in Action
> **User:** *"Send a Discord webhook whenever a player finds diamonds."*
>
> **Agent (Stage 1 — Achievement-Safety Gate):**
> ```text
> [ACHIEVEMENT-BLOCKER]
> Feature: Outbound HTTP Discord webhook from inside Minecraft Bedrock
> Reason: Requires @minecraft/server-net (dedicated-server/experimental Beta APIs), which disables Achievements.
> Impact: Implementing this as requested will disable Minecraft Bedrock achievements on the world.
> Achievement-Safe Alternatives:
>   1. Broadcast an in-world server announcement + custom sound/particle celebration using stable @minecraft/server.
>   2. Store diamond milestones in dynamic properties and display a Survival leaderboard via stable @minecraft/server-ui.
> Action Required: Choose an achievement-safe alternative to proceed, or re-scope this feature.
> ```

---

## Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for our non-negotiable standards, local test commands, and pull request checklist.

---

## Repository Structure

```text
mc-bedrock-addon-creator/
├── assets/
│   ├── cover.jpg                         # Hero banner
│   └── workflow.jpg                      # 3-stage pipeline + rebuild graphic
├── skills/
│   ├── mc-bedrock-addon-creator/
│   │   ├── SKILL.md                      # Main orchestrator skill
│   │   ├── agents/openai.yaml            # UI metadata
│   │   ├── references/                   # Progressive-disclosure guides
│   │   │   ├── phase-1-plan.md
│   │   │   ├── phase-2-build.md
│   │   │   ├── phase-3-audit.md
│   │   │   ├── compatibility-and-eula.md
│   │   │   └── curseforge-and-docs.md
│   │   └── scripts/                      # Optional deterministic helpers
│   │       ├── scaffold_addon.py
│   │       └── validate_and_package.py
│   ├── mc-bedrock-addon-plan/
│   │   └── SKILL.md
│   ├── mc-bedrock-addon-audit/
│   │   └── SKILL.md
│   └── mc-bedrock-addon-rebuild/
│       └── SKILL.md
├── LICENSE
└── README.md
```

---

## Tags

`minecraft-bedrock` · `bedrock-addon` · `achievement-friendly` · `ai-agent-skills` · `claude-code` · `codex` · `antigravity` · `script-api` · `mcaddon` · `curseforge`

---

## License & Disclaimer

Licensed under the [MIT License](LICENSE).

> **NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.**
