# Study Hub
**Classmate beta · 1.1.1-beta.2**

Build your own study schedule from your class materials. Choose the tools you use, your daily time budget and how you want to review. The examples use fictional data.

### Try it on your computer

1. On GitHub choose **Code → Download ZIP**. If a classmate sent you a ZIP, start with that.
2. Extract the whole folder. Double-click **Start-Here.html** in the extracted folder. Keep the files together. GitHub’s file view shows source code.
3. Choose **Open sample plan**. Select January 4, then check off *Trace the digestive tract*. The remaining time should fall from 45 to 30 minutes. Switch between **By resource** and **Daily list**. Checkmarks belong to your browser.
4. Try **Update-Demo.html** for a simulation of a voluntary update, or **Sample-Quiz.html** for a practice run. No account or installation is needed for these examples.

### Set up your course

You need Codex on a computer, Python 3.9 or newer with time zone support, and your own lecture files. For an iPhone widget you also need Scriptable. Each learner uses a separate private folder. No GitHub repository of your own is required.

| Pick one | What to extract |
| --- | --- |
| One entry in Codex | **Study-Hub.zip** includes planning, study videos, flashcards, practice and resource review. Switch modules on or off. |
| Separate entries | Open **Study-Individual.zip** and extract just the tools you want. Include Planning for a dashboard and widget. |

Open a new folder such as **My GI Block** in Codex, away from this download. Give Codex the path to your extracted tool folder and ask

> Install the attached tools in this project only, using the included install.py. Show the installed version. Leave my other projects and accounts alone.

Open the project again if needed. Open Settings.html in your extracted tool, export choices.json and give it to Codex with the dates and one lecture you’re authorized to use. For individual tools import your latest profile before editing. Get a first draft by asking

> Apply my settings. Use only this lecture and my dates to build one study day and show me the source slides, gaps and anything over budget. Keep my accounts and Anki unchanged. If Planning is enabled, make a local plan and widget in a new folder.

- **Videos** use your own access. Review lecture objectives first, then check access and mute before playback. A transcript alone doesn't establish that a clip was watched.
- **Flashcards** start off. Choose AnKing, in-house, both or neither. Choose exact yield tags or include every tier. A daily cap applies across chosen sources. Blank leaves new cards uncapped. Zero holds new work. Review the suggested matches before using them.
- **Study plans** are drafts. Check coverage against your slides, course objectives and instructor updates. The materials here contain no official course content or commercial assets.
- **Phone** users can import their generated Study-…js file as a new Scriptable script, run it once, then add a Scriptable widget and choose that script. Checkmarks transfer manually. Back up each device before using **Transfer progress**. Replacing progress replaces the receiving copy.
- **Privacy** matters. Keep real course files, login details, choices, progress and exports out of this repository. Use your own approved services. A project folder is separate from this download. Materials provided to external services remain subject to their data policies.

### Updating and feedback

Installing a new release is optional. Keep a backup of the old tool outside the project. Move the old tool folder out of skill discovery and install the new copy into the same project. The installer refuses to overwrite an existing tool. Keep your preferences and coursework. A rebuild is a separate choice. Preserve the plan ID and unchanged task IDs, give replacement tasks new IDs, and save your progress before switching files. An updated tool doesn't silently rewrite an installed widget.

Send the organizer the beta version, device, step, expected result and actual result. Use the example files if possible. Please leave out screenshots of private information, personal decks and lecture material.

### For maintainers

Study-Kit-Source.zip contains the editable modules, installer, tests and fictional fixtures. See its README for the rebuild commands. Use disposable projects for testing. Keep class materials and personal progress in separate folders.
