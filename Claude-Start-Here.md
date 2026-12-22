# Study Hub for Claude

## Quick install for Claude Code

For a new installation, run this in Terminal with Git, Node.js and npx installed. The included tools use Python 3.9 or newer. Use Node.js 24 or newer for dashboard setup.

```sh
npx skills add anthonyagba31-sys/Study-Hub --global --agent claude-code
```

Confirm Study Hub if prompted. The separate `find-skills` offer is optional. Open your private course folder in a new Claude Code session. Type `/study-hub` and ask to plan your full block. Skip the ZIP installer. For a synced iPhone widget, ask about [Cloudflare](./Claude-Cloudflare.md) after reviewing your plan.

Keep an existing setup as it is. See [Updates](./Updates.md) for revisions. Using regular Claude chat? Follow the [ZIP upload instructions](#try-it-in-claude) below.

**[Download Study-Hub-Claude.zip](./Study-Hub-Claude.zip)** · [Optional settings form](./Claude-Settings.html) · [ChatGPT instructions](./README.md)

Already have a connected plan? Choose **Updates → Check for updates** to see release notes, download the Claude ZIP and copy the upgrade request into your existing Claude Code project. Daily checks run while the dashboard is open. Turn them off in **Updates** in this browser. Checking leaves your plan, tools and phone untouched. If you’re missing **Updates** or using **Plan.html** in Claude chat, [follow the manual steps](./Updates.md).

Choose **Colors** on the full plan to preview Forest, Midnight, Plum, Rose, Glacier, Linen, or a custom base and accent. **Apply** saves the choice for this plan in this browser. **Cancel** keeps the previous colors. Set iPhone colors separately in Scriptable.

Use your own schedule and slides to plan an entire block. To try it before setup, download [Claude-Sample-Plan.html](./Claude-Sample-Plan.html) with **Download raw file** and open it locally. You can skip Anki, videos, and the iPhone widget.

[Quick start (PDF)](./Study-Hub-for-Claude.pdf) · [Scriptable setup (PDF)](./Scriptable-Setup-Claude.pdf) · [Cloudflare setup](./Claude-Cloudflare.md)

## Explore the full plan

**Start here** opens the full block dashboard. Pick a date from the week, see what comes next, and choose a daily list or tasks grouped by resource. When available, the plan includes current faculty slides, assigned video segments, review prompts and flashcard suggestions. Use **Back up checks** to save a copy of your completion marks or **Watched log** for your viewing history.

In a paired plan, the dashboard and widget share one set of assigned tasks. Marking an optional video records it in the web library without adding an assignment. To upgrade, keep your original private site, database, plan ID, assignment IDs and widget pairing. Ask for an in-place update using your current settings. The example files use separate practice data.

- Open **Start here** for daily assignments. Use **Overview** to check exams and the final review sprint.
- In the fictional sample, open **By lecture** and find *Sample microscope lab*. Compare its objectives and figures with the assigned clip *Reading an unlabeled field* in **Video library**. Check the clip, then go back to January 6. The same task should be complete. Optional videos never count toward your total.
- Practice from memory in **Recall**, review missing material and revisions under **Gaps & changes**, and use **Sources** to find the original slides or handouts.
- If you enable **Flashcards**, review the suggested handoff against your card preferences. It leaves your collection unchanged.

## Video libraries and dashboard sync

Pick any combination of **Boards & Beyond (B&B), Bootcamp, Sketchy, Pathoma** and **Other** in Settings. Other accepts one custom name, such as Osmosis. Leave every library unchecked to skip videos. [See how to update an existing plan and sync your iPhone](./Desktop-and-video-setup.md).

**Choose your colors.** Ink & Iris is the dashboard logo. Forest remains the default theme. In the settings form, open **Planning & widget → Dashboard & widget colors** to choose Forest, Midnight, Plum, Rose, Glacier, Linen or Custom for your new plan and widget. Export your choices before building.

On the connected dashboard, open **Colors** and select **Apply**. The browser remembers the choice for this plan. On iPhone, tap the widget background and open **Settings → Widget colors**. Phone colors stay on the phone. If your controls are missing, [update your existing setup](./Desktop-and-video-setup.md#upgrade-an-existing-setup).

## Try it in Claude

1. Open **Study-Hub-Claude.zip** above and choose **Download raw file** on GitHub. Keep this ZIP intact. If you downloaded the entire repository, unzip that outer file first and find the Claude ZIP inside.
2. Enable **Create and edit files** (also called **Code execution and file creation**) in Claude. Open [Plugins](https://claude.ai/plugins) → **Add** → **Upload plugin** and select the Claude ZIP. If your sidebar shows **Customize**, use **Skills** → **+** → **Create skill** → **Upload a skill**. Check that Study Hub is enabled. See [Anthropic’s setup guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) if your organization manages these settings.
3. In a new conversation, send this request.

> Use Study Hub to run the included fictional demo with demo.py. Give me Plan.html, plan.json and choices.json as downloads. Use only the sample files and leave all accounts alone.

Download **Plan.html** and open it in a browser. The sample spans January 4–15, 2027 and has 14 tasks. On January 4, check *Trace the digestive tract*. The time left should drop from 45 to 30 minutes. January 15 should show an exam even with no tasks.

## Build your own plan

You can tell Claude your preferences in chat, or download [Claude-Settings.html](./Claude-Settings.html) with **Download raw file**, open it locally, and export **choices.json**. Attach the file if you made one. Start with a schedule and lecture slides you’re allowed to share. Keep all personal files outside this repository.

> Use Study Hub to plan my entire GI block from the first class through the final exam. Ask which schedule or Google Calendar to use and whether I want Blackboard or uploaded slides. Confirm my time zone, daily study time, exam dates and selected video libraries. If I select videos, build one watchlist across libraries within my daily budget. Include labs and exams. Cite the slides for each task and flag missing lectures and days over budget. Include the block overview, lecture objectives linked to tasks and sources, recall prompts, gaps and changes, and a review sprint. Include videos and a flashcard preview only as selected. Check each section before delivery. Give me Plan.html, plan.json and choices.json for review. Leave my existing plans, accounts, cards and widgets unchanged.

- **Calendar and lectures** — [Google Calendar](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) needs your own authorized connection. Blackboard requires a permitted way for Claude to read your course. If either is unavailable, attach the schedule or slides. Daily checks require separate setup.
- **Videos, cards and quizzes** — Choose whether to match videos, preview AnKing or in-house cards, or generate practice questions. Card previews support your own yield tags and daily limit. They leave your collection unchanged. Verify any flagged material before studying.
- **Revisions** — Save both JSON files privately. Use **Transfer progress** in the browser plan to back up your checks before switching files, browsers or devices. For updates give Claude your saved files and ask it to preserve the plan ID and existing task IDs. The downloaded page runs locally and has no automatic sync.

For a revision, give Claude your latest plan and settings in your private project and ask

> Add the full detailed views to my current block using my reviewed materials. Keep the same plan ID, unchanged task IDs, saved checks and custom tasks. Show me changes and gaps before replacing anything. If I already sync my widget, keep the existing connection and pairing. For Cloudflare, update the same Worker and database only after I confirm. Verify my saved progress afterward.

## Optional Claude Code setup and iPhone sync

For a local project, extract **Study-Hub-Claude.zip** outside a new, private course folder. From the extracted `study-hub` directory, run the installer with Python 3.9 or later. Substitute the path to that course folder.

```sh
python3 -I install.py --project "/path/to/my-new-course"
```

Open the course folder in [Claude Code](https://code.claude.com/docs/en/skills) and type `/study-hub`. This first-install command adds only `.claude/skills/study-hub` and refuses to replace an existing copy. Use the [upgrade instructions](./Updates.md) for an existing project.

Choose **Planning & widget → iPhone sync** in [Claude Settings](./Claude-Settings.html) before exporting choices.json.

- **Browser plan only** is the default. Use Plan.html on one browser without hosting.
- **Cloudflare** keeps your v4.30-based widget connected with your computer off. Use your own Cloudflare account and Claude Code for the one-time setup. Follow the [Cloudflare instructions](./Claude-Cloudflare.md), then the [iPhone guide](./Scriptable-Setup-Claude.pdf). Each student gets a separate dashboard, database and pairing code. Review the data and account limits before deployment.
- **My computer** uses a server you keep awake and reachable through your own private HTTPS address. See modules/planning/GUIDE.md in the ZIP.

Use the hosted dashboard for synced checks. Each option starts with its own progress. Back up existing checks first. Keep your owner key, codes, generated files and plan private. Share only the original download.

See [dashboard setup and upgrades](./Desktop-and-video-setup.md) to update a paired plan, use your phone links and recover interrupted edits.
