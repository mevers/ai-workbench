# Write Like Me

[Amit Sharma’s Write Like Me](https://github.com/HopLittleBunny/write-like-me) uses your [writing profile](../../../settings/write-like-me/MY_WRITING_PATTERN.md). The [global settings](../../../settings/global/GLOBAL_SETTINGS.md) make it the default for prose.

## Codex or Claude Code

Open your `ai-workbench` clone in the agent you use and paste this request.

> Install Write Like Me for this agent only. Check https://github.com/HopLittleBunny/write-like-me/releases for the latest stable release. If only release candidates are available, tell me which one you recommend and ask before installing it.
>
> Copy the release’s `skills/write-like-me` folder and MIT licence to `~/.local/share/ai-workbench/skills/write-like-me`. Leave `SKILL.md` unchanged.
>
> Link the installed folder to `~/.codex/skills/write-like-me` for Codex or `~/.claude/skills/write-like-me` for Claude Code. Link this clone’s `settings/write-like-me/MY_WRITING_PATTERN.md` to `~/.write-like-me/MY_WRITING_PATTERN.md` and to `MY_WRITING_PATTERN.md` in the installed folder for chat uploads.
>
> Link `settings/global/GLOBAL_SETTINGS.md` to `~/.codex/AGENTS.md` for Codex or `~/.claude/CLAUDE.md` for Claude Code. Reuse matching links. Preserve existing rules and show me any proposed merge. Check that the agent can read the skill, profile and global settings.

## Make the chat upload

The ZIP includes your personal profile and executable scripts. Keep it private. After local setup, run this on macOS to create the ZIP and copy your global settings to the clipboard. Adjust the path to your clone if needed.

```bash
(
  set -e
  cd "$HOME/.local/share/ai-workbench/skills"
  zipfile="$HOME/Downloads/write-like-me-$(date +%Y%m%d%H%M%S).zip"
  zip -q -r "$zipfile" write-like-me/{SKILL.md,MY_WRITING_PATTERN.md,LICENSE,references,scripts/build_starter_voice_file.py,scripts/update_writing_pattern.py,scripts/verify_rewrite.py} -x '*/__pycache__/*' '*.pyc' '*/.DS_Store'
  pbcopy < "$HOME/Workspace/ai-workbench/settings/global/GLOBAL_SETTINGS.md"
  echo "$zipfile"
)
```

## Claude Chat

[Make the chat upload](#make-the-chat-upload) first.

1. In **Chat**, open **Plugins > Add > Upload plugin** and choose the ZIP. If your sidebar shows **Customize**, use **Customize > Skills > + > Create skill > Upload a skill**. Check that Write Like Me is enabled. [Claude’s upload guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
2. Open **Settings > Your Claude > Instructions** and paste the [global settings](../../../settings/global/GLOBAL_SETTINGS.md) after any existing instructions. Save. In the older layout, look under **Settings > Account > Instructions for Claude**. These preferences apply across your account. [Claude’s personalisation guide](https://support.claude.com/en/articles/10185728-use-claude-s-personalization-features)

## ChatGPT

1. [Make the chat upload](#make-the-chat-upload). In [ChatGPT’s Skills tab](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), open **Plugins > Skills > Add > Upload from your computer**. Select the ZIP. Keep access private and check that the skill is enabled.
2. Open **Settings > Personalization > Custom Instructions**. Enable customisation, append the contents of [GLOBAL_SETTINGS.md](../../../settings/global/GLOBAL_SETTINGS.md) to your existing instructions and save. [OpenAI’s instructions guide](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions)
3. If skill uploads are unavailable on your plan or workspace, attach `MY_WRITING_PATTERN.md` to a conversation and ask ChatGPT to follow it for prose. This fallback gives voice guidance only. It does not install the skill or run its checks.

## Check the default behaviour

Start a fresh conversation in each app. Leave the skill name out of the prompt.

> Draft a short Slack reply to a colleague asking if we can bring delivery forward by a week. We need team confirmation and would have to limit the scope to three repos.

Check that both conditions survive. Where activity details are available, look for the skill instructions, the profile and the relevant reference files. Tone alone cannot confirm the skill ran. If the skill is missing, check account permissions, the local links or the uploaded skill, then restart the session.

## Sync your computers

After committing and pushing a change to your private `ai-workbench` remote, run `git pull --ff-only` in each other clone and start new local sessions. Refresh any manually pasted instructions. For ChatGPT and Claude Chat, rebuild the ZIP and replace the old upload. Update the account instructions when `settings/global/GLOBAL_SETTINGS.md` changes. Edits made in a chat do not sync back to this repository.

## Update the skill

Check the [upstream releases](https://github.com/HopLittleBunny/write-like-me/releases) separately from your workbench updates. Review the new release in a separate folder. Retain the licence and the link to your writing profile when replacing the local installation. Repeat the default behaviour check.
