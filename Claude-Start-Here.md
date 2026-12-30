# Study Hub for Claude
**Classmate beta · 1.12.0-beta.11-claude.1**

In Scriptable, open your paired widget and choose **Settings → Check for updates**. Install **4.38**, then rerun the same script. Keep your existing pairing. If you already have the current dashboard, this update only requires the phone. For older dashboards, [update the existing plan](./Updates.md#update-a-connected-plan) first.

Tap **×** once to hide the saved-plan reminder for every day of this block on this phone. It stays hidden when you refresh, reopen Scriptable or change the schedule. A dismissal saved in v4.37 carries over for that block.

You can still see the classes under **Classes → Only in the saved plan**. Exam alerts, cancellations and schedule conflicts stay visible. To bring the reminder back, turn on **Settings → Connections → Saved-plan reminders**.

Use **Focus** for one assignment at a time, **Standard** for your daily checklist or **Detailed** for the full view. In Focus, **Previous** and **Next** let you browse without checking anything off. Swipe navigation is optional in Scriptable under **Settings → Display mode**.

Open a linked video and choose **Practice from memory** to see one question. **Back to video** returns to the lesson. Checking the video and answering the question are separate actions. The full **Recall** tab is still available.

New Home Screen setups hide Recall and faculty slides. Existing selections carry over. Under **Settings → Resources**, select **Home Screen** or **Scriptable** to change what appears. If hidden work still counts toward your daily goal, select **View** on the reminder to see it. Hiding the same task in two places counts it once. Use **Daily goal** to make a resource optional.

Use week and lecture groups, professor filters where available, and the resume link to return to your work. In **Sources**, current slides, archives and third-party PDFs have separate groups. Your browser remembers collapsed groups on this device.

## Quick install for Claude Code

[Claude Code setup (PDF)](./Study-Hub-for-Claude.pdf) · [iPhone pairing (PDF)](./Scriptable-Setup-Claude.pdf) · [Cloudflare setup](./Claude-Cloudflare.md)

To practice first, open the [interactive walkthrough](./Study-Hub-Walkthrough.html), choose **Download raw file** and open the saved file in your browser. Select **Claude Code**. Its sample plan and simulated widget work without an account.

**Daily goal** · Pick which tasks count in each block. All assigned resources count initially. In your plan, open **Daily goal**, uncheck any resources you want to keep optional, then save. For example, choose Anki and Bootcamp and leave faculty slides available for reference. Optional work keeps its checkmarks and contributes no time or tasks to the daily goal. Rechecking the resource restores its progress. Hiding a section only changes where it appears.

If your widget is older than **4.36**, update the same connected plan first. Then use **Settings → Check for updates** in Scriptable and run the same paired script. Open **Settings → Count toward daily goal** and save, or make your selection on the web. The next successful sync carries those choices across devices. Separate offline plans keep the choices on each device.

**Already paired?** Widget **4.38** lets you choose resources separately for the Home Screen and Scriptable in **Settings → Resources**. Tap **Update → Update now** when a release is available, or open **Settings → Check for updates** in the Scriptable dashboard. Run the same script again after installation. If you don’t see that setting, [enable the updater once](./Updates.md#update-your-iphone-widget) and keep your pairing.

**Already have a working course?** Keep using it. Skip installation and see [Updates](./Updates.md). If you use regular Claude chat, go to [Try it in Claude](#try-it-in-claude).

For a first installation, open a private course folder in Claude Code. Paste this line into Claude Code and check that the source is `anthonyagba31-sys/Study-Hub` before confirming.

```text
/plugin install study-hub --marketplace anthonyagba31-sys/Study-Hub
```

If your version does not recognize `--marketplace`, use these two commands instead, one at a time. If the marketplace is already registered, use only the second line.

```text
/plugin marketplace add anthonyagba31-sys/Study-Hub
/plugin install study-hub@study-hub
```

Start a new Claude Code session in the same folder. Type `/study-hub` or use the full name `/study-hub:study-hub`. Try this request.

> Help me plan my whole GI block through the final exam. Ask which calendar and lecture sources I want to use. Show me a draft before connecting anything.

The plugin includes the tools. Skip the ZIP installer. Use Python 3.9+ for the course tools and Node.js 24+ for dashboard setup. Save course files in the private folder, outside the plugin. See [Build your own plan](#build-your-own-plan) and [iPhone sync](#optional-iphone-sync) when ready.

## Claude chat downloads

**[Download Study-Hub-Claude.zip](./Study-Hub-Claude.zip)** · [Optional settings form](./Claude-Settings.html) · [ChatGPT instructions](./README.md)

Already have a connected plan? Choose **Updates → Check for updates** to see release notes. Follow [the instructions for your installation](./Updates.md) before changing anything. Daily checks run while the dashboard is open. Turn them off in **Updates** in this browser. Checking leaves your plan, tools and phone untouched. If you’re missing **Updates** or using **Plan.html** in Claude chat, [follow the manual steps](./Updates.md).

Choose **Colors** on the full plan to preview Forest, Midnight, Plum, Rose, Glacier, Linen, or a custom base and accent. **Apply** saves the choice for this plan in this browser. **Cancel** keeps the previous colors. Set iPhone colors separately in Scriptable.

Use your own schedule and slides to plan an entire block. To try it before setup, download [Claude-Sample-Plan.html](./Claude-Sample-Plan.html) with **Download raw file** and open it locally. You can skip Anki, videos, and the iPhone widget.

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

Download **Plan.html** and open it in a browser. The sample spans January 4–15, 2027 and has 15 tasks. On January 4, check *Trace the digestive tract*. The time left should drop from 45 to 30 minutes. January 15 should show an exam even with no tasks.

## Build your own plan

In Claude Code, ask `/study-hub` to open the included **Settings.html** in your private course project. Keep Planning enabled for a dashboard and widget. In regular Claude chat, you can tell Claude your preferences or download [Claude-Settings.html](./Claude-Settings.html) with **Download raw file**, open it locally, and export **choices.json**. Attach the file if you made one. Start with a schedule and lecture slides you’re allowed to share. Keep all personal files outside this repository.

> Use Study Hub to plan my entire GI block from the first class through the final exam. Ask which schedule or Google Calendar to use and whether I want Blackboard or uploaded slides. Confirm my time zone, daily study time, exam dates and selected video libraries. If I select videos, build one watchlist across libraries within my daily budget. Include labs and exams. Cite the slides for each task and flag missing lectures and days over budget. Include the block overview, lecture objectives linked to tasks and sources, recall prompts, gaps and changes, and a review sprint. Include videos and a flashcard preview only as selected. Check each section before delivery. Give me Plan.html, plan.json and choices.json for review. Leave my existing plans, accounts, cards and widgets unchanged.

- **Calendar and lectures** — [Google Calendar](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) needs your own authorized connection. Blackboard requires a permitted way for Claude to read your course. If either is unavailable, attach the schedule or slides. Daily checks require separate setup.
- **Videos, cards and quizzes** — Choose whether to match videos, preview AnKing or in-house cards, or generate practice questions. Card previews support your own yield tags and daily limit. They leave your collection unchanged. Verify any flagged material before studying.
- **Revisions** — Save both JSON files privately. Use **Transfer progress** in the browser plan to back up your checks before switching files, browsers or devices. For updates give Claude your saved files and ask it to preserve the plan ID and existing task IDs. The downloaded page runs locally and has no automatic sync.

For a revision, give Claude your latest plan and settings in your private project and ask

> Add the full detailed views to my current block using my reviewed materials. Keep the same plan ID, unchanged task IDs, saved checks and custom tasks. Show me changes and gaps before replacing anything. If I already sync my widget, keep the existing connection and pairing. For Cloudflare, update the same Worker and database only after I confirm. Verify my saved progress afterward.

## Optional iPhone sync

Open the same private course in Claude Code. If your plan is already paired, keep that connection and skip setup. For a new plan, ask Study Hub to show the hosting choices before connecting anything.

In the included settings form or [Claude Settings](./Claude-Settings.html), choose **Planning & widget → iPhone sync** before exporting choices.json. For Cloudflare, enter the owner key only on your verified dashboard. Scriptable takes the pairing code alone. After pairing, there is no time limit. Disconnect a lost phone from your dashboard or pair a replacement. [Update an older connected dashboard](./Updates.md#keep-your-phone-paired) to keep an active pairing.

- **Browser plan only** is the default. Use Plan.html on one browser without hosting.
- **Cloudflare** keeps your v4.30-based widget connected with your computer off. Use your own Cloudflare account and Claude Code for the one-time setup. Follow the [Cloudflare instructions](./Claude-Cloudflare.md), then the [iPhone guide](./Scriptable-Setup-Claude.pdf). Each student gets a separate dashboard, database and pairing code. Review the data and account limits before deployment.
- **My computer** uses a server you keep awake and reachable through your own private HTTPS address. Ask Study Hub to open `modules/planning/GUIDE.md` in your installed tools.

Use the hosted dashboard for synced checks. Each option starts with its own progress. Back up existing checks first. Keep your owner key, codes, generated files and plan private. Share only the original download.

See [dashboard setup and upgrades](./Desktop-and-video-setup.md) to update a paired plan, use your phone links and recover interrupted edits.

## Continue to another block

In a connected plan, choose **Blocks → Add next block** and review your schedule and slides with your study assistant. Publish the next block as a draft to the same deployment. Preview each draft. Choose **Blocks → Schedule semester**, confirm the dates and select **Save schedule**. Use **Edit semester** to review or change them. [Follow the block guide](./Updates.md#move-to-a-new-block) for the one-time phone script update, automatic switches and private archive.

## Send to notes

Choose **Resources → Send to notes** in Settings. Select Notability, Goodnotes, another app, or skip. For a single batch, use **Sources → Send to notes** in a detailed plan and paste the request into Study Hub. You can also ask to send a lecture directly.

Study Hub checks existing files and notes first. It preserves annotated copies when a lecture changes. For automatic imports, tell your assistant which folders to use and when to check. It needs an available scheduler and access to the chosen app. With no app access you get a manual filing list. Existing students keep their current settings until they opt in.

## Readings and a quieter daily plan

Under **Daily goal**, choose **Verify only** for lecture comparisons or **Verify + read** for untimed assignments. Use **Off** to hide both. For a new edition, give your assistant the year, topics and confirmed page numbers from your copy. Ask it to recheck the references in your own block. Keep the textbook file out of the dashboard and repository.

In **Close the loop**, matched slides and recall prompts share a lecture heading. Each retains its check. Select a daily section heading or **Collapse tabs** to simplify the view. This browser remembers your choices for the block. Collapsing a section leaves the daily goal unchanged.

With widget **4.38**, keep the same script and pairing. In Scriptable Settings, tap a heading to open just that section. The phone remembers each section independently.
