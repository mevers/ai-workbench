# Management coach

The coach uses `coach_name` in `~/Workspace/management-coach-memory/profile.md` and defaults to Sam if the name is missing or blank. Start coaching explicitly. You can then follow up in the same conversation without calling the skill again.

## Before you start

On every computer, clone `ai-workbench` and sync your existing **`~/Workspace/management-coach-memory`** folder separately. You manage synchronisation. Let it finish before switching computers. Keep the records out of this repo and out of skill uploads.

All four apps use that one folder on the host computer. Allow the app to read and write it. If access is blocked, the coach can discuss the current conversation but cannot maintain your history. Restore access before relying on saved notes.

Run the commands below from the root of your `ai-workbench` clone in Terminal on macOS. To check the local setup with Python 3, run:

```bash
python3 skills/shared/management-coach/scripts/check_setup.py
```

This checks local configuration and readability. It validates the OpenAI activation policy and starter prompt only when `agents/openai.yaml` is present. Each app still needs its own permissions.

## Codex and Claude Code

Choose the command for your local app. Use both if you use both apps.

**[Codex](https://developers.openai.com/codex/skills/)**

```bash
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/skills/shared/management-coach" "$HOME/.agents/skills/management-coach"
```

If you already use `~/.codex/skills/management-coach`, keep that location and skip the commands above. On a Mac with the old link, check its destination with `readlink ~/.codex/skills/management-coach`. Only if it points to this clone’s former `skills/codex/management-coach` folder, run:

```bash
ln -sfn "$PWD/skills/shared/management-coach" "$HOME/.codex/skills/management-coach"
```

Start a new local session and type `$management-coach` followed by your question.

**[Claude Code](https://code.claude.com/docs/en/skills)**

```bash
mkdir -p "$HOME/.claude/skills"
ln -s "$PWD/skills/shared/management-coach" "$HOME/.claude/skills/management-coach"
```

Start a new local Code session and type `/management-coach` followed by your question. Claude Code uses the activation setting in `SKILL.md`. The `agents/openai.yaml` file supplies OpenAI’s display name and activation policy.

## ChatGPT and Claude Chat on the Mac

Use a desktop session with access to local files. Uploading the skill alone does not grant that access. If your workspace blocks skill uploads or local folder access, you cannot use the full setup in that session.

Create a ZIP in Downloads from the repo root. This includes only the skill files.

```bash
(
  cd skills/shared || exit 1
  archive="$HOME/Downloads/management-coach-$(date +%Y%m%d%H%M%S).zip"
  zip -q "$archive" \
    management-coach/SKILL.md management-coach/local-paths.json \
    management-coach/references/*.md \
    management-coach/scripts/*.py || exit 1
  if [ -f management-coach/agents/openai.yaml ]; then
    zip -q "$archive" management-coach/agents/openai.yaml
  fi
)
```

- **[ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)**. In **Plugins > Skills > Add > Upload from your computer**, select the ZIP. In the [desktop app](https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt), open `~/Workspace/management-coach-memory` and grant read and write access.
- **[Claude Chat](https://support.claude.com/en/articles/12512180-use-skills-in-claude)**. In **Plugins > Add > Upload plugin**, select the ZIP. In the older layout use **Customize > Skills > + > Create skill > Upload a skill**. Enable a [local filesystem connector](https://support.claude.com/en/articles/11725091-when-to-use-desktop-and-web-connectors) with read and write access to `~/Workspace/management-coach-memory`.

Keep the upload private. Select the skill explicitly in a new chat. Check access by asking, “Can you read my existing management-coach-memory folder on this Mac? Report the folder path only. Don’t write anything.” Confirm the path refers to your Mac. A folder inside a chat sandbox won’t contain your synced records.

## Updates

Pull the latest `ai-workbench` changes and restart local coding sessions. For the chat apps, rebuild and replace the uploaded ZIP after a skill change. Sync your coaching records separately as usual.
