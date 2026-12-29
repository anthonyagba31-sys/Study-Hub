---
name: study-hub
description: Plan or update a private medical school study block from calendars, Blackboard or uploaded slides. Use for Study Hub setup, lecture review, video assignments, optional flashcards, quizzes, optional Notability or Goodnotes imports, the full dashboard and Scriptable widget sync in Codex or Claude Code.
---

# Study Hub

Use this Claude Code plugin or Codex skill in the student's chosen private course folder. The course folder is separate from the installation. For setup, use the marketplace in Claude Code, the Terminal command in Codex, or the upload in regular Claude chat. Follow the matching guide in this folder. Never add a second installation to a working course. For work on a course, first resolve the edition below.

## Open the right edition

1. Use the host running this skill. In Codex use `codex`. In Claude Code use `claude-code`. The install directory can be shared or linked, so do not guess the host from the path. If the host or the student's intended course folder is unclear, ask before proceeding.
2. Run the helper next to this file with Python 3.9 or newer. Substitute the absolute paths and the host above. Keep the working directory in the private course folder.

   In Codex, run

   ```sh
   python3 -IBS "/path/to/installed/study-hub/study_hub.py" --agent codex --project "/path/to/course"
   ```

   In Claude Code, use the plugin root containing this file. Resolve the full path from this file if the plugin root variable is unavailable.

   ```sh
   python3 -IBS "${CLAUDE_PLUGIN_ROOT}/study_hub.py" --agent claude-code --project "/path/to/course"
   ```

   The helper uses an existing matching project installation when available. Otherwise it prepares the matching bundled tools in a private cache. No network or student file changes are needed. If it reports a conflict, stop and explain it. Never delete, replace or combine installations to resolve a conflict automatically.
3. Read **SKILL.md** inside the returned **root** and follow that edition's instructions. Resolve its guides, settings form, examples and scripts from that root. Installation is complete. Skip the first-install commands in SETUP.md and never install another copy into the project as part of opening this skill.
4. Use the returned **project** for course work, never the cache or the global skill directory. Load existing preferences first with `python3 -IBS "<root>/configure.py" show --project "<project>"`. Reuse confirmed choices and save only requested changes. Never save defaults over a returning student's settings.

## First use and continuity

For a new block, offer the full schedule from the first class through the final exam. Ask which calendar or schedule to use and whether slides come from Blackboard or uploaded files. Honor the student's time budget, Third Party Video Resource choices and optional flashcard choices. Check access before promising any connection.

For an existing plan, retain its plan and task IDs, progress, custom tasks, preferences, hosting address, database and widget pairing. Setup alone never authorizes a rebuild, deployment, new pairing, sign-in or card change. For updates, distinguish the installed skill from a deployed dashboard. Read [Updates.md](Updates.md) before proposing a revision. Use the same edition and previous build for any approved connected upgrade.

For a widget-only update, use [Update your iPhone widget](Updates.md#update-your-iphone-widget). Check the paired script separately from the dashboard. Use **Settings → Check for updates** on the phone if available. Keep the existing script name and pairing. Never rebuild the plan for a routine phone update.

## Next organ block

For a new block on a connected dashboard, read Updates.md and the installed Planning guide. Use the same latest private build with --previous and --add-block for a new draft. Never replace the previous course or change its original pairing. Keep the active block until the student chooses when to switch.

Choose **Blocks → Schedule semester** on an updated hosted dashboard to schedule multiple published drafts. Save dates only when requested. Verify the dates, active block, pairing and progress after saving. Publishing more drafts alone never changes this schedule.

## Send to notes

For new students, offer optional imports. If they do not use Notability, ask which app they use, for example Goodnotes. Honor a skip. For direct requests, read the selected edition’s `modules/resources/references/send-to-notes.md`. Use the private receipt checks before download and import. A preference alone never starts automation. If an older installation lacks these files, follow Updates.md for an in-place tool update without changing the student’s study data.

## Optional First Aid

For textbook checks and readings, use the planning module’s references/first-aid.md in the selected edition. Offer Off, Verify only and Verify + read. Ask for the edition and permitted page references. Recheck locators when the edition changes and keep the book out of the published plan. Keep existing checkmarks when grouping lecture resources or changing display preferences.
