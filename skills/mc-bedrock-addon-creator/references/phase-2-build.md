# Stage 2: Build & Document

Execute this stage once Stage 1 is clear and achievement-safe.

## 1. Workspace Layout

Each add-on lives in its own `camelCase` subfolder inside the master workspace:

```text
<master-workspace>/
└── <addonFolderName>/          # camelCase, e.g. betterTorches/
    ├── BP/                     # Behavior Pack
    │   ├── manifest.json
    │   ├── pack_icon.png       # 128x128 or 256x256 original icon
    │   ├── blocks/
    │   ├── items/
    │   ├── entities/
    │   ├── recipes/
    │   ├── loot_tables/
    │   └── scripts/            # Only if Scripting API is used
    │       └── main.js
    ├── RP/                     # Resource Pack (if visuals/audio/UI are needed)
    │   ├── manifest.json
    │   ├── pack_icon.png
    │   ├── texts/
    │   │   ├── languages.json
    │   │   └── en_US.lang
    │   └── textures/
    │       ├── item_texture.json
    │       └── terrain_texture.json
    ├── README.md               # CurseForge & GitHub ready
    ├── CHANGELOG.md            # Version history (kept separate from README)
    └── dist/                   # Output folder for packaged .mcaddon
```

Create only the subdirectories the add-on actually uses—do not leave empty placeholder folders.

## 2. Scaffold First

Prefer the bundled script to avoid duplicate UUIDs or manifest typos:

```bash
python .agents/skills/mc-bedrock-addon-creator/scripts/scaffold_addon.py <addonFolderName> --name "<Display Name>" --namespace <namespace> --author "<Author>" [--with-scripts] [--min-engine 1.21.70]
```

If Python is unavailable, create the manifests manually following these invariants:
- Generate **fresh, unique UUIDv4s** for every `header.uuid` and `modules[].uuid`.
- Link `BP` -> `RP` **one-way only** in `BP/manifest.json` `dependencies` using matching UUID and `version` (never add `RP` -> `BP`, which creates a circular dependency hang in Bedrock).
- Include `"metadata": { "product_type": "addon", "authors": ["<Author>"] }` in **both** `BP/manifest.json` and `RP/manifest.json`.
- Never add `-beta` to any script dependency version.

## 3. Implementation Rules

### Naming Conventions
- **Project folder:** `camelCase` (e.g., `betterTorches`)
- **Script files & code:** `camelCase` (e.g., `scripts/torchLogic.js`, `handleTorchPlace()`, `playerStateMap`)
- **Dynamic property keys & tags:** `<namespace>:<camelCaseKey>` (e.g., `myaddon:torchCount`)
- **Bedrock JSON identifiers:** lowercase `snake_case` with namespace (e.g., `myaddon:copper_lantern`). Bedrock's schema parser expects lowercase identifiers.
- **Localization keys:** Always define human-readable names in `RP/texts/en_US.lang` (e.g., `item.myaddon:copper_lantern=Copper Lantern`, `tile.myaddon:copper_lantern.name=Copper Lantern`).

### Survival-First & Cooperative Implementation
- Provide a Survival acquisition path (crafting recipe, loot table, trade, or stable script interaction) for every custom item/block.
- Prefer **Custom Components** and event listeners (`world.afterEvents`, `world.beforeEvents`) over continuous `system.runInterval` loops.
- Isolate multiplayer state by `player.id` and clean up tracked state on `world.afterEvents.playerLeave`.
- Never create `BP/entities/player.json` or `RP/entity/player.entity.json`.

### Documentation
- Populate `README.md` and `CHANGELOG.md` using [curseforge-and-docs.md](curseforge-and-docs.md) before proceeding to Stage 3.
