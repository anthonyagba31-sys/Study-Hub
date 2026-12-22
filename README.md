# Study Hub
**Classmate beta · 1.7.0-beta.1**

[Using Claude? Start here.](./Claude-Start-Here.md)

Plan your entire GI block from the first class through your final exam. Use Google Calendar for classes, labs and exams, then choose Blackboard or uploaded lecture slides for daily assignments. Choose the tools you use, your daily time budget and how you want to review. The examples use fictional data. Both installation options include the same v4.30-based widget when you choose Planning. The sample plan is a standalone browser exercise.

### Explore the full plan

**Start here** opens the full block dashboard. Pick a date from the week, see what comes next, and choose a daily list or tasks grouped by resource. When available, the plan includes current faculty slides, assigned video segments, review prompts and flashcard suggestions. Use **Back up checks** to save a copy of your completion marks or **Watched log** for your viewing history.

In a paired plan, the dashboard and widget share one set of assigned tasks. Marking an optional video records it in the web library without adding an assignment. To upgrade, keep your original private site, database, plan ID, assignment IDs and widget pairing. Ask for an in-place update using your current settings. The example files use separate practice data.

- Open **Start here** for daily assignments. Use **Overview** to check exams and the final review sprint.
- In the fictional sample, open **By lecture** and find *Sample microscope lab*. Compare its objectives and figures with the assigned clip *Reading an unlabeled field* in **Video library**. Check the clip, then go back to January 6. The same task should be complete. Optional videos never count toward your total.
- Practice from memory in **Recall**, review missing material and revisions under **Gaps & changes**, and use **Sources** to find the original slides or handouts.
- If you enable **Flashcards**, review the suggested handoff against your card preferences. It leaves your collection unchanged.

### Video libraries and desktop widget

Pick any combination of **Boards & Beyond (B&B), Bootcamp, Sketchy, Pathoma** and **Other** in Settings. Other accepts one custom name, such as Osmosis. Leave every library unchecked to skip videos. [See how to update an existing plan and sync a desktop widget](./Desktop-and-video-setup.md).

**Choose your colors.** Ink & Iris is the desktop logo. Forest remains the default theme. In the settings form, open **Planning & widget → Dashboard & widget colors** to choose Forest, Midnight, Plum, Rose, Glacier, Linen or Custom for your new plan and widget. Export your choices before building.

Choose **Colors** on the full plan to preview Forest, Midnight, Plum, Rose, Glacier, Linen, or a custom base and accent. **Apply** saves the choice for this plan in this browser. **Cancel** keeps the previous colors. The desktop widget shares the browser choice. On iPhone, tap the widget background and open **Settings → Widget colors**. Phone colors stay on the phone. If your controls are missing, [update your existing setup](./Desktop-and-video-setup.md#upgrade-an-existing-setup).

### Get started

1. On GitHub choose **Code → Download ZIP**. If a classmate sent you a ZIP, start with that.
2. Extract the whole folder. Double-click **Start-Here.html** in the extracted folder. Keep the files together. GitHub’s file view shows source code.
3. For your own block, follow **Install → Preferences → GI block plan → iPhone**. To try the optional offline example, choose **Explore a sample plan**. Select January 4, then check off *Trace the digestive tract*. The remaining time should fall from 45 to 30 minutes. Switch between **By resource** and **Daily list**. Checkmarks belong to your browser.
4. Try **Update-Demo.html** for a simulation of a voluntary update, or **Sample-Quiz.html** for a practice run. No account or installation is needed for these examples.

### Set up your course

You need Codex on a computer, Python 3.9 or newer with time zone support, and your own Blackboard access or lecture files. Setup uses Node 24 or newer. To sync your iPhone with your own private plan, you’ll need Scriptable, [ChatGPT Sites access](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites) and a private way to transfer a Site credential to your iPhone. Each learner uses a separate private folder. No GitHub repository of your own is required.

| Pick one | What to extract |
| --- | --- |
| One entry in Codex | **Study-Hub.zip** includes planning, study videos, flashcards, practice and resource review. Switch modules on or off. |
| Separate entries | Open **Study-Individual.zip** and extract just the tools you want. Include Planning for a dashboard and widget. |

Open a new folder such as **My GI Block** in Codex, away from this download. Give Codex the path to your extracted tool folder and ask

> Install the attached tools in this project only, using the included install.py. Show the installed version. If Planning is included, ask which Google Calendar and slide source to use for my entire GI block. Wait for my choices before accessing any account. Leave my other projects alone.

### Plan your entire GI block

1. Reopen the project if needed. In your extracted Study Hub or Study Planning folder, open **Settings.html**. Import your latest profile first if you have one. Enter your course, time zone and daily budget. Keep Planning enabled. Use Video review to select the libraries you have access to.
2. Choose **Blackboard** to use your own authorized GI course and lecture folders, or **Local files** to upload slides or provide a private folder. Export **choices.json** and attach it in your private Codex project. Keep files and sign-in details off GitHub.
3. Name the GI calendar and term. Allow Codex to read GI dates in **Google Calendar**. If access is unavailable, share your course schedule or an exported calendar. For Blackboard, specify the course and folder. If you chose Local files, attach your slides.
4. In **Start-Here.html → GI block plan**, copy the plan request, or use the matching request in Settings. Review all weeks, source references and gaps before publishing. Saving preferences alone does not connect accounts or schedule checks.

> Plan my entire GI block from the first class through the final exam using choices.json. Read only my GI classes, labs and exams in Google Calendar. Use the slide source I selected. For Blackboard, read only my authorized GI lecture folders. For Local files, use only the slides I upload. Ask for any missing course or date details. Show each week and its daily tasks, cite slides, and flag missing materials and days over budget. Include the block overview, lecture objectives linked to tasks and sources, recall prompts, gaps and changes, and a review sprint. Include videos and a flashcard preview only as selected. Check each section before delivery. Make a new local draft for review. Leave my accounts, Anki, existing plans and widgets unchanged.

- **Videos** use your own access. Review lecture objectives first, then check access and mute before playback. A transcript alone doesn't establish that a clip was watched.
- **Flashcards** start off. Choose AnKing, in-house, both or neither. Choose exact yield tags or include every tier. A daily cap applies across chosen sources. Blank leaves new cards uncapped. Zero holds new work. Review the suggested matches before using them.
- **Study plans** are drafts. Check coverage against your slides, course objectives and instructor updates. The materials here contain no official course content or commercial assets.
- **Privacy** matters. Keep real course files, login details, choices, progress and exports out of this repository. Use your own approved services. A project folder is separate from this download. Materials provided to external services remain subject to their data policies.

### Publish your private plan and pair your iPhone

Your own ChatGPT Site keeps your assignments, progress and custom tasks together. You can turn off your computer after pairing. GitHub distributes the kit. Each student creates their Site separately.

> Use the Planning module’s private Site guide to create and publish a new owner-only ChatGPT Site for my reviewed study plan under my account. Verify it’s private, then help me activate it and pair my own v4.30 Scriptable widget. Leave existing plans, scripts and Anki alone.

1. Open your new Site while signed in. Find the setup code in the local **PRIVATE-SETUP.txt** file and enter it on the Site within 24 hours. Keep the file private.
2. Choose **iPhone widget → Download widget**. Save **Study_Hub.js** in iCloud Drive → Scriptable under a new name. Run it on your iPhone. Confirm it shows your private Site address.
3. Choose **Create pairing code** on your Site. Paste the code into the first field in Scriptable within ten minutes. Ask Codex for a private handoff of this Site’s service token to the second field. This is a sensitive credential for the whole Site. Never put it in chat, a script, a screenshot or this repository. Use only your own trusted devices. If a private transfer is unavailable, stop at the browser plan.
4. Add a large Scriptable Home Screen widget. Choose **Edit Widget** and select your script. Tap its background to see the dashboard. Try **By resource** or **Daily list** and set your colors.
5. Check a task on the phone. Undo it in your open Site and refresh the widget. Test a custom task too. The phone syncs on actions and refreshes. Pairing replaces a previous phone and lasts 90 days. **Disconnect widget** revokes progress access. For a lost device, also rotate that Site’s credential.

Your local preview remains separate. If your account lacks Sites, the Planning guide offers a separate self-hosted option. Only that option needs a running server on your own computer. Daily checks for new lecture files require separate setup.

### Updating and feedback

A date with an exam and no study tasks shows **Exam day**. The countdown moves to the next exam when the current one ends. Adding a task brings back the usual task count. Existing plans keep their current display until you rebuild them with the updated Planning tools.

Installing a new release is optional. Keep a backup of the old tool outside the project. Move the old tool folder out of skill discovery and install the new copy into the same project. The installer refuses to overwrite an existing tool. Keep your preferences and coursework. A rebuild is a separate choice. Preserve the plan ID and unchanged task IDs, give replacement tasks new IDs and use the same private Site and database for revisions. If you chose self-hosting, stop the server and back up the progress folder before switching builds. Legacy offline checklists have separate progress and do not migrate automatically. An updated tool doesn't silently rewrite an installed widget.

To upgrade an existing connected plan, use this request in the same project after installing the update.

> Add the full detailed views to my current block using my reviewed materials. Keep the same plan ID, unchanged task IDs, saved checks, custom tasks and widget pairing. Show me the changes and gaps before publishing. After I confirm, update the same private Site and database and verify my existing progress.

Send the organizer the beta version, device, step, expected result and actual result. Use the example files if possible. Please leave out screenshots of private information, personal decks and lecture material.

### For maintainers

Study-Kit-Source.zip contains the editable modules, installer, tests and fictional fixtures. See its README for the rebuild commands. Use disposable projects for testing. Keep class materials and personal progress in separate folders.

This release adds private file links, slide and page references, section filters, review details, exam end times and recovery for interrupted edits. See [desktop setup and upgrades](./Desktop-and-video-setup.md).
