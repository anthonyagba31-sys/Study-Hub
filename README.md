# Study Hub
**Classmate beta · 1.3.0-beta.1**

Build your own study schedule from your class materials. Choose the tools you use, your daily time budget and how you want to review. The examples use fictional data. Both installation options include the same v4.30-based widget when you choose Planning. The sample plan is a standalone browser exercise.

### Try it on your computer

1. On GitHub choose **Code → Download ZIP**. If a classmate sent you a ZIP, start with that.
2. Extract the whole folder. Double-click **Start-Here.html** in the extracted folder. Keep the files together. GitHub’s file view shows source code.
3. Choose **Open sample plan**. Select January 4, then check off *Trace the digestive tract*. The remaining time should fall from 45 to 30 minutes. Switch between **By resource** and **Daily list**. Checkmarks belong to your browser.
4. Try **Update-Demo.html** for a simulation of a voluntary update, or **Sample-Quiz.html** for a practice run. No account or installation is needed for these examples.

### Set up your course

You need Codex on a computer, Python 3.9 or newer with time zone support, and your own lecture files. Setup uses Node 24 or newer. To sync your iPhone with your own private plan, you’ll need Scriptable, [ChatGPT Sites access](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites) and a private way to transfer a Site credential to your iPhone. Each learner uses a separate private folder. No GitHub repository of your own is required.

| Pick one | What to extract |
| --- | --- |
| One entry in Codex | **Study-Hub.zip** includes planning, study videos, flashcards, practice and resource review. Switch modules on or off. |
| Separate entries | Open **Study-Individual.zip** and extract just the tools you want. Include Planning for a dashboard and widget. |

Open a new folder such as **My GI Block** in Codex, away from this download. Give Codex the path to your extracted tool folder and ask

> Install the attached tools in this project only, using the included install.py. Show the installed version. Leave my other projects and accounts alone.

Open the project again if needed. Open Settings.html in your extracted tool, export choices.json and give it to Codex with the dates and one lecture you’re authorized to use. For individual tools import your latest profile before editing. Get a first draft by asking

> Apply my settings. Use only this lecture and my dates to build one study day and show me the source slides, gaps and anything over budget. Keep my accounts and Anki unchanged. If Planning is enabled, make a local preview of my personal dashboard in a new folder.

- **Videos** use your own access. Review lecture objectives first, then check access and mute before playback. A transcript alone doesn't establish that a clip was watched.
- **Flashcards** start off. Choose AnKing, in-house, both or neither. Choose exact yield tags or include every tier. A daily cap applies across chosen sources. Blank leaves new cards uncapped. Zero holds new work. Review the suggested matches before using them.
- **Study plans** are drafts. Check coverage against your slides, course objectives and instructor updates. The materials here contain no official course content or commercial assets.
- **Privacy** matters. Keep real course files, login details, choices, progress and exports out of this repository. Use your own approved services. A project folder is separate from this download. Materials provided to external services remain subject to their data policies.

### Publish your private plan and pair your iPhone

Your own ChatGPT Site keeps your assignments, progress and custom tasks together. You can turn off your computer after pairing. GitHub distributes the kit. Each student creates their Site separately.

> Use the Planning module’s private Site guide to create and publish a new owner-only ChatGPT Site for my reviewed study plan under my account. Verify it’s private, then help me activate it and pair my own v4.30 Scriptable widget. Leave existing plans, scripts and Anki alone.

1. Open your new Site while signed in. Find the setup code in the local **PRIVATE-SETUP.txt** file and enter it on the Site within 24 hours. Keep the file private.
2. Choose **Widget → Download widget**. Save **Study_Hub.js** in iCloud Drive → Scriptable under a new name. Run it on your iPhone. Confirm it shows your private Site address.
3. Choose **Create pairing code** on your Site. Paste the code into the first field in Scriptable within ten minutes. Ask Codex for a private handoff of this Site’s service token to the second field. This is a sensitive credential for the whole Site. Never put it in chat, a script, a screenshot or this repository. Use only your own trusted devices. If a private transfer is unavailable, stop at the browser plan.
4. Add a large Scriptable Home Screen widget. Choose **Edit Widget** and select your script. Tap its background to see the dashboard. Try **By resource** or **Daily list** and set your colors.
5. Check a task on the phone. Undo it in your open Site and refresh the widget. Test a custom task too. The phone syncs on actions and refreshes. Pairing replaces a previous phone and lasts 90 days. **Disconnect widget** revokes progress access. For a lost device, also rotate that Site’s credential.

Your local preview remains separate. If your account lacks Sites, the Planning guide offers a separate self-hosted option. Only that option needs a running server on your own computer. Daily checks for new lecture files require separate setup.

### Updating and feedback

Installing a new release is optional. Keep a backup of the old tool outside the project. Move the old tool folder out of skill discovery and install the new copy into the same project. The installer refuses to overwrite an existing tool. Keep your preferences and coursework. A rebuild is a separate choice. Preserve the plan ID and unchanged task IDs, give replacement tasks new IDs and use the same private Site and database for revisions. If you chose self-hosting, stop the server and back up the progress folder before switching builds. Legacy offline checklists have separate progress and do not migrate automatically. An updated tool doesn't silently rewrite an installed widget.

Send the organizer the beta version, device, step, expected result and actual result. Use the example files if possible. Please leave out screenshots of private information, personal decks and lecture material.

### For maintainers

Study-Kit-Source.zip contains the editable modules, installer, tests and fictional fixtures. See its README for the rebuild commands. Use disposable projects for testing. Keep class materials and personal progress in separate folders.
