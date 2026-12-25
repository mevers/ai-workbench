# AI Workbench

Reusable AI settings, skills, prompts, workflows and scripts shared across tools and projects.

## Portable global settings

[GLOBAL_SETTINGS.md](settings/global/GLOBAL_SETTINGS.md) contains the writing and semantic commit rules for both platforms. Keep personal defaults here. The repository’s own `AGENTS.md` governs work inside this project.

| App | Where to use the file |
| --- | --- |
| [ChatGPT](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions) | Paste the contents into **Settings > Personalization > Custom Instructions**. |
| [Claude Chat](https://support.claude.com/en/articles/10185728-use-claude-s-personalization-features) | Paste into **Settings > Your Claude > Instructions**. |
| [Codex](https://developers.openai.com/codex/guides/agents-md/) | Use as `~/.codex/AGENTS.md`. A non-empty `AGENTS.override.md` takes precedence. |
| [Claude Code](https://code.claude.com/docs/en/memory) | Use as `~/.claude/CLAUDE.md`. |

On a new computer, clone this repo and follow the [Write Like Me setup](skills/shared/write-like-me/README.md) for each app. The local setup commands link the settings file on a fresh install. If you have existing rules, merge the relevant sections once and keep unrelated instructions. The settings file contains defaults. The separate skill folder supplies the workflow and your profile.

After pulling changes, restart local sessions. Refresh pasted copies manually. Chat apps cannot read the clone directly.

## Coding projects

Copy [AGENTS.md](settings/coding/AGENTS.md) to the root of a new coding project to reuse the coding and verification guidelines. If the project already has instructions, merge the relevant sections.

## Structure

- `settings/coding/`: Coding guidelines for individual projects.
- `settings/global/`: Personal instructions shared across platforms.
- `skills/codex/`: Codex skills, kept in their complete skill-folder format.
- `skills/shared/`: Skills that work across AI agents.
- `prompts/`: Reusable prompts grouped by task or domain.
- `workflows/`: Multi-step procedures that may combine prompts, skills, scripts, and external tools.
- `scripts/`: Standalone helper scripts that are not bundled inside a specific skill.

## Current skills

- `skills/codex/blink-book`: Create Blinkist-style learning curricula from nonfiction books, with source-based key ideas, original visuals, and comprehension checks; also supports summary-only and assessment-only modes.
- `skills/codex/comment-python-code`: Add concise comments to Python files or snippets without changing executable code or adding docstrings.
- `skills/shared/management-coach`: Sam, your personal management coach for data science leadership. [Set up Sam for ChatGPT, Codex, Claude Chat or Claude Code](skills/shared/management-coach/README.md).
- `skills/codex/linkedin-extract`: Extract structured YAML from LinkedIn profile and job URLs using a user-authenticated Playwright browser.
- `skills/shared/process-clips`: Process COG Clipper captures through COG’s existing braindump skill and clear completed captures from the inbox.
- [Write Like Me](skills/shared/write-like-me/README.md) includes the writing profile, shared instructions and setup for Claude Chat, Claude Code, ChatGPT and Codex, plus instructions for syncing with HopLittleBunny.

## Local setup

```bash
python3 -m pip install -r requirements.txt
python3 -m playwright install chromium
```

## Use skills from any repo

Codex auto-discovers skills from `~/.codex/skills`. Keep the canonical skill source in this repo, then symlink it into the Codex skills directory:

```bash
mkdir -p ~/.codex/skills
ln -s /path/to/ai-workbench/skills/codex/linkedin-extract ~/.codex/skills/linkedin-extract
```

After that, Codex can use `linkedin-extract` while working from any project folder, including the career knowledge base.

If a skill is not symlinked, reference it explicitly in the prompt:

```text
Use the linkedin-extract skill at /path/to/ai-workbench/skills/codex/linkedin-extract to extract this LinkedIn profile: <url>
```
