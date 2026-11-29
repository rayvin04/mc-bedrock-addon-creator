#!/usr/bin/env python3
"""Scaffold a standardized, achievement-friendly Minecraft Bedrock Edition add-on.

Creates a camelCase add-on folder containing linked BP/ and RP/ packs with fresh
UUIDv4s, "product_type": "addon", optional stable Script API boilerplate, and
CurseForge/GitHub-ready documentation.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
import uuid
from pathlib import Path


CAMEL_CASE_RE = re.compile(r"^[a-z][a-zA-Z0-9]*$")
NAMESPACE_RE = re.compile(r"^[a-z][a-z0-9_]{1,31}$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")


def parse_version(version_str: str) -> list[int]:
    if not SEMVER_RE.match(version_str):
        raise ValueError(f"Expected X.Y.Z version format, got: {version_str!r}")
    return [int(part) for part in version_str.split(".")]


def write_json(path: Path, data: dict | list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scaffold an achievement-friendly Minecraft Bedrock add-on."
    )
    parser.add_argument(
        "folder",
        help="Add-on subfolder name in camelCase (e.g., betterTorches)",
    )
    parser.add_argument(
        "--name",
        required=True,
        help="Human-readable add-on display name (do not start with 'Minecraft')",
    )
    parser.add_argument(
        "--namespace",
        required=True,
        help="Lowercase identifier namespace (e.g., myaddon)",
    )
    parser.add_argument(
        "--author",
        default="Community Creator",
        help="Creator/author name for manifests and documentation",
    )
    parser.add_argument(
        "--description",
        default="An achievement-friendly, cooperative add-on for Minecraft Bedrock Edition.",
        help="Short pack description",
    )
    parser.add_argument(
        "--min-engine",
        default="1.21.70",
        help="Minimum Bedrock engine version (default: 1.21.70)",
    )
    parser.add_argument(
        "--with-scripts",
        action="store_true",
        help="Include stable @minecraft/server script module and BP/scripts/main.js",
    )
    parser.add_argument(
        "--script-server-version",
        default="1.16.0",
        help="Stable @minecraft/server version (default: 1.16.0; -beta forbidden)",
    )
    parser.add_argument(
        "--bp-only",
        action="store_true",
        help="Create only a Behavior Pack (no RP)",
    )
    parser.add_argument(
        "--rp-only",
        action="store_true",
        help="Create only a Resource Pack (no BP)",
    )
    parser.add_argument(
        "--output-dir",
        default=".",
        help="Parent directory where the add-on folder will be created (default: current directory)",
    )

    args = parser.parse_args()

    if args.bp_only and args.rp_only:
        print("[ERROR] Cannot pass both --bp-only and --rp-only.", file=sys.stderr)
        return 1

    if not CAMEL_CASE_RE.match(args.folder):
        print(
            f"[WARNING] Folder name {args.folder!r} is not strict camelCase (expected e.g. 'betterTorches')."
        )

    if args.name.strip().lower().startswith("minecraft"):
        print(
            "[ERROR] Do not start the add-on name with 'Minecraft' (Mojang Usage Guidelines).",
            file=sys.stderr,
        )
        return 1

    if not NAMESPACE_RE.match(args.namespace) or args.namespace == "minecraft":
        print(
            "[ERROR] Namespace must be 2-32 lowercase letters/digits/underscores, "
            "start with a letter, and must not be 'minecraft'.",
            file=sys.stderr,
        )
        return 1

    if "-beta" in args.script_server_version.lower():
        print(
            "[ERROR] -beta script versions are forbidden (they disable achievements and break on updates).",
            file=sys.stderr,
        )
        return 1

    try:
        min_engine = parse_version(args.min_engine)
        if args.with_scripts:
            parse_version(args.script_server_version)
    except ValueError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    addon_dir = Path(args.output_dir).resolve() / args.folder
    if addon_dir.exists() and any(addon_dir.iterdir()):
        print(
            f"[ERROR] Target directory already exists and is not empty: {addon_dir}",
            file=sys.stderr,
        )
        return 1

    include_bp = not args.rp_only
    include_rp = not args.bp_only

    bp_header_uuid = str(uuid.uuid4())
    rp_header_uuid = str(uuid.uuid4())
    pack_version = [1, 0, 0]

    addon_dir.mkdir(parents=True, exist_ok=True)

    if include_bp:
        bp_modules: list[dict] = [
            {
                "description": f"{args.name} behavior data",
                "type": "data",
                "uuid": str(uuid.uuid4()),
                "version": pack_version,
            }
        ]
        bp_dependencies: list[dict] = []

        if include_rp:
            bp_dependencies.append({"uuid": rp_header_uuid, "version": pack_version})

        if args.with_scripts:
            bp_modules.append(
                {
                    "description": f"{args.name} stable script module",
                    "type": "script",
                    "language": "javascript",
                    "uuid": str(uuid.uuid4()),
                    "version": pack_version,
                    "entry": "scripts/main.js",
                }
            )
            bp_dependencies.append(
                {
                    "module_name": "@minecraft/server",
                    "version": args.script_server_version,
                }
            )

        bp_manifest = {
            "format_version": 2,
            "header": {
                "name": f"{args.name} (BP)",
                "description": args.description,
                "uuid": bp_header_uuid,
                "version": pack_version,
                "min_engine_version": min_engine,
            },
            "modules": bp_modules,
            "metadata": {
                "authors": [args.author],
                "product_type": "addon",
            },
        }
        if bp_dependencies:
            bp_manifest["dependencies"] = bp_dependencies

        write_json(addon_dir / "BP" / "manifest.json", bp_manifest)

        if args.with_scripts:
            main_js = addon_dir / "BP" / "scripts" / "main.js"
            main_js.parent.mkdir(parents=True, exist_ok=True)
            main_js.write_text(
                "// Achievement-friendly, cooperative Bedrock script entrypoint.\n"
                "// Uses stable @minecraft/server APIs only (no -beta modules).\n\n"
                'import { world } from "@minecraft/server";\n\n'
                f'const NAMESPACE = "{args.namespace}";\n'
                "const activePlayers = new Set();\n\n"
                "world.afterEvents.playerSpawn.subscribe((event) => {\n"
                "  if (event.initialSpawn) {\n"
                "    activePlayers.add(event.player.id);\n"
                "  }\n"
                "});\n\n"
                "world.afterEvents.playerLeave.subscribe((event) => {\n"
                "  activePlayers.delete(event.playerId);\n"
                "});\n",
                encoding="utf-8",
            )

    if include_rp:
        rp_manifest: dict = {
            "format_version": 2,
            "header": {
                "name": f"{args.name} (RP)",
                "description": args.description,
                "uuid": rp_header_uuid,
                "version": pack_version,
                "min_engine_version": min_engine,
            },
            "modules": [
                {
                    "description": f"{args.name} resources",
                    "type": "resources",
                    "uuid": str(uuid.uuid4()),
                    "version": pack_version,
                }
            ],
            "metadata": {
                "authors": [args.author],
                "product_type": "addon",
            },
        }
        if include_bp:
            rp_manifest["dependencies"] = [
                {"uuid": bp_header_uuid, "version": pack_version}
            ]

        write_json(addon_dir / "RP" / "manifest.json", rp_manifest)
        write_json(addon_dir / "RP" / "texts" / "languages.json", ["en_US"])

        lang_file = addon_dir / "RP" / "texts" / "en_US.lang"
        lang_file.write_text(
            f"pack.name={args.name}\n"
            f"pack.description={args.description}\n",
            encoding="utf-8",
        )

    today = datetime.date.today().isoformat()
    packs_note = (
        "both the Behavior Pack and Resource Pack"
        if (include_bp and include_rp)
        else ("the Behavior Pack" if include_bp else "the Resource Pack")
    )

    readme_content = f"""# {args.name}

> **Achievement-Friendly** | **No Experimental Toggles Required** | **Minecraft Bedrock Edition**

## Overview
{args.description}

## Compatibility & Requirements
- **Edition:** Minecraft Bedrock Edition only (not Java Edition)
- **Minimum Game Version:** `{args.min_engine}+`
- **Achievements:** **Enabled** (`"product_type": "addon"`, zero experimental toggles, zero cheats)
- **Multiplayer & Realms:** Supported (cooperative design; does not override `player.json`)
- **Namespace:** `{args.namespace}:`

## Key Features
- Describe key features here.

## How to Obtain in Survival
- Describe Survival crafting recipes, loot drops, trades, or interactions here.

## Installation
1. Download `{args.folder}.mcaddon` from the Releases / Files tab.
2. Open the `.mcaddon` file to automatically import it into Minecraft Bedrock.
3. Edit your world settings and activate {packs_note}.
4. Keep **Cheats OFF** and **Experimental Toggles OFF** to preserve Achievements.

## Showcase
<!-- Add 3-5 screenshots or GIFs showcasing gameplay and recipes. -->

## Credits & License
- **Author:** {args.author}
- **License:** MIT (update if using another license)

---
*NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.*
"""

    changelog_content = f"""# Changelog

All notable changes to **{args.name}** are documented in this file.

## [1.0.0] - {today}
### Added
- Initial achievement-friendly release for Minecraft Bedrock Edition (`{args.min_engine}+`).
"""

    (addon_dir / "README.md").write_text(readme_content, encoding="utf-8")
    (addon_dir / "CHANGELOG.md").write_text(changelog_content, encoding="utf-8")

    print(f"[OK] Scaffolded Bedrock add-on at: {addon_dir}")
    if include_bp:
        print(f"     BP UUID: {bp_header_uuid}")
    if include_rp:
        print(f"     RP UUID: {rp_header_uuid}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
