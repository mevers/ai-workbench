# systematic-debugging

Trace a failure to its cause and verify the fix.

[Skill source](https://github.com/obra/superpowers/tree/main/skills/systematic-debugging) · [Official installation guide](https://github.com/obra/superpowers#installation)

Superpowers also includes [writing-skills](../writing-skills/README.md). If you’ve already installed Superpowers for this agent, skip to the example.

## Before installing

Choose one agent. The official marketplaces install the Superpowers plugin, including its supporting skills. The published marketplace version can lag the [latest GitHub release](https://github.com/obra/superpowers/releases/latest).

To install this skill and its prerequisites directly from the latest stable source, paste the following request into your chosen agent instead of installing the plugin. This requires Git and access to GitHub.

> Check https://github.com/obra/superpowers/releases/latest for the current stable tag. From that tag, install `skills/systematic-debugging`, `skills/test-driven-development` and `skills/verification-before-completion` for this agent only. Use `~/.agents/skills/` for Codex or `~/.claude/skills/` for Claude Code. Preserve the MIT licence. Leave existing skills alone and report any conflicts. Verify discovery in a fresh session.

The plugin handles namespaced skill references automatically. A standalone copy may need you to invoke supporting skills by name.

## Codex

In the Codex app, open **Plugins**, search for **Superpowers** and select **+**. In the CLI, enter `/plugins`, search for **Superpowers** and select **Install Plugin**.

## Claude Code

Run this in Claude Code.

```text
/plugin install superpowers@claude-plugins-official
```

## Example

Start a fresh session in your project and try this prompt.

> Use systematic-debugging to investigate why this test passes on its own and fails in the full suite. Reproduce the failure before suggesting a fix.
