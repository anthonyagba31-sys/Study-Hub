# Study Hub
**Classmate beta · 1.12.0-beta.11**

In Scriptable, open your paired widget and choose **Settings → Check for updates**. Install **4.38**, then rerun the same script. Keep your existing pairing. If you already have the current dashboard, this update only requires the phone. For older dashboards, [update the existing plan](./Updates.md#update-a-connected-plan) first.

Tap **×** once to hide the saved-plan reminder for every day of this block on this phone. It stays hidden when you refresh, reopen Scriptable or change the schedule. A dismissal saved in v4.37 carries over for that block.

You can still see the classes under **Classes → Only in the saved plan**. Exam alerts, cancellations and schedule conflicts stay visible. To bring the reminder back, turn on **Settings → Connections → Saved-plan reminders**.

Use **Focus** for one assignment at a time, **Standard** for your daily checklist or **Detailed** for the full view. In Focus, **Previous** and **Next** let you browse without checking anything off. Swipe navigation is optional in Scriptable under **Settings → Display mode**.

Open a linked video and choose **Practice from memory** to see one question. **Back to video** returns to the lesson. Checking the video and answering the question are separate actions. The full **Recall** tab is still available.

New Home Screen setups hide Recall and faculty slides. Existing selections carry over. Under **Settings → Resources**, select **Home Screen** or **Scriptable** to change what appears. If hidden work still counts toward your daily goal, select **View** on the reminder to see it. Hiding the same task in two places counts it once. Use **Daily goal** to make a resource optional.

Use week and lecture groups, professor filters where available, and the resume link to return to your work. In **Sources**, current slides, archives and third-party PDFs have separate groups. Your browser remembers collapsed groups on this device.

## Quick install

**New to Study Hub?** Choose the app you use. Run just its command below. You can build a private plan first and connect your iPhone later.

| App | Setup guide | Optional iPhone sync |
| --- | --- | --- |
| Codex | [Install and plan your block (PDF)](./Study-Hub-for-Codex.pdf) | [ChatGPT Sites + Scriptable (PDF)](./Scriptable-Setup-ChatGPT.pdf) |
| Claude Code | [Install and plan your block (PDF)](./Study-Hub-for-Claude.pdf) | [Cloudflare + Scriptable (PDF)](./Scriptable-Setup-Claude.pdf) |

**Want to try it first?** Open the [interactive walkthrough](./Study-Hub-Walkthrough.html), choose **Download raw file** and open the saved HTML in your browser. Practice with sample data, including a simulated two-way sync. No sign-in required.

**Semester scheduling** · **Switch now** keeps upcoming dates, even if you open a block early and then switch back. [Update your existing dashboard](./Updates.md#update-a-connected-plan) and verify the dates under **Blocks**. Keep your paired phone as is.

## Send to notes

Choose **Resources → Send to notes** in Settings. Select Notability, Goodnotes, another app, or skip. For a single batch, use **Sources → Send to notes** in a detailed plan and paste the request into Study Hub. You can also ask to send a lecture directly.

Study Hub checks existing files and notes first. It preserves annotated copies when a lecture changes. For automatic imports, tell your assistant which folders to use and when to check. It needs an available scheduler and access to the chosen app. With no app access you get a manual filing list. Existing students keep their current settings until they opt in.

**Daily plan** · Cards alternate between white and a tint of your selected dashboard color. On days with Anki assignments, **Today’s Anki decks** follows the Watch plan or Daily list. Check each assignment once to track it across Study Hub. This leaves your Anki collection alone.

**Daily goal** · Pick which tasks count in each block. All assigned resources count initially. In your plan, open **Daily goal**, uncheck any resources you want to keep optional, then save. For example, choose Anki and Bootcamp and leave faculty slides available for reference. Optional work keeps its checkmarks and contributes no time or tasks to the daily goal. Rechecking the resource restores its progress. Hiding a section only changes where it appears.

If your widget is older than **4.36**, update the same connected plan first. Then use **Settings → Check for updates** in Scriptable and run the same paired script. Open **Settings → Count toward daily goal** and save, or make your selection on the web. The next successful sync carries those choices across devices. Separate offline plans keep the choices on each device.

**Widget 4.38** · Open **Settings → Resources** in Scriptable. Choose **Home Screen** or **Scriptable**, then use the switches and arrows to pick which resources appear and in what order. Faculty slides start hidden on the Home Screen and remain available in Scriptable. [Update your existing widget](./Updates.md#update-your-iphone-widget) without rebuilding your plan or pairing again.

**Already paired?** [Add the updater once](./Updates.md#one-time-setup-for-an-older-paired-script) if you have a v4.30 widget with Blocks. Your private plan stays in place. Starting with widget build **4.31**, tap **Update → Update now** or open **Settings → Check for updates**. Both editions back up the old script before installation.


**Already using Study Hub?** Keep your current folder, plan and paired phone. [Update your hosted dashboard](./Updates.md#move-to-a-new-block) and choose **Blocks → Schedule semester** to review upcoming dates together. Your widget follows the saved schedule on its first refresh after midnight Central. Each block keeps its progress.

#### Claude Code

Open a private course folder in **Claude Code**. Paste this line there and review the GitHub source when prompted.

```text
/plugin install study-hub --marketplace anthonyagba31-sys/Study-Hub
```

Open your private course folder in a fresh Claude Code session and type `/study-hub`. See the [Claude Code guide](./Claude-Start-Here.md#quick-install-for-claude-code) for the two-step option. For **Claude chat**, [upload the Claude ZIP](./Claude-Start-Here.md#try-it-in-claude).

#### Codex

On a computer with Git and Node.js installed, run this line in **Terminal**.

```sh
npx skills add anthonyagba31-sys/Study-Hub --global --agent codex
```

Confirm Study Hub if prompted. You can decline the separate `find-skills` offer. Start a new Codex conversation in your private course folder and select `$study-hub`. For a course-only Codex installation, use the [ZIP instructions](#set-up-your-course).

#### Start your block

Use Python 3.9+ for the course tools and Node.js 24+ for dashboard setup. Keep your work in a private course folder outside the installation. Try asking

> Help me plan my entire GI block through the final exam. Ask me which calendar, slide source and study tools I use. Show me a draft before connecting my widget.

Use your Google Calendar for classes, labs and exams, or supply a schedule. Choose Blackboard or uploaded lecture slides. Set a daily time budget and choose any video libraries or flashcards you use. Review the draft before hosting. With Planning enabled, both apps support the v4.30-based Scriptable widget. Continue with [Codex planning](#plan-your-entire-gi-block) or [Claude Code planning](./Claude-Start-Here.md#build-your-own-plan).

### Explore the full plan

**Start here** opens the full block dashboard. Pick a date from the week, see what comes next, and choose a daily list or tasks grouped by resource. When available, the plan includes current faculty slides, assigned video segments, review prompts and flashcard suggestions. Use **Back up checks** to save a copy of your completion marks or **Watched log** for your viewing history.

In a paired plan, the dashboard and widget share one set of assigned tasks. Marking an optional video records it in the web library without adding an assignment. To upgrade, keep your original private site, database, plan ID, assignment IDs and widget pairing. Ask for an in-place update using your current settings. The example files use separate practice data.

- Open **Start here** for daily assignments. Use **Overview** to check exams and the final review sprint.
- In the fictional sample, open **By lecture** and find *Sample microscope lab*. Compare its objectives and figures with the assigned clip *Reading an unlabeled field* in **Video library**. Check the clip, then go back to January 6. The same task should be complete. Optional videos never count toward your total.
- Practice from memory in **Recall**, review missing material and revisions under **Gaps & changes**, and use **Sources** to find the original slides or handouts.
- If you enable **Flashcards**, review the suggested handoff against your card preferences. It leaves your collection unchanged.

### Video libraries and dashboard sync

Pick any combination of **Boards & Beyond (B&B), Bootcamp, Sketchy, Pathoma** and **Other** in Settings. Other accepts one custom name, such as Osmosis. Leave every library unchecked to skip videos. [See how to update an existing plan and sync your iPhone](./Desktop-and-video-setup.md).

**Choose your colors.** Ink & Iris is the dashboard logo. Forest remains the default theme. In the settings form, open **Planning & widget → Dashboard & widget colors** to choose Forest, Midnight, Plum, Rose, Glacier, Linen or Custom for your new plan and widget. Export your choices before building.

Choose **Colors** on the full plan to preview Forest, Midnight, Plum, Rose, Glacier, Linen, or a custom base and accent. **Apply** saves the choice for this plan in this browser. **Cancel** keeps the previous colors. On iPhone, tap the widget background and open **Settings → Widget colors**. Phone colors stay on the phone. If your controls are missing, [update your existing setup](./Desktop-and-video-setup.md#upgrade-an-existing-setup).

### Explore the sample or download the ZIP

For the full set of offline examples, you can download the repository. Both quick installs above work without this step.

1. On GitHub choose **Code → Download ZIP**.
2. Extract the whole folder. Double-click **Start-Here.html** in the extracted folder. Keep the files together. GitHub’s file view shows source code.
3. Choose **Codex** or **Claude Code**, then follow **Install → Preferences → GI block plan → iPhone**. To try the optional offline example, choose **Explore a sample plan**. Select January 4, then check off *Trace the digestive tract*. The remaining time should fall from 45 to 30 minutes. Switch between **By resource** and **Daily list**. Checkmarks belong to your browser.
4. Try **Update-Demo.html** for a simulation of a voluntary update, or **Sample-Quiz.html** for a practice run. No account or installation is needed for these examples.

### Set up your course

If you installed the Codex skill or Claude Code plugin, skip the ZIP installer. Ask Study Hub to open your preferences in your private course project. The remaining steps are for a project-only Codex installation.

You need Codex on a computer, Python 3.9 or newer with time zone support, and your own Blackboard access or lecture files. Setup uses Node 24 or newer. To sync your iPhone with your own private plan, you’ll need Scriptable, [ChatGPT Sites access](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites) and a private way to transfer a Site credential to your iPhone. Each learner uses a separate private folder. No GitHub repository of your own is required.

| Pick one | What to extract |
| --- | --- |
| One entry in Codex | **Study-Hub.zip** includes planning, study videos, flashcards, practice and resource review. Switch modules on or off. |
| Separate entries | Open **Study-Individual.zip** and extract just the tools you want. Include Planning for a dashboard and widget. |

Open a new folder such as **My GI Block** in Codex, away from this download. Give Codex the path to your extracted tool folder and ask

> Install the attached tools in this project only, using the included install.py. Show the installed version. If Planning is included, ask which Google Calendar and slide source to use for my entire GI block. Wait for my choices before accessing any account. Leave my other projects alone.

### Plan your entire GI block

For Claude Code, follow [Build your own plan](./Claude-Start-Here.md#build-your-own-plan). In Codex, use the same private course folder throughout.

1. Ask `$study-hub` to open the included **Settings.html** for your course. If you installed individual tools, open the Study Planning settings. Import your latest profile first if you have one. Enter your course, time zone and daily budget. Keep Planning enabled. Use Video review to select the libraries you have access to.
2. Choose **Blackboard** to use your own authorized GI course and lecture folders, or **Local files** to upload slides or provide a private folder. Export **choices.json** and attach it in your private Codex project. Keep files and sign-in details off GitHub.
3. Name the GI calendar and term. Allow Codex to read GI dates in **Google Calendar**. If access is unavailable, share your course schedule or an exported calendar. For Blackboard, specify the course and folder. If you chose Local files, attach your slides.
4. Paste the request below in Codex or copy it from Settings. Review all weeks, source references and gaps before publishing. Saving preferences alone does not connect accounts or schedule checks.

> Plan my entire GI block from the first class through the final exam using choices.json. Read only my GI classes, labs and exams in Google Calendar. Use the slide source I selected. For Blackboard, read only my authorized GI lecture folders. For Local files, use only the slides I upload. Ask for any missing course or date details. Show each week and its daily tasks, cite slides, and flag missing materials and days over budget. Include the block overview, lecture objectives linked to tasks and sources, recall prompts, gaps and changes, and a review sprint. Include videos and a flashcard preview only as selected. Check each section before delivery. Make a new local draft for review. Leave my accounts, Anki, existing plans and widgets unchanged.

- **Videos** use your own access. Review lecture objectives first, then check access and mute before playback. A transcript alone doesn't establish that a clip was watched.
- **Flashcards** start off. Choose AnKing, in-house, both or neither. Choose exact yield tags or include every tier. A daily cap applies across chosen sources. Blank leaves new cards uncapped. Zero holds new work. Review the suggested matches before using them.
- **Study plans** are drafts. Check coverage against your slides, course objectives and instructor updates. The materials here contain no official course content or commercial assets.
- **Privacy** matters. Keep real course files, login details, choices, progress and exports out of this repository. Use your own approved services. A project folder is separate from this download. Materials provided to external services remain subject to their data policies.

### Publish your private plan and pair your iPhone

For **Claude Code**, follow [Cloudflare setup](./Claude-Cloudflare.md) and the [Claude iPhone guide](./Scriptable-Setup-Claude.pdf).

For **Codex**, follow the [iPhone guide](./Scriptable-Setup-ChatGPT.pdf) or the steps below. Your own ChatGPT Site keeps your assignments, progress and custom tasks together. You can turn off your computer after pairing. GitHub distributes the kit. Each student creates their Site separately.

> Use the Planning module’s private Site guide to create and publish a new owner-only ChatGPT Site for my reviewed study plan under my account. Verify it’s private, then help me activate it and pair my own v4.30-based Scriptable widget with the updater. Leave existing plans, scripts and Anki alone.

1. Open your new Site while signed in. Find the setup code in the local **PRIVATE-SETUP.txt** file and enter it on the Site within 24 hours. Keep the file private.
2. Choose **iPhone widget → Download widget**. Save **Study_Hub.js** in iCloud Drive → Scriptable under a new name. Run it on your iPhone. Confirm it shows your private Site address.
3. Choose **Create pairing code** on your Site. Paste the code into the first field in Scriptable within ten minutes. Ask Codex for a private handoff of this Site’s service token to the second field. This is a sensitive credential for the whole Site. Never put it in chat, a script, a screenshot or this repository. Use only your own trusted devices. If a private transfer is unavailable, stop at the browser plan.
4. Add a large Scriptable Home Screen widget. Choose **Edit Widget** and select your script. Tap its background to see the dashboard. Try **By resource** or **Daily list** and set your colors.
5. Check a task on the phone. Undo it in your open Site and refresh the widget. Test a custom task too. The phone syncs on actions and refreshes. A successfully paired phone stays connected without a time limit, even when idle. Pairing a new phone replaces the previous one. **Disconnect widget** revokes progress access. For a lost device, also rotate that Site’s credential.

Your local preview remains separate. If your account lacks Sites, the Planning guide offers a separate self-hosted option. Only that option needs a running server on your own computer. Daily checks for new lecture files require separate setup.

### Updating and feedback

A date with an exam and no study tasks shows **Exam day**. The countdown moves to the next exam when the current one ends. Adding a task brings back the usual task count. Existing plans keep their current display until you rebuild them with the updated Planning tools.

The connected plan checks for dashboard releases daily while open. The phone checks for compatible widget releases separately during refreshes. You can switch this off under **Updates** in this browser. Choose **Updates → Check for updates** to review the release notes. Follow the steps for your original installation method in the same course folder. Checking leaves your installation, plan and phone untouched. The [upgrade guide](./Updates.md) covers backups, the installer preview, updating the same dashboard and verifying widget sync. Offline plans use the manual guide.

Send the organizer the beta version, device, step, expected result and actual result. Use the example files if possible. Please leave out screenshots of private information, personal decks and lecture material.

### For maintainers

Keep a single discoverable `SKILL.md` at the repository root. The launcher reads the matching ZIP from the same download and checks its inventory and edition against `updates.json`. Publish any future version changes to the feed and corresponding bundles together. Test the Codex skill and Claude Code marketplace plugin with disposable home directories and run `python3 -IBS test_study_hub.py` from a clean checkout.

Study-Kit-Source.zip contains the editable modules, installer, tests and fictional fixtures. See its README for the rebuild commands. Use disposable projects for testing. Keep class materials and personal progress in separate folders.

See [dashboard setup](./Desktop-and-video-setup.md) for phone links, video libraries, colors and recovering interrupted edits.

## Readings and a quieter daily plan

Under **Daily goal**, choose **Verify only** for lecture comparisons or **Verify + read** for untimed assignments. Use **Off** to hide both. For a new edition, give your assistant the year, topics and confirmed page numbers from your copy. Ask it to recheck the references in your own block. Keep the textbook file out of the dashboard and repository.

In **Close the loop**, matched slides and recall prompts share a lecture heading. Each retains its check. Select a daily section heading or **Collapse tabs** to simplify the view. This browser remembers your choices for the block. Collapsing a section leaves the daily goal unchanged.

With widget **4.38**, keep the same script and pairing. In Scriptable Settings, tap a heading to open just that section. The phone remembers each section independently.
