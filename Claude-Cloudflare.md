# Study Hub for Claude · Sync with your computer off

Use your own Cloudflare account for **one student, one plan and one paired iPhone**. A Worker serves the dashboard and D1 saves progress. After setup, your phone and the hosted dashboard can sync over the internet even when Claude Code is closed and your computer is off. The downloaded Plan.html and the computer-hosted version keep their own checks. Existing progress does not transfer automatically.

Already paired? Choose **Updates → Check for updates**. If the button is missing, follow the [upgrade guide](https://github.com/anthonyagba31-sys/Study-Hub/blob/main/Updates.md) and [update your existing Worker](#updates-and-recovery) once. Skip first-time setup and pairing.

## Start in Claude Code

1. Use the [Claude Code plugin](./Claude-Start-Here.md#quick-install-for-claude-code) or your existing installation. Keep your reviewed plan.json and choices.json in your **private course folder outside Git**. In Settings, choose **Planning & widget → iPhone sync → Cloudflare**. This records your preference only. If you have already used Plan.html, choose **Transfer progress** to save a backup.
2. Open the folder in [Claude Code](https://code.claude.com/docs/en/overview). You need Python 3.9+, Node.js 24+, npm, Wrangler 4, and your own [Cloudflare account](https://dash.cloudflare.com/). Use a personal account where only you have access. Set up your account’s [workers.dev subdomain](https://developers.cloudflare.com/workers/configuration/routing/workers-dev/). Leave existing subdomains unchanged.
3. Give Claude Code this request.

> Use my installed Study Hub tools and follow modules/planning/references/cloudflare.md. Skip installation. Use my reviewed plan.json and choices.json. Show me the Cloudflare account, expected limits, new resources and data that will leave my computer. Wait for my approval before creating resources and deploying. Never read my key into chat or log it. Leave existing plans, widgets and Anki alone. After setup, give me the dashboard address and walk me through pairing.

Use the next section if you want to check what Claude Code does. You can skip to **Pair your iPhone** once it has deployed the plan.

## Setup commands for Claude Code

Run these examples from the private course folder on Mac or Linux. Ask `/study-hub` for the absolute path to `modules/planning` in the current tools. Set `P` to that path. Stop on any error. Never overwrite an existing skill, Worker, database or script.

```sh
P="/absolute/path/to/modules/planning"
python3 --version
node --version
npm --version
npx wrangler@4 login
npx wrangler@4 whoami
NAME=$(python3 -IB "$P/scripts/cloudflare.py" --new-name)
echo "$NAME"
```

**Before creating anything**, verify the account and proposed name in the Cloudflare dashboard. Sign in yourself in the browser. Keep credentials and prompts for verification out of chat. Review [Worker costs](https://developers.cloudflare.com/workers/platform/pricing/) and [D1 limits and costs](https://developers.cloudflare.com/d1/platform/pricing/). Sync may pause at free limits. Do not enable paid services on the student’s behalf.

Use only approved task descriptions, dates, references and links. Leave out raw lectures, student and patient identifiers, deck contents, private links and credentials. Review what will be sent with the student. The login screen is publicly reachable. The Worker contains the plan, and the database stores progress, custom tasks and sign-in records. People who administer this account could access that data. If these terms are unsuitable, use the local plan.

With the student’s approval, replace the values in quotes below. Use the 32-character account ID from **whoami**. For an address ending in `.my-prefix.workers.dev`, the subdomain is just `my-prefix`.

```sh
export CLOUDFLARE_ACCOUNT_ID="your-account-id"
SUBDOMAIN="your-workers-dev-prefix"
npx wrangler@4 d1 create "$NAME"
```

Save the new database UUID from the [D1 creation step](https://developers.cloudflare.com/d1/get-started/). Decline automatic configuration edits if offered. If the name is already taken, stop and choose a fresh name. Do not connect to an existing database.

```sh
DB_ID="your-new-database-uuid"
python3 -IB "$P/scripts/cloudflare.py" --input plan.json --settings choices.json \
  --name "$NAME" --subdomain "$SUBDOMAIN" --account-id "$CLOUDFLARE_ACCOUNT_ID" \
  --database-id "$DB_ID" --out cloud-v1
(cd cloud-v1/worker && npx wrangler@4 deploy --dry-run)
```

**Review before publishing.** Check cloud-v1/REVIEW.json privately, compare the address in binding.json and the account, name and database ID in worker/wrangler.jsonc with Cloudflare. Stop if anything differs. The student should save the 64-character owner key from cloud-v1/OWNER-KEY.txt in a password manager. Never display it in a chat, terminal, URL or screenshot. Keep the entire project private. Publish only through the generated worker directory. Never serve the project as static files.

After approval for the verified destination and data, apply the migrations through `0005_home.sql`. Confirm that each one succeeded before deploying.

```sh
cd cloud-v1/worker
npx wrangler@4 d1 migrations apply DB --remote
npx wrangler@4 deploy
cd ../..
```

Open the matching `https://NAME.SUBDOMAIN.workers.dev` address. The signed-out view should ask for the owner key and show no coursework. If Cloudflare returns a different address or requests an overwrite, stop and check the account and configuration.

## Pair your iPhone

1. Paste the **owner key** on your verified dashboard and tap **Open my plan**. Bookmark the address. The browser session lasts seven days unless you sign out.
2. Install [Scriptable](https://apps.apple.com/us/app/scriptable/id1405459188). On the dashboard, select **iPhone widget → Download widget**. Save **Study_Hub_Claude.js** in iCloud Drive → Scriptable. Keep any existing script by using a fresh name.
3. Run the new script in Scriptable and verify the address on **Pair Study Hub**. On the dashboard choose **Create pairing code → Copy code**. Paste it under **One-time code** and tap **Pair widget** within ten minutes. Only the newest unused code works. Keep it private. The owner key belongs on the dashboard only.
4. Long-press the Home Screen, choose **Edit → Add Widget → Scriptable** and add the large widget. Long-press it, tap **Edit Widget** and choose your new script. Leave **Parameter** blank.
5. Close your laptop. Check a task on the widget. Open the hosted dashboard on your phone, confirm the check, undo it there and refresh the widget. Signing out of the browser leaves the phone paired. The phone needs internet to sync and iOS can delay refreshes.

## Updates and recovery

- **Study Hub upgrade** — Let queued edits sync. After upgrading the Claude tool, use the backup and revision steps below with your current `plan.json` in place of `new-plan.json`. Keep the owner key, browser session and paired script. Compare progress, custom tasks, preferences and paired status before and after deployment.
- **Missing checks** — Verify the address, connectivity and account limits. Open the widget background and select **Settings → Plan sync → Sync now**. Let queued changes finish before disconnecting. The downloaded Plan.html stays separate.
- **Lost phone** — Choose **iPhone widget → Disconnect widget**. Pairing a new phone replaces the previous one. Pairing has no time limit, even after inactivity. The ten-minute code is only for setup. Signing back into the dashboard is separate.
- **Upgrading from an older release** — Update the same Worker with its original database. Open the updated dashboard or sync once while your current pairing is active. If it already expired, create a fresh code. For phone software, use **Settings → Check for updates** in the Scriptable dashboard. If missing, sync and back up your paired script, then choose **iPhone widget → Download widget** on this same upgraded Worker. Replace only the contents of the existing script once. Keep its name and run it again. Later, tap **Update → Update now** on the widget to back up and install a compatible release. Run the same script again.
- **New lectures** — Keep private backups of plan.json, choices.json and the entire cloud-v1 directory. Back up your D1 data privately before changes. Keep the original plan ID and the IDs of unchanged tasks. Save the revision as new-plan.json. In the private project folder, run the following steps using the latest deployment folder for `--previous` and a new folder for `--out`.

```sh
P="/absolute/path/to/modules/planning"  # Confirm the current path with /study-hub first
python3 -IB "$P/scripts/cloudflare.py" --input new-plan.json --settings choices.json \
  --previous cloud-v1 --out cloud-v2
(cd cloud-v2/worker && npx wrangler@4 deploy --dry-run)
```

Review the revised data and verify the **same** account, Worker, address and D1 database. After approval, run these commands from the new Worker folder.

```sh
cd cloud-v2/worker
npx wrangler@4 d1 migrations list DB --remote
npx wrangler@4 d1 migrations apply DB --remote
npx wrangler@4 d1 migrations list DB --remote
```

Apply only pending migrations. Confirm that no migrations remain through `0005_home.sql` before running `npx wrangler@4 deploy`. The new table stores the hidden Home Screen resource groups for the current pairing across blocks. Update the widget to 4.37 on the same phone, then sync once. Existing visibility choices carry over and daily goal choices remain separate. Keep the original migration history and database. Refresh both devices and confirm a previously completed task. Removing or changing a task ID can hide its previous check. Updating the GitHub download alone does not deploy a student’s plan or fetch new lectures.

- **Lost or exposed key** — Use the same revision procedure with the current plan and add `--rotate-owner` to the Python command. Save the fresh key privately. Deploying this change invalidates old browser sessions. Sign in with the new key, disconnect any paired widget and pair your own phone again. Retain the latest binding and migration for future updates.
- **Stop hosting** — Save any needed progress privately first. Disconnect the widget. In your account, identify this exact Worker and D1 database using binding.json. Removing the Worker stops access. Deleting the database also removes saved progress. Never remove a resource from another project.

## Sync the dashboard with your iPhone

Sign in to the dashboard in your browser. Use **Refresh** or **↻ Sync now** to check for new progress. If your iPhone is already paired, you do not need another code. The iPhone picks up changes when Scriptable runs or refreshes. Keep the downloaded offline Plan.html separate.

## Private files

By default, use source labels and verified links. To include approved files, place only the learner’s own authorized copies in a private folder named materials. A source with URL `materials/lectures/unit-1.pdf` refers to `lectures/unit-1.pdf` inside that folder. Link the task’s `attachmentId` to the source ID. Pass `--materials /path/to/materials` to the builder at every build, including updates. Keep portable paths in your editable plan. The builder packages referenced PDF, CSV, JSON and Markdown files only. Keep these files out of the shared kit. Never reuse another student’s private site links or include passwords, tokens, classmates’ data or deck contents.

Use the same private site and database, the existing plan ID, the previous build via `--previous` and stable assignment IDs. Verify the signed-in links, check that signed-out access is blocked and compare progress and paired status before and after updating. Keep a private rollback copy.

## Add a block to a paired plan

Use the existing private project and latest deployed build. Keep each course's input plan, settings and handouts in its own subfolder. Begin with the active course's settings as editable defaults. Confirm the new course and term, relevant Google Calendar, Blackboard or uploaded lectures, time budget, video providers, optional flashcard choices, yield filters and new-card limits. Respect the existing permissions. Do not change Anki, start recurring checks or sign into unrelated services. Build the full block through the final, including any gaps or unknown dates for the learner to verify.

Review the draft with the learner before deployment. Use a fresh unique plan ID, the same time zone, and distinct paths for different handouts. Reuse existing private links where possible. Keep a private backup. Add the draft to the latest deployment using --previous and --add-block. Verify the owner, address, original plan ID, database, all prior blocks, existing checks and paired phone before and after. Never publish private files to a public repository. For a revision of an existing block use its own ID and omit --add-block. Preserve all existing dates, task IDs and video IDs. Use the most recent complete deployment as --previous every time.

Use **Blocks → Schedule semester** to queue approved drafts on the hosted dashboard. Review the proposed dates against the course calendar, exclude any unwanted blocks and choose **Save schedule**. New drafts never join a saved schedule automatically. Verify each scheduled date, the current block, progress and phone pairing. Use **Edit semester** to revise dates. Canceling one switch preserves the others. **Switch now** keeps every saved date, even when you open a scheduled block early. If that block is already active on its date, it stays active with its progress intact. Use **Cancel switch** to remove a date. Leave dates unchanged unless the student requests scheduling.

Each switch takes effect on the first refresh after midnight Central. After a long gap, the dashboard and phone catch up to the latest due block. Earlier blocks stay in the cloud archive with their own progress. Let pending edits sync to their original block. Keep the current phone pairing. A widget that supports Blocks can follow the schedule. For a script without Blocks or the updater, use the one-time widget upgrade steps before relying on those features.

### Add a draft to the existing Worker

From the same private course project, use the new block’s files and the latest deployment folder. Set P to the current Planning module. Include --materials for new approved attachments when necessary.

```sh
python3 -IB "$P/scripts/cloudflare.py" --input next/plan.json --settings next/choices.json --previous cloud-v1 --add-block --out cloud-v2
(cd cloud-v2/worker && npx wrangler@4 deploy --dry-run)
```

Verify the private build, all original assignments and the same account, Worker, D1 binding and address. After approval, apply only pending migrations and publish from the new worker folder.

```sh
(cd cloud-v2/worker && npx wrangler@4 d1 migrations apply DB --remote && npx wrangler@4 deploy)
```

Keep 0001_start.sql and 0002_blocks.sql intact. Apply any missing migrations in order, including 0003_semester.sql, 0004_goals.sql and 0005_home.sql on the same database before deploying the new Worker. Preserve study_goals and study_home along with progress, pairing and scheduled blocks. The existing scheduled date stays in place. Never reset the database, create a new Worker or rotate keys to add a draft.
