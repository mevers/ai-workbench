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

Follow the [Write Like Me setup](skills/external/write-like-me/README.md) to use your [writing profile](settings/write-like-me/MY_WRITING_PATTERN.md) with your preferred app. Keep any existing instructions when merging settings.

After pulling changes, restart local sessions. Refresh pasted copies manually. Chat apps cannot read the clone directly.

## Coding projects

Copy [AGENTS.md](settings/coding/AGENTS.md) to the root of a new coding project to reuse the coding and verification guidelines. If the project already has instructions, merge the relevant sections.

## Structure

- `settings/coding/`: Coding guidelines for individual projects.
- `settings/global/`: Personal instructions shared across platforms.
- `settings/write-like-me/`: Personal writing profile.
- `skills/codex/`: Codex skills, kept in their complete skill-folder format.
- `skills/shared/`: Local skills for multiple agents.
- `skills/external/`: Installation guides for third-party skills.
- `prompts/`: Reusable prompts grouped by task or domain.
- `workflows/`: Multi-step procedures that may combine prompts, skills, scripts, and external tools.
- `scripts/`: Standalone helper scripts that are not bundled inside a specific skill.

## Local skills

| Skill | Purpose |
| --- | --- |
| [blink-book](skills/codex/blink-book/SKILL.md) | Turn nonfiction books into short lessons and quizzes. |
| [comment-python-code](skills/codex/comment-python-code/SKILL.md) | Add comments without changing Python code. |
| [linkedin-extract](skills/codex/linkedin-extract/SKILL.md) | Extract LinkedIn profiles and job listings as YAML. |
| [management-coach](skills/shared/management-coach/README.md) | Work through data science leadership challenges with Sam. |
| [process-clips](skills/shared/process-clips/SKILL.md) | Process captures from the COG Clipper inbox. |

## External skills

| Skill | Purpose |
| --- | --- |
| [plan-ceo-review](skills/external/plan-ceo-review/README.md) | Challenge a proposal’s business case and scope. |
| [plan-eng-review](skills/external/plan-eng-review/README.md) | Review a technical design and its test coverage. |
| [systematic-debugging](skills/external/systematic-debugging/README.md) | Trace a failure to its cause and verify the fix. |
| [write-like-me](skills/external/write-like-me/README.md) | Draft and edit text in your own voice. |
| [writing-skills](skills/external/writing-skills/README.md) | Create and test agent skills. |

## Install a local skill

Install a skill once for your chosen agent. It’s then available from within every project.

The example below links `management-coach` from `~/Workspace/ai-workbench`.

**Codex**

```bash
mkdir -p ~/.codex/skills
ln -s "$HOME/Workspace/ai-workbench/skills/shared/management-coach" ~/.codex/skills/
```

**Claude Code**

```bash
mkdir -p ~/.claude/skills
ln -s "$HOME/Workspace/ai-workbench/skills/shared/management-coach" ~/.claude/skills/
```

Start a new session and ask your agent to use `management-coach`.

## Python dependencies

```bash
python3 -m pip install -r "$HOME/Workspace/ai-workbench/requirements.txt"
python3 -m playwright install chromium
```
