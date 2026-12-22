# Update Study Hub without starting over

## Which installation do you have?

- **Existing students** can keep their current setup. Do not rerun an install command in order to update a paired plan.
- **Claude Code marketplace** · Use `/plugin` in Claude Code to manage the installed Study Hub plugin. Review updates there. Keep the same course folder and skip the ZIP installer. A plugin update leaves your deployed plan and widget alone. For an approved dashboard revision, ask `/study-hub` to use the existing settings, previous build and [same deployment](#update-a-connected-plan).
- **Codex global npx installation** means the tool lives outside your course. Before a future tool update, ask your app to identify its installed source and version, back up the tool and review the proposed changes. Keep using the same private course folder. If installed from the GitHub repository, update the global skill from that same source only after approval. Avoid a second project installation. The project installer commands below apply only to project-installed ZIPs.
- **Project ZIP installation** uses the installer and preview below. **Claude chat and offline plans** use the [offline steps](#using-planhtml-offline).

Changing tools alone leaves the deployed dashboard and phone script at their existing versions. Follow the separate dashboard steps only for an approved plan update.

## Keep your phone paired

Starting in 1.8.0-beta.2, a paired iPhone stays connected even if you take a long break. The one-time pairing code still expires after ten minutes. Browser sign-in and any separate hosting credentials follow their own rules.

- **Already connected?** Follow [Update a connected plan](#update-a-connected-plan) for the same Site or Cloudflare Worker and database. Updating the tool alone leaves your current dashboard unchanged. For a computer-hosted plan, restart the upgraded server with the same data folder.
- **After publishing**, open the upgraded dashboard or sync once while the old pairing is active. Check **iPhone widget** for the paired status. No new script or setup code is needed for an active phone.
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

**No iPhone update is needed for 1.8.0-beta.2.** Keep your existing Scriptable script and pairing. Update the phone script only if a future release specifically requires it.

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
