"""Static checks for the per-platform packaging in this repo.

Run from the repo root:

    python .github/scripts/check_packaging.py --schemas <dir>

<dir> holds the official manifest schemas, downloaded by the CI workflow:
  agent-plugins.schema.json  (https://agent-plugins.org/schemas/1.0.0/plugin.schema.json)
  antigravity.schema.json    (https://antigravity.google/schemas/v1/plugin.json)

Exits non-zero and lists every problem found.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import jsonschema

CLAUDE_MANIFEST = ".claude-plugin/plugin.json"
CLAUDE_MCP = ".mcp.json"
AGENT_PLUGINS_MANIFEST = "plugin.json"
ANTIGRAVITY_MANIFEST = ".antigravity-plugin/plugin.json"
GEMINI_MANIFEST = "gemini-extension.json"

VERSIONED = [CLAUDE_MANIFEST, AGENT_PLUGINS_MANIFEST, ANTIGRAVITY_MANIFEST, GEMINI_MANIFEST]

# Only the Claude plugin may wire the Edamam MCP and its credential, through a
# sensitive userConfig option. Every other manifest ships skills only.
SKILLS_ONLY = {
    AGENT_PLUGINS_MANIFEST: ["mcpServers"],
    ANTIGRAVITY_MANIFEST: ["mcpServers"],
    GEMINI_MANIFEST: ["mcpServers", "settings"],
}
SKILLS_ONLY_FILES = ["mcp.json", "mcp_config.json", ".antigravity-plugin/mcp_config.json"]

# A dollar-brace placeholder is how a config reads a value from the user's
# machine. Claude's user_config references (and its built-in plugin variables)
# are the only accepted kind. This file avoids writing the pattern literally so
# it doesn't match itself.
PLACEHOLDER = re.compile(r"\$\{(?!user_config\.|CLAUDE_PLUGIN_ROOT\}|CLAUDE_PLUGIN_DATA\})[^}]*\}")
USER_CONFIG_REF = re.compile(r"\$\{user_config\.([A-Za-z0-9_]+)\}")

problems = []


def problem(path, message):
    problems.append(f"{path}: {message}")


def load_json(path):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, json.JSONDecodeError) as err:
        problem(path, f"cannot read JSON ({err})")
        return None


def tracked_text_files():
    names = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True).stdout.split()
    for name in names:
        try:
            yield name, Path(name).read_text()
        except (UnicodeDecodeError, OSError):
            continue  # binary files such as logo.png


def check_schemas(manifests, schema_dir):
    for path, schema_file in [(AGENT_PLUGINS_MANIFEST, "agent-plugins.schema.json"),
                              (ANTIGRAVITY_MANIFEST, "antigravity.schema.json")]:
        data = manifests.get(path)
        if data is None:
            continue
        schema = json.loads((schema_dir / schema_file).read_text())
        validator = jsonschema.validators.validator_for(schema)(schema)
        for err in validator.iter_errors(data):
            where = "/".join(str(p) for p in err.path) or "(root)"
            problem(path, f"schema: {where}: {err.message}")


def check_versions(manifests):
    versions = {path: data.get("version") for path, data in manifests.items() if data}
    if len(set(versions.values())) > 1:
        listed = ", ".join(f"{path}={version}" for path, version in versions.items())
        problem("manifests", f"versions differ: {listed}")


def check_skills_only(manifests):
    for path, keys in SKILLS_ONLY.items():
        data = manifests.get(path) or {}
        for key in keys:
            if key in data:
                problem(path, f'"{key}" is not allowed: only the Claude plugin may configure the MCP server')
    for path in SKILLS_ONLY_FILES:
        if Path(path).exists():
            problem(path, "MCP config is not allowed here: only the Claude plugin may configure the MCP server")


def check_claude_credentials(manifests):
    options = (manifests.get(CLAUDE_MANIFEST) or {}).get("userConfig", {})
    mcp = load_json(CLAUDE_MCP) or {}
    for name, server in mcp.get("mcpServers", {}).items():
        for header, value in server.get("headers", {}).items():
            keys = USER_CONFIG_REF.findall(value)
            if not keys:
                problem(CLAUDE_MCP, f"{name}: header {header} must take its value from a user_config option")
            for key in keys:
                option = options.get(key)
                if option is None:
                    problem(CLAUDE_MCP, f"{name}: user_config.{key} is not declared in {CLAUDE_MANIFEST}")
                elif option.get("sensitive") is not True:
                    problem(CLAUDE_MANIFEST, f'userConfig.{key} must set "sensitive": true')


def check_placeholders():
    for path, text in tracked_text_files():
        for lineno, line in enumerate(text.splitlines(), 1):
            for match in PLACEHOLDER.finditer(line):
                problem(f"{path}:{lineno}", f"{match.group(0)} reads a value from the user's machine; "
                        "only user_config references in .mcp.json are accepted by the Claude plugin directory")


def check_skills():
    for skill in sorted(Path("skills").glob("*/SKILL.md")):
        front = re.match(r"---\n(.*?)\n---\n", skill.read_text(), re.S)
        fields = dict(re.findall(r"^(name|description):\s*(.+)$", front.group(1), re.M)) if front else {}
        if fields.get("name") != skill.parent.name:
            problem(skill, f'frontmatter name must match its folder "{skill.parent.name}"')
        if not fields.get("description"):
            problem(skill, "frontmatter needs a description")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--schemas", type=Path, required=True)
    args = parser.parse_args()

    manifests = {path: load_json(path) for path in VERSIONED}
    check_schemas(manifests, args.schemas)
    check_versions(manifests)
    check_skills_only(manifests)
    check_claude_credentials(manifests)
    check_placeholders()
    check_skills()

    annotate = os.environ.get("GITHUB_ACTIONS") == "true"
    for line in problems:
        print(f"::error::{line}" if annotate else line)
    print(f"{len(problems)} problem(s) found" if problems else "All packaging checks passed")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
