# Write Like Me on Claude and ChatGPT

This folder contains [Amit Sharma’s Write Like Me skill](https://github.com/HopLittleBunny/write-like-me), [your voice profile](MY_WRITING_PATTERN.md) and [the default writing instructions](GLOBAL_INSTRUCTIONS.md). You can reuse the profile without another interview.

| Platform | Local coding app | Chat app |
| --- | --- | --- |
| Anthropic | [Claude Code](#claude-code) | [Claude Chat](#claude-chat) |
| OpenAI | [Codex](#codex) | [ChatGPT](#chatgpt) |

For both tabs on a Mac, follow both links in the relevant row. Local sessions read the files in your clone. Chat apps need an upload. The default instructions ask each app to use the skill for prose and skip code. Activation can vary by app and workspace.

## Get the files

Clone `ai-workbench` or run `git pull --ff-only` in your existing clean clone. For each command below, start at the repository root. On macOS, type `cd ` in Terminal, drag the cloned folder into the window and press Return. Keep the clone in place after linking it.

## Global settings

[GLOBAL_SETTINGS.md](../../../settings/global/GLOBAL_SETTINGS.md) contains your cross-platform defaults. The separate `GLOBAL_INSTRUCTIONS.md` in this folder is specific to the writing skill. The commands below link the global settings on a fresh installation. If an instructions file already exists, they leave it intact and tell you where to merge the settings. Keep any unrelated rules. If you previously used only the writing rule, replace that section and avoid duplicating the semantic commit rule.

## Claude Code

Use a **local** session on your Mac. The commands below make the skill available across projects and link your personal Claude instructions on a fresh install.

```bash
skill="$PWD/skills/shared/write-like-me"
(
  set -e
  settings="$PWD/settings/global/GLOBAL_SETTINGS.md"
  test -r "$settings" || { echo "Run from the updated ai-workbench root."; exit 1; }
  test -r "$skill/SKILL.md" && test -r "$skill/GLOBAL_INSTRUCTIONS.md" && test -r "$skill/MY_WRITING_PATTERN.md" || {
    echo "Check you are in the updated ai-workbench folder."
    exit 1
  }
  mkdir -p "$HOME/.claude/skills"
  dest="$HOME/.claude/skills/write-like-me"
  if [ -e "$dest" ] || [ -L "$dest" ]; then
    [ "$dest" -ef "$skill" ] || { echo "Existing skill at $dest. Nothing replaced."; exit 1; }
  else
    ln -s "$skill" "$dest"
  fi
  file="$HOME/.claude/CLAUDE.md"
  if [ -e "$file" ] || [ -L "$file" ]; then
    [ "$file" -ef "$settings" ] || echo "Existing instructions preserved. Merge $settings into $file manually."
  else
    ln -s "$settings" "$file"
  fi
)
```

Start a new local session in **Code**. If links are blocked, paste the contents of `settings/global/GLOBAL_SETTINGS.md` into `~/.claude/CLAUDE.md` instead. Keep any unrelated rules. See [personal skills](https://code.claude.com/docs/en/skills) and [user instructions](https://code.claude.com/docs/en/memory).

## Codex

Use a local session. This uses the [personal skills folder](https://developers.openai.com/codex/skills/) on new machines and reuses the existing link on the original Mac. It links the shared file on a fresh install of your [global instructions](https://developers.openai.com/codex/guides/agents-md/). If the command reports a conflict, inspect the existing file before replacing anything.

```bash
(
  set -e
  settings="$PWD/settings/global/GLOBAL_SETTINGS.md"
  test -r "$settings" || { echo "Run from the updated ai-workbench root."; exit 1; }
  skill="$PWD/skills/shared/write-like-me"
  home="${CODEX_HOME:-$HOME/.codex}"
  dest="$HOME/.agents/skills/write-like-me"
  legacy="$home/skills/write-like-me"
  file="$home/AGENTS.md"
  if [ -s "$home/AGENTS.override.md" ]; then file="$home/AGENTS.override.md"; fi
  for name in SKILL.md GLOBAL_INSTRUCTIONS.md MY_WRITING_PATTERN.md; do
    test -r "$skill/$name" || { echo "Missing $skill/$name"; exit 1; }
  done
  if [ -e "$legacy" ] || [ -L "$legacy" ]; then
    if [ -e "$dest" ] || [ -L "$dest" ]; then echo "Check both Codex skill folders for duplicates."; exit 1; fi
    dest="$legacy"
  fi
  profile="$HOME/.write-like-me/MY_WRITING_PATTERN.md"
  for linkpath in "$dest" "$profile"; do
    target="$skill"
    if [ "$linkpath" = "$profile" ]; then target="$skill/MY_WRITING_PATTERN.md"; fi
    if [ -e "$linkpath" ] || [ -L "$linkpath" ]; then
      [ "$linkpath" -ef "$target" ] || { echo "Existing file at $linkpath. Nothing replaced."; exit 1; }
    fi
  done
  mkdir -p "$home" "$(dirname "$dest")" "$HOME/.write-like-me"
  [ -e "$dest" ] || ln -s "$skill" "$dest"
  [ -e "$profile" ] || ln -s "$skill/MY_WRITING_PATTERN.md" "$profile"
  if [ -e "$file" ] || [ -L "$file" ]; then
    [ "$file" -ef "$settings" ] || echo "Existing instructions preserved. Merge $settings into $file manually."
  else
    ln -s "$settings" "$file"
  fi
)
```

Open a new Codex session. You can explicitly invoke `$write-like-me` to check availability. Use the [default behaviour test](#check-the-default-behaviour) separately.

## Make the chat upload

This ZIP includes your personal profile and executable scripts. Review them before uploading to a work account. Keep the skill private. The following macOS command creates one ZIP in Downloads and copies the shared instructions to the clipboard. You can use the same ZIP for both chat apps where skill uploads are enabled.

```bash
(
  set -e
  cd skills/shared
  zipfile="$HOME/Downloads/write-like-me-$(date +%Y%m%d%H%M%S).zip"
  zip -q -r "$zipfile" write-like-me/{SKILL.md,MY_WRITING_PATTERN.md,GLOBAL_INSTRUCTIONS.md,LICENSE,references,scripts/build_starter_voice_file.py,scripts/update_writing_pattern.py,scripts/verify_rewrite.py} -x '*/__pycache__/*' '*.pyc' '*/.DS_Store'
  pbcopy < ../../settings/global/GLOBAL_SETTINGS.md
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

## Update from HopLittleBunny

The installed source matches [v1.0.0-rc.12](https://github.com/HopLittleBunny/write-like-me/tree/v1.0.0-rc.12/skills/write-like-me) with an added **Bundled writing profile** section in `SKILL.md`. This is a separate update from pulling your own repository. Keep the [MIT licence](LICENSE) and review any licence changes upstream.

1. Start with a clean, committed copy of this folder. Pick a tag from [upstream releases](https://github.com/HopLittleBunny/write-like-me/releases). Set `new` to the reviewed release tag when prompted. On later updates, set `old` to the last tag you applied. Run these blocks in order in the same Terminal window. Stop if any command fails.

```bash
old=v1.0.0-rc.12
printf 'Enter the new release tag (including v) '
read -r new
localdir=skills/shared/write-like-me
upstream=$(mktemp -d)
git clone https://github.com/HopLittleBunny/write-like-me.git "$upstream/source"
git -C "$upstream/source" diff "$old" "$new" -- LICENSE skills/write-like-me
```

2. Review the changes, especially scripts. Test in a separate worktree so your active skill stays unchanged. Stop if upstream introduces a file named `MY_WRITING_PATTERN.md`, `GLOBAL_INSTRUCTIONS.md` or `README.md` inside the skill. The patch excludes `SKILL.md` because that file has a local edit.

```bash
git worktree add -b "update-write-like-me-$new" "$upstream/review" HEAD
git -C "$upstream/source" diff --binary "$old" "$new" -- skills/write-like-me ':!skills/write-like-me/SKILL.md' > "$upstream/update.patch"
if [ -s "$upstream/update.patch" ]; then
  git -C "$upstream/review" apply --check -p3 --directory="$localdir" "$upstream/update.patch" &&
  git -C "$upstream/review" apply -p3 --directory="$localdir" "$upstream/update.patch"
fi
git -C "$upstream/source" show "${new}:skills/write-like-me/SKILL.md" > "$upstream/new-skill.md"
echo "$upstream"
```

3. Open `new-skill.md` in the printed directory. Copy the **Bundled writing profile** heading and paragraph from the existing `SKILL.md` into the new file below the main title. Save the result as `review/skills/shared/write-like-me/SKILL.md` in that directory. Check for any new instructions that conflict with reading the bundled profile. Update the installed version and link in the review copy of this README. Preserve both personal Markdown files.

4. Verify the review copy before merging. The two comparisons should print nothing. Run the suite in the complete upstream checkout with the customised skill in place. Packaging tests need the upstream plugin manifest. Test the chat ZIP from the review folder too.

```bash
cmp "$localdir/MY_WRITING_PATTERN.md" "$upstream/review/$localdir/MY_WRITING_PATTERN.md"
cmp "$localdir/GLOBAL_INSTRUCTIONS.md" "$upstream/review/$localdir/GLOBAL_INSTRUCTIONS.md"
git -C "$upstream/review" status --short
git -C "$upstream/review" diff --check
git -C "$upstream/source" checkout --detach "$new"
cp "$upstream/review/$localdir/SKILL.md" "$upstream/source/skills/write-like-me/SKILL.md"
python3 -B "$upstream/source/skills/write-like-me/scripts/run_tests.py"
```

5. Once satisfied, commit only the reviewed skill files in the review worktree. From the original clone, merge the update and remove the clean worktree. Push when ready, then follow [Sync your computers](#sync-your-computers).

```bash
git -C "$upstream/review" add -- "$localdir"
git -C "$upstream/review" diff --cached --stat
git -C "$upstream/review" commit -m "chore: Update Write Like Me to $new"
git merge --ff-only "update-write-like-me-$new"
git worktree remove "$upstream/review"
```

If a patch fails or the review raises concerns, leave the update branch unmerged. The original clone still serves the previous version.
