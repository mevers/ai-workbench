# plan-eng-review

Review a technical design for complexity, failure modes and gaps in test coverage.

[Skill source](https://github.com/garrytan/gstack/tree/main/plan-eng-review) · [Official installation guide](https://github.com/garrytan/gstack/blob/main/docs/install.md)

gstack also includes [plan-ceo-review](../plan-ceo-review/README.md). If you’ve already installed gstack for this agent, skip to the example.

## Before installing

Both reviews come with the gstack core skills. Setup builds local tools and registers hooks for Claude Code when you choose that host. Use the commands for one agent only.

These terminal commands assume macOS or Linux, Git, [Bun](https://bun.sh/) 1.4.2 or newer and an authenticated [GitHub CLI](https://cli.github.com/). They select the [latest stable release](https://github.com/garrytan/gstack/releases/latest) at installation time. Use a fresh destination.

## Codex CLI

```bash
tag=$(gh release view --repo garrytan/gstack --json tagName --jq .tagName) &&
git clone --depth 1 --branch "$tag" https://github.com/garrytan/gstack.git ~/gstack &&
cd ~/gstack &&
./setup --host codex --no-team
```

## Claude Code

```bash
tag=$(gh release view --repo garrytan/gstack --json tagName --jq .tagName) &&
git clone --depth 1 --branch "$tag" https://github.com/garrytan/gstack.git ~/.claude/skills/gstack &&
cd ~/.claude/skills/gstack &&
./setup --host claude --no-team
```

## Example

Start a fresh session and attach the proposal. In Codex CLI, use `$plan-eng-review`. In Claude Code, use `/plan-eng-review`. Follow the skill name with this prompt.

> Review this dispatch retry design. What happens if the first request succeeds but its acknowledgement is lost? Suggest feedback I can give the author.
