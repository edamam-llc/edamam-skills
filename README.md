# edamam-skills

Portable **agent skills** for [Edamam](https://www.edamam.com)'s food & nutrition services, shipped
as a monorepo. Skills follow the [Agent Skills open standard](https://agentskills.io), so the same
top-level [`skills/`](skills/) library works across Claude Code, GitHub Copilot, OpenAI Codex and
ChatGPT, Kiro, Grok Build (formerly Cursor), Antigravity, Gemini CLI, Hermes Agent, OpenClaw, and
other compatible agents. They fetch data through Edamam's hosted **MCP server**.

Packaging is thin: the repo is simultaneously a Claude Code **plugin marketplace**, an
[Agent Plugins](https://agent-plugins.org) package, a Grok Build plugin, an Antigravity plugin, and
a Gemini CLI **extension**, all wrapping the one shared `skills/` folder.

## Skills

| Skill | Folder | What it does |
| --- | --- | --- |
| Barcode food lookup | [`skills/edamam-barcode-lookup/`](skills/edamam-barcode-lookup/SKILL.md) | Type or photograph a product barcode (UPC/EAN) and get calories, macros, and full nutrition from Edamam. |

## Process
Lookups send the barcode digits and your Edamam API key to `https://mcp.edamam.com/mcp/food`; nutrition data comes back from there. 

## Install

| Agent | What the install gives you | Edamam MCP |
| --- | --- | --- |
| [Claude Code](#claude-code--plugin-recommended) | skills + MCP | configured by the plugin; you enter your credentials in a secure prompt |
| [GitHub Copilot (CLI & VS Code)](#github-copilot-cli--vs-code--plugin) | skills | [connect it yourself](#2-connect-the-edamam-mcp) |
| [OpenAI Codex & ChatGPT](#openai-codex--chatgpt--plugin) | skills | [connect it yourself](#2-connect-the-edamam-mcp) |
| [Kiro](#kiro--power) | skills | [connect it yourself](#2-connect-the-edamam-mcp) |
| [Grok Build (formerly Cursor)](#grok-build-formerly-cursor--plugin) | skills | [connect it yourself](#2-connect-the-edamam-mcp) |
| [Antigravity CLI](#antigravity-cli--plugin) | skills | [connect it yourself](#2-connect-the-edamam-mcp) |
| [Gemini CLI](#gemini-cli--extension) | skills | [connect it yourself](#2-connect-the-edamam-mcp) |
| [Hermes Agent](#hermes-agent--plugin) | skills | [connect it yourself](#2-connect-the-edamam-mcp) |
| [OpenClaw](#openclaw--plugin) | skills | [connect it yourself](#2-connect-the-edamam-mcp) |

Only Claude Code lets a plugin prompt for and securely store an API key for its MCP server. On the
other agents the plugin installs the skills, and you add the Edamam MCP to your own agent settings
once.

### Claude Code — plugin (recommended)

This repo is a Claude Code plugin marketplace. Installing the **`edamam`** plugin gives you every
skill plus the Edamam MCP configuration in one step:

```
/plugin marketplace add edamam-llc/edamam-skills
/plugin install edamam@edamam
```

Restart Claude Code, then run `/plugin` to confirm **edamam** is installed. You still need to supply
your Edamam credentials once — see [Setup](#setup-connect-edamam-one-time).

<details>
<summary>Alternative: install a single skill by hand</summary>

A skill is just a folder containing a `SKILL.md`. Copy the one you want into your skills folder:

```bash
git clone https://github.com/edamam-llc/edamam-skills.git
# personal (all your projects):
mkdir -p ~/.claude/skills && cp -R edamam-skills/skills/edamam-barcode-lookup ~/.claude/skills/
# or project-scoped (committable for your team):
mkdir -p /path/to/project/.claude/skills && cp -R edamam-skills/skills/edamam-barcode-lookup /path/to/project/.claude/skills/
```

The manual copy gives you the skill only — you'll configure the Edamam MCP separately in
[Setup](#setup-connect-edamam-one-time).

</details>

### GitHub Copilot (CLI & VS Code) — plugin

Copilot installs this repo as an [Agent Plugins](https://agent-plugins.org) package (the root
`plugin.json` plus the shared `skills/` folder).

**Copilot CLI:**

```
copilot plugin install edamam-llc/edamam-skills
```

**VS Code:** run **Chat: Install Plugin from Source** from the Command Palette and enter
`https://github.com/edamam-llc/edamam-skills`. VS Code also picks up plugins you've already
installed with the Copilot CLI.

### OpenAI Codex & ChatGPT — plugin

Codex and ChatGPT install this repo as an [Agent Plugins](https://agent-plugins.org) package,
listed in the repo's plugin marketplace (`.agents/plugins/marketplace.json`).

**Codex CLI:** add the marketplace, then install the plugin from the plugin browser:

```
codex plugin marketplace add edamam-llc/edamam-skills
```

Start `codex`, type `/plugins`, and install **Edamam**. Start a new session before using it.

**ChatGPT workspaces:** a workspace admin can import this repo in the Admin Console under **Plugins
→ Add → Import marketplace**, with the repository `https://github.com/edamam-llc/edamam-skills` and
an empty path. Members then install **Edamam** from the Plugins directory.

### Kiro — power

Kiro installs this repo as a **power** (Agent Plugins format). In the Kiro panel, open **Powers →
Add Custom Power → Import power from a repository URL**, enter
`https://github.com/edamam-llc/edamam-skills`, and click **Install**.

### Grok Build (formerly Cursor) — plugin

**Terminal app (`grok`):** install the plugin, and confirm when asked to trust it:

```bash
grok plugin install edamam-llc/edamam-skills
```

**Desktop app:** importing this repo with **From GitHub Repository** doesn't work yet. Add the skill
directly instead; Grok Build's desktop and terminal apps both load skills from `~/.agents/skills/`:

```bash
git clone https://github.com/edamam-llc/edamam-skills.git
mkdir -p ~/.agents/skills && cp -R edamam-skills/skills/edamam-barcode-lookup ~/.agents/skills/
```

### Antigravity CLI — plugin

```
agy plugin install https://github.com/edamam-llc/edamam-skills
```

### Gemini CLI — extension

Gemini CLI reads the same `skills/` folder natively, and this repo ships a `gemini-extension.json`.
Install it as an extension:

```
gemini extensions install https://github.com/edamam-llc/edamam-skills
```

Gemini CLI was replaced by Antigravity CLI for unpaid-tier and Google One users in June 2026; if
that's you, use [Antigravity](#antigravity-cli--plugin) instead.

### Hermes Agent — plugin

Hermes installs this repo as a portable **Agent Plugin** (the shared `skills/` folder, discovered
from the root `plugin.json`). Once it's listed in the Hermes plugin catalog:

```
hermes plugins install edamam
hermes plugins enable edamam
```

Or install straight from this repo before/without the catalog:

```
hermes plugins install edamam-llc/edamam-skills
hermes plugins enable edamam
```

Portable plugins install **disabled**, so the `enable` step is required. The skill then loads as
`edamam:edamam-barcode-lookup`.

### OpenClaw — plugin

OpenClaw installs this repo through its Claude Code marketplace. Confirm when it asks whether to
trust the source, then enable the plugin, which installs **disabled**:

```
openclaw plugins install edamam --marketplace edamam-llc/edamam-skills
openclaw plugins enable edamam
```

Restart the OpenClaw Gateway to load it. Installing straight from the Git repository
(`openclaw plugins install git:github.com/...`) doesn't work: OpenClaw expects an npm package there.

## Setup: connect Edamam (one-time)

The skills talk to Edamam through an **MCP server** that needs a free Edamam Food Database API key —
an **Application ID** and an **Application Key**, which you provide joined as `APP_ID:APP_KEY`. You
enter them **once, when you set up your agent** (Claude Code asks for them in a secure prompt), and
they're sent only to Edamam's MCP server — never paste them into a chat.

### 1. Get your Edamam credentials

1. Open **https://developer.edamam.com/food-database-api** and sign up (free).
2. In the **Applications** dashboard, create an application for the **Food Database API**.
3. Copy the **Application ID** (short) and **Application Key** (long). Treat the key like a password.

### 2. Connect the Edamam MCP

Every agent uses the same server — name it `edamam-food`:

- **URL:** `https://mcp.edamam.com/mcp/food`
- **Header:** `Authorization: Bearer <APP_ID>:<APP_KEY>`

Replace `<APP_ID>` and `<APP_KEY>` with your own codes. **Keep the colon (`:`) between them.**

#### Claude Code (plugin)

You don't edit any config. When you install and enable the
**edamam** plugin, Claude Code prompts you for your credentials in a secure dialog and stores them in
your operating system's credential store — you won't re-enter them each session. Enter them as
`APP_ID:APP_KEY` (your Application ID and Application Key joined by a colon). Type them into that
prompt; never paste them into a chat message.

<details>
<summary>Advanced: register the server manually instead</summary>

If you install a single skill by hand (without the plugin), the credential prompt above doesn't
apply, so register the Edamam MCP server yourself:

```bash
claude mcp add --transport http --scope user edamam-food \
  https://mcp.edamam.com/mcp/food \
  --header "Authorization: Bearer <app_id>:<app_key>"
```

**Keep the colon (`:`) between `<app_id>` and `<app_key>`.** Don't combine this with the plugin —
running both registers two `edamam-food` servers that shadow each other.

</details>

#### GitHub Copilot (CLI & VS Code)

The Copilot CLI and VS Code's Copilot agent share one MCP configuration, so you only do this once:

```bash
copilot mcp add --transport http \
  --header "Authorization: Bearer <APP_ID>:<APP_KEY>" \
  edamam-food https://mcp.edamam.com/mcp/food
```

This writes the server to `~/.copilot/mcp-config.json`. In VS Code you can do the same with
**MCP: Add Server** → **Copilot Global**.

#### OpenAI Codex & ChatGPT

Add the server to `~/.codex/config.toml`. The Codex CLI, its IDE extension and the ChatGPT desktop
app all share this file:

```toml
[mcp_servers.edamam-food]
url = "https://mcp.edamam.com/mcp/food"
http_headers = { "Authorization" = "Bearer <APP_ID>:<APP_KEY>" }
```

#### Kiro

Add the server to `~/.kiro/settings/mcp.json` (create the file if it doesn't exist):

```json
{
  "mcpServers": {
    "edamam-food": {
      "url": "https://mcp.edamam.com/mcp/food",
      "headers": {
        "Authorization": "Bearer <APP_ID>:<APP_KEY>"
      }
    }
  }
}
```

#### Grok Build (formerly Cursor)

**Desktop app:** add the server to `~/.cursor/mcp.json` (create the file if it doesn't exist):

```json
{
  "mcpServers": {
    "edamam-food": {
      "url": "https://mcp.edamam.com/mcp/food",
      "headers": {
        "Authorization": "Bearer <APP_ID>:<APP_KEY>"
      }
    }
  }
}
```

**Terminal app (`grok`):**

```bash
grok mcp add --transport http edamam-food https://mcp.edamam.com/mcp/food \
  --header "Authorization: Bearer <APP_ID>:<APP_KEY>"
```

This writes the server to `~/.grok/config.toml`.

**Keep the name `edamam-food`** in both apps. Grok Build also reads this plugin's Claude Code
config, which brings an `edamam-food` server Grok can't sign in to; yours replaces it by name.

#### Antigravity CLI

Add the server to `~/.gemini/config/mcp_config.json`:

```json
{
  "mcpServers": {
    "edamam-food": {
      "serverUrl": "https://mcp.edamam.com/mcp/food",
      "headers": {
        "Authorization": "Bearer <APP_ID>:<APP_KEY>"
      }
    }
  }
}
```

#### Gemini CLI

```bash
gemini mcp add --transport http --scope user \
  --header "Authorization: Bearer <APP_ID>:<APP_KEY>" \
  edamam-food https://mcp.edamam.com/mcp/food
```

This writes the server to `~/.gemini/settings.json`.

#### Hermes Agent

Add the server to `~/.hermes/config.yaml`:

```yaml
mcp_servers:
  edamam-food:
    url: "https://mcp.edamam.com/mcp/food"
    headers:
      Authorization: "Bearer <APP_ID>:<APP_KEY>"
```

#### OpenClaw

```bash
openclaw mcp add edamam-food --url https://mcp.edamam.com/mcp/food --transport streamable-http \
  --header "Authorization=Bearer <APP_ID>:<APP_KEY>"
```

This writes the server to `~/.openclaw/openclaw.json`. Note the `=` after `Authorization`, and keep
`--transport streamable-http`: without it OpenClaw uses the older SSE transport.

**Keep the name `edamam-food`.** OpenClaw also reads this plugin's Claude Code config, which brings
an `edamam-food` server OpenClaw can't sign in to; yours replaces it by name.

> **Enter your codes in the secure prompt (or config), never in a chat.** The config files above
> hold your key in plain text, so keep them private and out of version control. If you ever paste a
> key into a chat, treat it as compromised and rotate it in the Edamam dashboard.

### 3. Confirm it's connected

Fully restart your agent so it picks up the server, then check that `edamam-food` shows as
**connected**:

| Agent | Check |
| --- | --- |
| Claude Code | `/mcp` |
| GitHub Copilot CLI | `/mcp`, or `copilot mcp list` from your shell |
| VS Code | Chat → **Open Customizations** → **MCP Servers** |
| OpenAI Codex | `/mcp`, or `codex mcp list` from your shell |
| Kiro | the **MCP servers** tab in the Kiro panel |
| Grok Build (terminal app) | `/mcps`, or `grok mcp list` from your shell |
| Antigravity CLI | `/mcp` |
| Gemini CLI | `/mcp`, or `gemini mcp list` from your shell |
| Hermes Agent | `hermes mcp list` (after config changes, `/reload mcp` in a session) |
| OpenClaw | `openclaw mcp probe edamam-food` (after config changes, `openclaw mcp reload`) |

If it errors, the most common cause is a typo in the codes or a missing colon between `<APP_ID>` and
`<APP_KEY>`. Re-check step 2.

## Use it

Once a skill is installed and the MCP is connected, there are two ways it runs:

- **Automatically** — just give the agent a barcode: *"Look up this barcode: 049000042566"* (a photo
  of a barcode works too). It matches the request to the skill and returns the product, calories, and
  macros.
- **Explicitly (Claude Code)** — invoke it by its namespaced name: `/edamam:edamam-barcode-lookup`.

## Contributing

Skills live under `skills/<name>/SKILL.md` — the single source of truth, loaded directly by every
platform. Add a skill by dropping a new `skills/<name>/` folder in; it ships with every package
automatically. Follow the existing `edamam-<capability>` naming convention.

Each platform has its own small manifest; keep their `version` fields in sync:

| File | Platform |
| --- | --- |
| `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.mcp.json` | Claude Code |
| `plugin.json` | Agent Plugins (GitHub Copilot, OpenAI Codex & ChatGPT, Kiro, Hermes) |
| `.agents/plugins/marketplace.json` | OpenAI Codex & ChatGPT marketplace |
| `.cursor-plugin/plugin.json` | Grok Build (formerly Cursor), OpenClaw (installed through the Claude marketplace) |
| `.antigravity-plugin/plugin.json` | Antigravity |
| `gemini-extension.json` | Gemini CLI |

**Only `.mcp.json` may configure the MCP server or reference credentials** (through Claude Code's
`${user_config.*}`). Don't add MCP servers or credential references to the other manifests: the
Claude plugin directory scans every file in this repo and rejects packages that read credentials
from the user's machine.

[`.github/workflows/ci.yml`](.github/workflows/ci.yml) runs on every pull request, on `main`, and
weekly. It calls the reusable workflows in
[edamam-skills-ci](https://github.com/edamam-llc/edamam-skills-ci), which keeps all CI scripts out of
this repo: plugin directories and clients scan every file here, and some refuse or block scripts.
They need no credentials:

- **Packaging** enforces the rules above: every manifest is checked (against the official Agent
  Plugins and Antigravity schemas where they exist), their versions stay in sync, and a change to
  `skills/` or `.mcp.json` needs a version bump.
- **Client compatibility** installs Claude Code, GitHub Copilot CLI, OpenAI Codex CLI, Gemini CLI,
  Hermes Agent, Antigravity CLI, Grok Build's `grok` CLI and OpenClaw, installs this plugin into
  each one, checks the skill is found, and runs this README's MCP setup with a fake key. Pull
  requests use pinned versions; the weekly run uses each client's latest release. Kiro has no
  command-line install, so check it by hand before a release.

To run the packaging check locally, see the
[edamam-skills-ci README](https://github.com/edamam-llc/edamam-skills-ci#packagingyml).

## License

This skill is licensed under Apache 2.0. It requires access to the Edamam MCP, which is governed separately by the [Edamam Terms of Service](https://www.edamam.com/terms/api/).
