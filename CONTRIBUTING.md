# Contributing to MC Bedrock Add-on Creator

Contributions, bug fixes, and improvements to the skill guides or Python helper scripts are welcome!

## Core Standards (Non-Negotiable)

Every change to this repository must preserve these five rules:

1. **Minecraft Bedrock Edition Only:** Do not add Java Edition mod/datapack instructions.
2. **Achievement-Friendly First:** Never recommend `-beta` script dependencies, experimental world toggles, or cheats. Keep `"metadata": { "product_type": "addon" }` required in both BP and RP manifests.
3. **Update-Resilient & Cooperative:** Keep `min_engine_version` and `format_version` at the lowest stable version needed, and never allow `player.json` / `client.player.json` overrides.
4. **Brand-Neutral & `camelCase`:** Keep all skills brand-neutral for public reuse. Use `camelCase` for add-on project folders and scripts, and lowercase `snake_case` for Bedrock JSON identifiers.
5. **Mojang Usage Guidelines & Attribution:** Never start skill or add-on names with `"Minecraft"`, keep Mojang's unofficial-product disclaimer intact, and preserve mandatory Original Creator Attribution in `mc-bedrock-addon-rebuild`.

## Local Testing Before Opening a PR

1. **Keep `SKILL.md` concise:** Move deep reference tables or templates into `skills/mc-bedrock-addon-creator/references/` rather than bloating `SKILL.md`.
2. **Test helper scripts locally:**
   ```bash
   python skills/mc-bedrock-addon-creator/scripts/scaffold_addon.py testPack --name "Test Pack" --namespace testpack --author "Tester" --with-scripts --output-dir /tmp
   python skills/mc-bedrock-addon-creator/scripts/validate_and_package.py /tmp/testPack
   ```
3. **Verify GitHub Actions CI passes:** Every PR runs `.github/workflows/validate.yml` to check `SKILL.md` frontmatter and run positive/negative script smoke tests.

## Pull Request Checklist

- [ ] No personal branding hardcoded into any skill.
- [ ] All standalone skills (`plan`, `audit`, `rebuild`) remain usable even when installed individually via `npx skills add ... --skill <name>`.
- [ ] Helper scripts pass both positive (`.mcaddon` build) and negative (`player.json` / `-beta` rejection) checks.
- [ ] Documentation stays clear, concise, and free of Mojang trademark violations.

---
*NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.*
