# CurseForge & GitHub Documentation Guide

Follow CurseForge and GitHub best practices so every add-on is immediately publishable, clear for mobile/console/PC Bedrock players, and easy to maintain.

## Key Rules
- **Keep version history out of `README.md`:** Put release notes in `CHANGELOG.md` (and CurseForge's native Changelog tab) so the main overview stays clean and evergreen.
- **Lead with Achievement-Friendly & No-Experiments status:** Bedrock players check this first.
- **State tested & minimum Bedrock versions clearly.**
- **Include Mojang's official disclaimer** at the bottom of `README.md`.
- **Use clear English headings, bullet points, and callouts**—avoid walls of text.

## Standard `README.md` Template

```markdown
# <Add-on Display Name>

> **Achievement-Friendly** | **No Experimental Toggles Required** | **Minecraft Bedrock Edition**

## Overview
<2–3 concise sentences explaining what the add-on adds and why it fits naturally into Survival gameplay.>

## Compatibility & Requirements
- **Edition:** Minecraft Bedrock Edition only (not Java Edition)
- **Minimum Game Version:** `1.21.70+` *(update if higher version is required and explain why)*
- **Achievements:** **Enabled** (uses `"product_type": "addon"`, zero experimental toggles, zero cheats)
- **Multiplayer & Realms:** Supported (cooperative design; does not modify `player.json`)

## Key Features
- **<Feature 1>:** <Short description>
- **<Feature 2>:** <Short description>
- **<Feature 3>:** <Short description>

## How to Obtain in Survival
<Explain crafting recipes, loot drops, trades, or interactions so players know how to use it without Creative/cheats.>

## Installation
1. Download the `.mcaddon` file from the Releases / Files tab.
2. Open the `.mcaddon` file to automatically import it into Minecraft Bedrock.
3. Edit your world settings and activate **both** the Behavior Pack and Resource Pack.
4. Keep **Cheats OFF** and **Experimental Toggles OFF** to preserve Achievements, then play!

## Showcase
<!-- Add 3–5 high-resolution screenshots or short GIFs of items, crafting recipes, and in-game behavior. Feature the best image as the CurseForge thumbnail. -->

## Credits & License
- **Author:** <Author Name>
- **License:** <e.g., MIT / All Rights Reserved / CC BY-NC-SA 4.0>
<!-- If this is a rebuild/reimagining of an existing add-on, include the required Original Creator Attribution section here. -->

---
*NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.*
```

## Standard `CHANGELOG.md` Template

```markdown
# Changelog

All notable changes to **<Add-on Display Name>** are documented in this file.

## [1.0.0] - YYYY-MM-DD
### Added
- Initial achievement-friendly release for Minecraft Bedrock Edition.
- <List key items, blocks, entities, or script mechanics.>
```
