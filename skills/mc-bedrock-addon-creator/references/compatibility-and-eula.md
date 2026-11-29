# Compatibility, Versioning & EULA Reference

## 1. Version Resilience Strategy

Minecraft Bedrock preserves backward compatibility (older add-ons running on newer game versions) through explicit version contracts, while **never** guaranteeing forward compatibility (new engine features on older game versions).

### Choosing `min_engine_version`
- **Baseline for achievement-friendly BP/RP add-ons:** `[1, 21, 70]` (when `"product_type": "addon"` achievement preservation rolled out cleanly for Bedrock add-ons).
- **Pure Resource Packs (textures/audio/UI only):** May use an even lower `min_engine_version` (e.g., `[1, 20, 0]`) so older clients can load them.
- **Newer features:** Only raise `min_engine_version` when the add-on actually depends on a block, item, entity, or stable Script API introduced in a newer release—and document *why* in `README.md`.

### Choosing `format_version` (Per JSON File)
- `manifest.json`: Always integer `2`.
- Entity/item/block/recipe/loot-table JSONs: Use the **lowest stable `format_version`** that supports the components in that file. Bedrock's legacy parsers will continue reading older stable `format_version` files across future game updates.

### Stable Scripting API Contract
- **Always use stable semver** (e.g., `"1.16.0"`, `"1.17.0"`, `"2.0.0"` depending on the target `min_engine_version`).
- **Never use `-beta`** (e.g., `"1.18.0-beta"`, `"2.0.0-beta"`). Beta modules:
  1. Require the `Beta APIs` experimental toggle (disables achievements).
  2. Break on **every** minor Minecraft update, violating update resilience.
- Within a major version (`1.x` or `2.x`), Mojang's semver contract guarantees minor updates are additive and non-breaking.

## 2. Cooperative Add-on Architecture

Design every add-on so players can stack it with other add-ons without conflicts:

1. **Never override `player.json` or `client.player.json`.** Use Script API events (`playerSpawn`, `itemUse`, `entityHurt`, etc.) and Custom Components instead.
2. **Avoid overriding vanilla behavior files** (vanilla mobs, vanilla blocks, vanilla loot tables) unless the add-on's entire purpose is modifying that specific vanilla behavior—and if unavoidable, document the conflict clearly in `README.md`.
3. **Namespace everything:**
   - Identifiers: `<namespace>:item_name`
   - Dynamic properties: `<namespace>:camelCaseKey`
   - Entity tags & scoreboard objectives: `<namespace>:camelCaseTag`
   - Texture short names & sound definitions: `<namespace>.texture_name` / `<namespace>.sound_name`
4. **Multiplayer-safe scripts:**
   - Never store global singleton player state. Key maps/sets by `player.id`.
   - Subscribe to `world.afterEvents.playerLeave` to delete per-player entries and prevent memory leaks.
   - Prefer event listeners and Custom Components over global `system.runInterval` loops.

## 3. Minecraft Usage Guidelines & EULA Checklist

All add-ons and public skills must respect Mojang's official Usage Guidelines:

- **Naming:** Never use `"Minecraft"` as the first or primary brand word of an add-on, repo, or tool. Use it only descriptively (*"an add-on for Minecraft Bedrock Edition"*).
- **Mandatory Disclaimer:** Include prominently in `README.md`:
  > `NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.`
- **Originality & IP:** Only include original or permissively licensed textures, models, sounds, and code. Do not copy vanilla Mojang assets directly into packs or use copyrighted third-party franchises without permission.
- **No Prohibited Content:** No adult/explicit content, simulated gambling/paid loot boxes, hate speech, or pay-to-win server monetization hooks.
- **Safe Code:** No infinite spawn loops, intentional lag/crash scripts, or hidden destructive commands.
