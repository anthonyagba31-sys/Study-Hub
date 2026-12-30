# Update Study Hub without starting over

## Study Hub 1.12.0-beta.11 and widget 4.38

Use ChatGPT **1.12.0-beta.11** or Claude **1.12.0-beta.11-claude.1**. In Scriptable, open your paired widget and choose **Settings → Check for updates**. Install **4.38**, then rerun the same script. Keep your existing pairing. If you already have the current dashboard, this update only requires the phone. For older dashboards, [update the existing plan](#update-a-connected-plan) first.

Tap **×** once to hide the saved-plan reminder for every day of this block on this phone. It stays hidden when you refresh, reopen Scriptable or change the schedule. A dismissal saved in v4.37 carries over for that block.

You can still see the classes under **Classes → Only in the saved plan**. Exam alerts, cancellations and schedule conflicts stay visible. To bring the reminder back, turn on **Settings → Connections → Saved-plan reminders**.

**For an existing deployment**, use the same plan IDs, storage, hostname, credentials and previous build. Back up the current plan and checks. Preserve the migration history. ChatGPT Sites adds `0004_home.sql`. Claude Cloudflare adds `0005_home.sql`. Apply pending migrations in order to the existing database. The local server adds the table when it starts with your existing data folder. The new table stores the paired phone’s hidden resource groups so the dashboard can flag work you might miss. Verify the same checks, custom tasks, preferences, switches and pairing after the upgrade.

Use **Focus** for one assignment at a time, **Standard** for your daily checklist or **Detailed** for the full view. In Focus, **Previous** and **Next** let you browse without checking anything off. Swipe navigation is optional in Scriptable under **Settings → Display mode**.

Open a linked video and choose **Practice from memory** to see one question. **Back to video** returns to the lesson. Checking the video and answering the question are separate actions. The full **Recall** tab is still available.

New Home Screen setups hide Recall and faculty slides. Existing selections carry over. Under **Settings → Resources**, select **Home Screen** or **Scriptable** to change what appears. If hidden work still counts toward your daily goal, select **View** on the reminder to see it. Hiding the same task in two places counts it once. Use **Daily goal** to make a resource optional.

Use week and lecture groups, professor filters where available, and the resume link to return to your work. In **Sources**, current slides, archives and third-party PDFs have separate groups. Your browser remembers collapsed groups on this device.

## Which installation do you have?

- **Existing students** can keep their current setup. Do not rerun an install command in order to update a paired plan.
- **Claude Code marketplace** · Use `/plugin` in Claude Code to manage the installed Study Hub plugin. Review updates there. Keep the same course folder and skip the ZIP installer. A plugin update leaves your deployed plan and widget alone. For an approved dashboard revision, ask `/study-hub` to use the existing settings, previous build and [same deployment](#update-a-connected-plan).
- **Codex global npx installation** means the tool lives outside your course. Before a future tool update, ask your app to identify its installed source and version, back up the tool and review the proposed changes. Keep using the same private course folder. If installed from the GitHub repository, update the global skill from that same source only after approval. Avoid a second project installation. The project installer commands below apply only to project-installed ZIPs.
- **Project ZIP installation** uses the installer and preview below. **Claude chat and offline plans** use the [offline steps](#using-planhtml-offline).

Changing tools alone leaves the deployed dashboard and phone script at their existing versions. Follow the separate dashboard steps only for an approved plan update.

## Daily goals

Both editions and widget **4.38** support a separate daily goal for each block.

**Daily goal** · Pick which tasks count in each block. All assigned resources count initially. In your plan, open **Daily goal**, uncheck any resources you want to keep optional, then save. For example, choose Anki and Bootcamp and leave faculty slides available for reference. Optional work keeps its checkmarks and contributes no time or tasks to the daily goal. Rechecking the resource restores its progress. Hiding a section only changes where it appears.

If your widget is older than **4.36**, update the same connected plan first. Then use **Settings → Check for updates** in Scriptable and run the same paired script. Open **Settings → Count toward daily goal** and save, or make your selection on the web. The next successful sync carries those choices across devices. Separate offline plans keep the choices on each device.

For new blocks, open **Planning & widget → Count toward my daily goal** in Settings.html. Choosing what counts does not turn on a tool or import any cards. Keep using approved faculty material to build the plan even if studying the slides is optional. Your goal filters the daily totals, time, untimed tasks and progress bar. Video library totals still show your complete history.

For a [connected update](#update-a-connected-plan), keep the existing database, project, account and device. Apply only the missing migrations, including the new study_goals table. It stores one selection per account and block. Older phones keep syncing their checks but count everything until updated.

## Send to notes

Choose **Resources → Send to notes** in Settings. Select Notability, Goodnotes, another app, or skip. For a single batch, use **Sources → Send to notes** in a detailed plan and paste the request into Study Hub. You can also ask to send a lecture directly.

Study Hub checks existing files and notes first. It preserves annotated copies when a lecture changes. For automatic imports, tell your assistant which folders to use and when to check. It needs an available scheduler and access to the chosen app. With no app access you get a manual filing list. Existing students keep their current settings until they opt in.

## Dashboard colors

ChatGPT **1.10.0-beta.5** and Claude **1.10.0-beta.5-claude.1** give all six themes equal space. Midnight stays on one line, even when selected. On narrow screens the buttons stack as needed. The change also applies to offline plans.

For a [connected plan](#update-a-connected-plan), update the same deployment and keep your existing course folder, task IDs and storage. Your saved colors and checkmarks stay in place. Keep your current iPhone script and pairing.

## Alternating daily cards

In dashboard **1.10.0-beta.4** and **1.10.0-beta.4-claude.1**, **Colors** controls the tint of every second day card. Both layouts adapt to the sections present that day. Days with Anki assignments have a separate **Today’s Anki decks** card. It follows **Watch plan** or **Daily list** when present. Checking an assignment updates Study Hub only.

Update the existing dashboard in place using the steps below. Retain your plan and task IDs, settings and storage bindings. Hosted plans change when you redeploy them. The widget has a separate updater.

## Update your iPhone widget

With **4.38**, open **Settings → Resources** in Scriptable. Select **Home Screen** or **Scriptable** and use the switches and arrows to show, hide or rearrange groups. The Home Screen starts with Anki first and faculty slides hidden. The expanded plan still shows faculty slides. Use the daily goal separately to decide what counts. Reset applies only to the selected view.

Widget build **4.38** retains the exam countdown on the Home Screen and in the Scriptable dashboard for ChatGPT and Claude. For example, selecting Dec 23 for a Jan 11 exam shows **19 days**. The day before the exam shows **TOMORROW!** and the exam date shows **TODAY!** until the scheduled end time. Previewing a future exam day keeps **TODAY!** visible. If you have build 4.31, use the built-in updater below. Your phone, hosted dashboard and installed study tools each have their own version. A widget update changes only the software in your paired script. Your study plans, progress, preferences and pairing stay in place. Offline previews use a separate script.

### If your widget already has the updater

1. Tap your widget’s **Update** badge. On the small widget, tap the background and use Settings. You can also tap its background and choose **Settings → Check for updates** in the Scriptable dashboard.
2. When an update is available, let pending checks finish syncing. Review the offered version and tap **Update now**. The updater saves a private copy of the previous script as a `.txt` file in **Study Hub Backups** in Scriptable’s Documents folder, alongside your script.
3. Run the **same script** again in Scriptable. Refresh the widget and confirm your checked tasks, colors and pairing. Leave your existing Home Screen widget in place.

The widget checks GitHub for compatible, signed releases once a day during normal refreshes. You choose when to install. The browser’s daily check setting applies only to the dashboard. If a check fails, keep your current script and try again later. If you need to undo an installation, copy the saved text back into the same script and run it again. Keep backups private.

### One-time setup for an older paired script

If you have an original **v4.30 with Blocks** from Study Hub 1.9, you can add the updater **without changing your private site**.

1. Finish syncing, then [download Study-Hub-Setup.js](./Study-Hub-Setup.js) from this repository with **Download raw file**. Save it in **iCloud Drive → Scriptable** as a separate script. Keep the original widget script in place.
2. In Scriptable on your iPhone, run **Study-Hub-Setup** once. If several supported scripts are found, select your paired beta. Check the name and edition, then tap **Update now**. The installer keeps the original name, connection and display settings, with a backup in **Study Hub Backups**.
3. Run your usual widget script again. Check **Settings → Check for updates** for v4.38 or later and verify your existing progress. You can remove only the separate setup script after that. Avoid downloading the older script again from a dashboard that hasn't yet been upgraded.

The installer looks for Scriptable files whose names start with Study Hub, Study_Hub or Study-Hub. It skips unsupported versions, previews and customized code. Future widget releases are verified using the signing key built into the updater. Only a public release check and a generic download go to GitHub. Your study plan and sign-in stay out of these requests.

### Other older scripts

If **Settings → Check for updates** is missing, your script needs the updater once, even if it already supports Blocks. New downloads from a dashboard on 1.10.0-beta.1 or later include it.

1. Sync pending edits on the phone and dashboard. Back up your script privately. [Upgrade your existing connected plan in place](#update-a-connected-plan), keeping the same address, database and account. For a computer-hosted plan, keep the same data folder.
2. On **your own upgraded dashboard**, choose **iPhone widget → Download widget**. Open your original paired script in Scriptable and replace only its contents with the downloaded code. Keep its name and location. Skip new pairing codes and leave other scripts alone.
3. Run the original script again. Verify your checks, colors, paired status and **Settings → Check for updates**. If your old pairing had already expired or been revoked, see [Keep your phone paired](#keep-your-phone-paired).

## Move to a new block

Use one private ChatGPT Site or Claude Cloudflare deployment for multiple courses, with one iPhone pairing. The switcher is available in hosted dashboards starting with 1.9.0-beta.1. Computer-only and offline plans remain separate.

1. **Upgrade once.** Follow [Update a connected plan](#update-a-connected-plan). Widgets from 1.9.0-beta.1 onward support block switches. If your script predates Blocks, [update your paired widget](#update-your-iphone-widget) first. Older scripts keep targeting the original block.
2. **Prepare the next block.** Choose **Blocks → Add next block**. Enter the course, choose Blackboard or uploaded slides and copy the request into your existing Codex or Claude Code project. Confirm the course dates and Google Calendar. Review the draft, sources, missing lectures, study budget, providers and optional flashcard settings. Approve publishing the draft to your same private deployment. The button prepares a request. It cannot read your school accounts by itself.
3. **Preview first.** Refresh your dashboard. Use **Blocks → Preview plan** to inspect a read-only draft. This leaves your live widget alone. Repeat for each upcoming block.
4. **Schedule the semester.** With the hosted dashboard updated to 1.9.0-beta.2 or later, open **Blocks → Schedule semester**. Review the proposed start dates. Choose the blocks you want, set distinct future dates and select **Save schedule**. Reopen **Blocks** to verify every date. An existing single switch carries over. Add any later drafts with **Edit semester**. Use **Cancel switch** to remove one date. Starting with dashboard **1.10.0-beta.3**, **Switch now** keeps every scheduled date. You can open a block early and return to your current one. If you stay in the upcoming block, its date passes without resetting your progress.

If you use an older dashboard, [update your existing connected plan](#update-a-connected-plan) before switching manually. Keep your paired phone and current sync address. Check the dates under **Blocks**. If a prior manual switch cleared a date, enter it again. For an archived block, open **Restore block** and choose **Schedule switch** with a future date. Then check **Edit semester** to confirm the entire schedule.

   Your plan changes on the first refresh after midnight Central on each saved date. Your widget follows on its next successful sync. If you are offline for more than one switch, pending checks sync to their original block and the widget loads the latest due block. The intervening blocks stay in your archive.
5. **Revisit a past course.** Under **Blocks → Cloud archive**, view your past plan and checks or choose **Restore block** to make it current again. Unfinished tasks stay in their original block. Switching never changes Anki.

The cloud keeps the detailed plan, progress and synced custom tasks. Scriptable replaces its previous schedule and progress cache after a successful switch. Personal device-only edits and preferences stay local. Files you have already saved or opened in other apps and private project backups are separate. Private hosting limits still apply. Keep source links when possible. If a build is too large, shorten the new draft or link to materials and leave the current archive intact.

## Keep your phone paired

Starting in 1.8.0-beta.2, a paired iPhone stays connected even if you take a long break. The one-time pairing code still expires after ten minutes. Browser sign-in and any separate hosting credentials follow their own rules.

- **Already connected?** Follow [Update a connected plan](#update-a-connected-plan) for the same Site or Cloudflare Worker and database. Updating the tool alone leaves your current dashboard unchanged. For a computer-hosted plan, restart the upgraded server with the same data folder.
- **After publishing**, open the upgraded dashboard or sync once while the old pairing is active. Check **iPhone widget** for the paired status. An active phone keeps its pairing. For block switching, update the script once as described above.
- **Previously expired or disconnected?** Pair again from your dashboard. Old credentials stay inactive. Your saved progress stays on the same plan.
- **Lost or replaced your phone?** Use **iPhone widget → Disconnect widget**. Pairing a replacement also revokes the previous phone. On ChatGPT Sites, rotate the Site credential as well if a device is lost.

## Check your dashboard

On your connected plan, choose **Updates → Check for updates**. Compare your dashboard version with the latest release, read what changed and decide whether to upgrade. You can keep studying on your current version.

**Don’t see Updates?** Older dashboards need one upgrade in the original project and a fresh deployment to the same address. Start below. Downloading a ZIP alone leaves the live dashboard unchanged.

Daily checks are on by default while the dashboard is open. Turn them off under **Updates** in this browser to check manually. Your server reads a public release file from GitHub without sending your plan, progress, settings or pairing credentials. Checking never installs software, republishes a dashboard or fetches new lectures.

## Downloads for ZIP installations

Use the download in **Updates** or choose your existing setup below. On GitHub, choose **Download raw file** for the ZIP.

| Current setup | Official download |
| --- | --- |
| ChatGPT with one Study Hub entry in Codex | [Study-Hub.zip](./Study-Hub.zip) |
| Codex with separate tools | [Study-Individual.zip](./Study-Individual.zip) · Use **Study-Planning.zip** for your dashboard. Update only the tools you already use. |
| Claude chat or an existing Claude Code project ZIP | [Study-Hub-Claude.zip](./Study-Hub-Claude.zip) |

For phone software, follow [Update your iPhone widget](#update-your-iphone-widget). Never paste someone else’s paired script or share your private deployment files.

## Update a connected plan

1. Let pending changes finish syncing on the dashboard and phone. If anything is still pending, keep that browser and script intact and resolve sync first. Use **Back up checks** and save the file privately.
2. Open your **existing** project in Codex or Claude Code. Use your installed plugin or global skill. Only if you have a project ZIP installation, extract the matching new ZIP outside the course folder and point your app to it. Paste the request below.
3. Review the preview. If everything matches, approve the upgrade and the update to your existing deployment. Reopen the same address in the same browser. Check a completed task, a custom task, your colors and layout, and your paired phone. [Test sync both ways](./Desktop-and-video-setup.md#sync-the-dashboard-with-your-iphone) with a temporary task.

> Review a dashboard update using my installed Study Hub tools. If I use a project ZIP, use the matching official download. Keep a private backup of the tools, previous build, plan, settings, materials and progress. Preview the upgrade first. Preserve my plan and task IDs, custom tasks, checks, preferences, pending edits, account, address, database, credentials and widget pairing. Show me what would change and stop if anything is missing. Wait for my approval before installing or publishing. Rebuild from my existing files in a separate folder. Update only my current deployment. Compare the result with the backup, verify sync and tell me what still needs testing on my phone. Leave my other projects and Anki alone.

### Only for existing project ZIP installations

Run the **new** installer from the matching extracted tool folder. Substitute the existing project path. Preview first.

```sh
python3 -I install.py --project "/path/to/existing-course" --upgrade --dry-run
```

After review and approval, use the same folder and path.

```sh
python3 -I install.py --project "/path/to/existing-course" --upgrade
```

The installer backs up the old tool under `.study-hub-backups` in your private project. If it flags a mismatch or extra files, stop and review the differences. Keep the old installation intact. Use the installed Planning guide for the separate dashboard step.

### Apply an approved dashboard revision

- **ChatGPT Site** — Follow the revision steps in `references/private-site.md` with the previous build. Keep the same owner-only Site and database.
- **Claude on Cloudflare** — Follow [Updates and recovery](./Claude-Cloudflare.md#updates-and-recovery) with the current plan and previous build. Keep the same Worker, database and key.
- **Computer-hosted** — Stop the server before backing up the progress folder. Start the new build with that same folder and address.

Keep your previous build and backups until verification passes. If a check fails, pause further changes and compare with the previous build. Avoid restoring stale progress over newer work. Keep credentials, course files and backups out of chat and GitHub.

## Using Plan.html offline

The offline page links to this guide for manual updates. In Claude chat, keep the ZIP intact and use the [Claude upload steps](./Claude-Start-Here.md#try-it-in-claude). For a local installation, use the installer steps above. Save your current page, editable plan and settings. Use **Transfer progress** to export checks before rebuilding. Request a separate page with the same IDs, then verify your checks and import the backup if needed. Keep the original page until you’ve confirmed the result.

## Readings and a quieter daily plan

Under **Daily goal**, choose **Verify only** for lecture comparisons or **Verify + read** for untimed assignments. Use **Off** to hide both. For a new edition, give your assistant the year, topics and confirmed page numbers from your copy. Ask it to recheck the references in your own block. Keep the textbook file out of the dashboard and repository.

In **Close the loop**, matched slides and recall prompts share a lecture heading. Each retains its check. Select a daily section heading or **Collapse tabs** to simplify the view. This browser remembers your choices for the block. Collapsing a section leaves the daily goal unchanged.

With widget **4.38**, keep the same script and pairing. In Scriptable Settings, tap a heading to open just that section. The phone remembers each section independently.
