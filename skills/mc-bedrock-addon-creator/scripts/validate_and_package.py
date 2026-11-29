#!/usr/bin/env python3
"""Audit a Minecraft Bedrock Edition add-on and optionally package it into .mcaddon.

Works on add-ons created by mc-bedrock-addon-creator as well as any existing Bedrock
add-on directory containing BP/RP manifest.json files.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path


UUID_RE = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
)
LEGACY_SCRIPT_IMPORT_RE = re.compile(r"""from\s+["']mojang-[a-z-]+["']""")
FAST_INTERVAL_RE = re.compile(r"system\.runInterval\s*\([^)]*,\s*1\s*\)")
IGNORED_FILES = {".DS_Store", "Thumbs.db", "desktop.ini"}


class AuditReport:
    def __init__(self) -> None:
        self.critical: list[str] = []
        self.warnings: list[str] = []
        self.info: list[str] = []

    def add_critical(self, msg: str) -> None:
        self.critical.append(msg)

    def add_warning(self, msg: str) -> None:
        self.warnings.append(msg)

    def add_info(self, msg: str) -> None:
        self.info.append(msg)

    def print_summary(self) -> None:
        print("\n=== Bedrock Add-on Audit Report ===")
        if self.critical:
            print(f"\n[CRITICAL] ({len(self.critical)}) - Must Fix:")
            for item in self.critical:
                print(f"  - {item}")
        if self.warnings:
            print(f"\n[WARNING] ({len(self.warnings)}) - Should Review:")
            for item in self.warnings:
                print(f"  - {item}")
        if self.info:
            print(f"\n[INFO] ({len(self.info)}):")
            for item in self.info:
                print(f"  - {item}")
        if not self.critical and not self.warnings:
            print("\n[PASS] No critical issues or warnings found.")
        elif not self.critical:
            print("\n[PASS WITH WARNINGS] Zero critical issues; review warnings above.")
        else:
            print("\n[FAIL] Resolve all CRITICAL issues before publishing or packaging.")


def find_packs(root: Path) -> list[Path]:
    """Locate pack directories containing manifest.json (ignoring dist/)."""
    packs: list[Path] = []
    if (root / "manifest.json").is_file():
        return [root]
    for manifest in sorted(root.rglob("manifest.json")):
        if "dist" in manifest.relative_to(root).parts:
            continue
        packs.append(manifest.parent)
    return packs


def audit_pack(pack_dir: Path, root: Path, seen_uuids: dict[str, str], report: AuditReport) -> None:
    rel_pack = pack_dir.relative_to(root) if pack_dir != root else Path(".")
    manifest_path = pack_dir / "manifest.json"

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        report.add_critical(f"{rel_pack}/manifest.json: Invalid JSON ({exc})")
        return

    if manifest.get("format_version") != 2:
        report.add_warning(
            f"{rel_pack}/manifest.json: format_version is {manifest.get('format_version')!r} (expected 2)."
        )

    header = manifest.get("header", {})
    pack_name = header.get("name", "")
    if isinstance(pack_name, str) and pack_name.strip().lower().startswith("minecraft"):
        report.add_warning(
            f"{rel_pack}/manifest.json: header.name starts with 'Minecraft' (check Mojang Usage Guidelines)."
        )

    # Check UUID uniqueness and format
    def register_uuid(uid: object, label: str) -> None:
        if not isinstance(uid, str) or not UUID_RE.match(uid):
            report.add_critical(f"{rel_pack}/manifest.json: Invalid UUID at {label}: {uid!r}")
            return
        lower = uid.lower()
        if lower in seen_uuids:
            report.add_critical(
                f"{rel_pack}/manifest.json: Duplicate UUID {uid} at {label} (already used in {seen_uuids[lower]})."
            )
        else:
            seen_uuids[lower] = f"{rel_pack}:{label}"

    register_uuid(header.get("uuid"), "header.uuid")

    # Achievement-safety check: metadata.product_type == "addon"
    metadata = manifest.get("metadata", {})
    if not isinstance(metadata, dict) or metadata.get("product_type") != "addon":
        report.add_critical(
            f'{rel_pack}/manifest.json: Missing "metadata": {{ "product_type": "addon" }} '
            "(required in Bedrock 1.21.70+ to keep Achievements enabled)."
        )

    # Check min_engine_version
    min_engine = header.get("min_engine_version")
    if not (isinstance(min_engine, list) and len(min_engine) == 3 and all(isinstance(x, int) for x in min_engine)):
        report.add_warning(
            f"{rel_pack}/manifest.json: Missing or invalid header.min_engine_version ({min_engine!r})."
        )
    else:
        report.add_info(f"{rel_pack}: min_engine_version = {min_engine}")

    # Check modules and script entries
    modules = manifest.get("modules", [])
    is_rp = False
    for idx, mod in enumerate(modules):
        register_uuid(mod.get("uuid"), f"modules[{idx}].uuid")
        mod_type = mod.get("type")
        if mod_type == "resources":
            is_rp = True
        if mod_type == "script":
            entry = mod.get("entry")
            if not entry or not (pack_dir / entry).is_file():
                report.add_critical(
                    f"{rel_pack}/manifest.json: Script entry {entry!r} does not exist."
                )

    # Check dependencies for -beta
    for dep in manifest.get("dependencies", []):
        version = dep.get("version")
        mod_name = dep.get("module_name")
        if isinstance(version, str) and "beta" in version.lower():
            report.add_critical(
                f"{rel_pack}/manifest.json: Forbidden -beta dependency {mod_name}@{version} "
                "(disables achievements and breaks on game updates)."
            )
        if mod_name == "@minecraft/server-net":
            report.add_critical(
                f"{rel_pack}/manifest.json: {mod_name} is server-only/experimental and not achievement-safe."
            )

    # Check for forbidden player.json / client.player.json overrides
    for forbidden in [
        pack_dir / "entities" / "player.json",
        pack_dir / "entity" / "player.entity.json",
        pack_dir / "entity" / "client.player.json",
    ]:
        if forbidden.is_file():
            report.add_critical(
                f"{forbidden.relative_to(root)}: Overriding player entity breaks cooperative add-on compatibility."
            )

    # Validate all JSON files in the pack
    for json_file in pack_dir.rglob("*.json"):
        if json_file == manifest_path:
            continue
        try:
            data = json.loads(json_file.read_text(encoding="utf-8"))
        except Exception as exc:
            report.add_critical(f"{json_file.relative_to(root)}: Invalid JSON ({exc})")
            continue

        # Check custom identifiers in blocks/items/entities
        if isinstance(data, dict):
            for key in ("minecraft:block", "minecraft:item", "minecraft:entity"):
                section = data.get(key)
                if isinstance(section, dict):
                    ident = section.get("description", {}).get("identifier")
                    if isinstance(ident, str):
                        if ":" not in ident:
                            report.add_warning(
                                f"{json_file.relative_to(root)}: Identifier {ident!r} is missing a namespace."
                            )
                        elif ident.startswith("minecraft:"):
                            report.add_warning(
                                f"{json_file.relative_to(root)}: Uses 'minecraft:' namespace ({ident}); "
                                "avoid overriding vanilla definitions when possible."
                            )
                        elif ident != ident.lower():
                            report.add_warning(
                                f"{json_file.relative_to(root)}: Identifier {ident!r} contains uppercase letters; "
                                "Bedrock JSON identifiers should be lowercase."
                            )

    # Inspect JS scripts for common pitfalls
    for js_file in pack_dir.rglob("*.js"):
        text = js_file.read_text(encoding="utf-8", errors="replace")
        if LEGACY_SCRIPT_IMPORT_RE.search(text):
            report.add_critical(
                f"{js_file.relative_to(root)}: Uses legacy 'mojang-*' script import; migrate to stable '@minecraft/server'."
            )
        if FAST_INTERVAL_RE.search(text):
            report.add_warning(
                f"{js_file.relative_to(root)}: Uses system.runInterval(..., 1); prefer event listeners or Custom Components for performance."
            )

    # Check RP localization
    if is_rp:
        if not (pack_dir / "texts" / "languages.json").is_file():
            report.add_warning(f"{rel_pack}: Missing texts/languages.json.")
        if not (pack_dir / "texts" / "en_US.lang").is_file():
            report.add_warning(f"{rel_pack}: Missing texts/en_US.lang.")


def audit_docs(root: Path, report: AuditReport) -> None:
    readme = root / "README.md"
    changelog = root / "CHANGELOG.md"
    if not readme.is_file():
        report.add_warning("Missing README.md (recommended for CurseForge & GitHub).")
    else:
        content = readme.read_text(encoding="utf-8", errors="replace")
        if "NOT AN OFFICIAL MINECRAFT" not in content.upper():
            report.add_warning(
                "README.md is missing Mojang's official unofficial-product disclaimer."
            )
    if not changelog.is_file():
        report.add_warning("Missing CHANGELOG.md (keeps version history out of CurseForge overview).")


def package_mcaddon(root: Path, packs: list[Path], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for pack in packs:
            pack_prefix = pack.name if pack != root else root.name
            for file_path in sorted(pack.rglob("*")):
                if not file_path.is_file() or file_path.name in IGNORED_FILES:
                    continue
                arcname = Path(pack_prefix) / file_path.relative_to(pack)
                zf.write(file_path, arcname.as_posix())


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit a Minecraft Bedrock add-on and package into .mcaddon."
    )
    parser.add_argument("addon_dir", help="Path to the add-on folder")
    parser.add_argument(
        "--no-package",
        action="store_true",
        help="Run audit checks only without generating a .mcaddon archive",
    )
    parser.add_argument(
        "--output",
        help="Custom output path for the .mcaddon file (default: <addon_dir>/dist/<name>.mcaddon)",
    )
    args = parser.parse_args()

    root = Path(args.addon_dir).resolve()
    if not root.is_dir():
        print(f"[ERROR] Directory not found: {root}", file=sys.stderr)
        return 1

    report = AuditReport()
    packs = find_packs(root)
    if not packs:
        report.add_critical("No manifest.json found anywhere in the target directory.")
        report.print_summary()
        return 1

    seen_uuids: dict[str, str] = {}
    pack_deps: dict[str, set[str]] = {}
    pack_labels: dict[str, str] = {}

    for pack in packs:
        audit_pack(pack, root, seen_uuids, report)
        try:
            m = json.loads((pack / "manifest.json").read_text(encoding="utf-8"))
            h_uuid = str(m.get("header", {}).get("uuid", "")).lower()
            if h_uuid:
                pack_labels[h_uuid] = str(pack.relative_to(root) if pack != root else ".")
                pack_deps[h_uuid] = {
                    str(d.get("uuid", "")).lower()
                    for d in m.get("dependencies", [])
                    if isinstance(d, dict) and d.get("uuid")
                }
        except Exception:
            pass

    # Detect circular BP <-> RP manifest dependencies
    reported_cycles: set[tuple[str, str]] = set()
    for a, deps_a in pack_deps.items():
        for b in deps_a:
            if a in pack_deps.get(b, set()):
                pair = tuple(sorted((a, b)))
                if pair not in reported_cycles:
                    reported_cycles.add(pair)
                    report.add_critical(
                        f"Circular manifest dependency detected between {pack_labels.get(a, a)} and "
                        f"{pack_labels.get(b, b)}: only BP should depend on RP (remove RP -> BP dependency)."
                    )

    audit_docs(root, report)
    report.print_summary()

    if report.critical:
        return 1

    if not args.no_package:
        out_file = (
            Path(args.output).resolve()
            if args.output
            else root / "dist" / f"{root.name}.mcaddon"
        )
        package_mcaddon(root, packs, out_file)
        print(f"\n[OK] Packaged add-on: {out_file}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
