"""Open the appropriate Study Hub release without writing to the course."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import stat
import sys
import tempfile
import zipfile

BASE = Path(__file__).resolve().parent
EDITIONS = {
    "codex": ("Study-Hub.zip", "chatgpt", ".agents", ".study-hub"),
    "claude-code": ("Study-Hub-Claude.zip", "claude", ".claude", ".study-hub-claude"),
}
MODULES = ("planning", "resources", "videos", "practice", "flashcards")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def validate(manifest, edition):
    require(manifest.get("name") == "study-hub" and
            manifest.get("platform", "chatgpt") == edition and
            isinstance(manifest.get("version"), str),
            "Study Hub edition mismatch. Keep the existing installation intact.")


def check_local(root, manifest):
    inventory = manifest.get("files")
    require(isinstance(inventory, list) and
            {"bundle.json", "SKILL.md", "configure.py", "SETUP.md"} <= set(inventory),
            "The project installation has an incomplete file list.")
    for name in inventory:
        path = root / name
        require(isinstance(name, str) and not Path(name).is_absolute() and
                ".." not in Path(name).parts and path.resolve() == path and path.is_file(),
                "The project installation contains missing or linked files. Keep it intact.")


def existing(project, agent):
    """Respect existing project tools, including separately installed modules."""
    local = None
    for host, (_, edition, folder, prefs) in EDITIONS.items():
        tools = project / folder / "skills"
        settings = project / prefs
        for folder_path in (tools.parent, tools, settings):
            require(not folder_path.exists() or folder_path.is_dir(), "Review the project folder layout.")
        for path in (tools.parent, tools, settings, settings / "preferences.json"):
            require(not path.is_symlink(), "Review linked project settings or tools first.")
        if host != agent:
            require(not settings.exists(), "Use the original agent for this project's settings.")
        for module in MODULES:
            path = tools / ("study-" + module)
            require(not path.is_symlink() and not path.exists(),
                    "This course uses individual Study tools. Keep using those tools.")
        hub = tools / "study-hub"
        require(not hub.is_symlink(), "Review the existing linked Study Hub first.")
        if hub.exists():
            require(host == agent, "Open this course with its original Study Hub edition.")
            for name in ("bundle.json", "SKILL.md", "configure.py"):
                require((hub / name).is_file() and not (hub / name).is_symlink(),
                        "Review the existing project installation. Nothing was replaced.")
            manifest = json.loads((hub / "bundle.json").read_text(encoding="utf8"))
            validate(manifest, edition)
            check_local(hub, manifest)
            local = hub, manifest["version"], "project"
    return local


def payload(blob, edition):
    """Accept only the exact, flat-manifest inventory of the selected release."""
    files = {}
    with zipfile.ZipFile(io.BytesIO(blob)) as archive:
        entries = archive.infolist()
        require(len(entries) <= 1000 and sum(f.file_size for f in entries) <= 25000000,
                "Unexpected package size.")
        for entry in entries:
            parts = entry.filename.split("/")
            require(len(parts) > 1 and parts[0] == "study-hub" and
                    all(re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", part) for part in parts[1:]) and
                    stat.S_IFMT(entry.external_attr >> 16) in (0, stat.S_IFREG),
                    "Unexpected package path or linked file.")
            name = "/".join(parts[1:])
            require(name not in files, "Duplicate package file.")
            files[name] = archive.read(entry)
    manifest = json.loads(files["bundle.json"])
    validate(manifest, edition)
    expected = json.loads((BASE / "updates.json").read_text(encoding="utf8"))
    require(manifest["version"] == expected["editions"][edition]["version"],
            "The release feed and downloaded package do not match.")
    required = {"SKILL.md", "SETUP.md", "Settings.html", "configure.py", "install.py"}
    required.update("modules/" + name + "/GUIDE.md" for name in MODULES)
    require(required <= files.keys() and sorted(files) == sorted(manifest["files"]),
            "Incomplete Study Hub package.")
    return files, manifest["version"]


def prepare(project, agent):
    filename, edition, _, _ = EDITIONS[agent]
    blob = (BASE / filename).read_bytes()
    files, version = payload(blob, edition)
    cache = Path.home() / ".cache" / "study-hub"
    require(not cache.is_symlink() and project not in cache.resolve().parents and
            project != cache.resolve() and cache.resolve() not in project.parents,
            "Choose a private course outside the tool cache.")
    try:
        cache.mkdir(parents=True, exist_ok=True, mode=0o700)
        with tempfile.TemporaryFile(dir=cache):
            pass
    except PermissionError:
        # Some app sessions can write only to their own temporary area.
        temp = Path(tempfile.gettempdir()).resolve()
        require(temp != project and project not in temp.parents, "Choose a separate temporary area.")
        cache = Path(tempfile.mkdtemp(prefix="study-hub-", dir=temp))
    key = agent + "-" + hashlib.sha256(blob).hexdigest()
    target = cache / key
    root = target / "study-hub"
    if not target.exists() and not target.is_symlink():
        with tempfile.TemporaryDirectory(dir=cache) as tmp:
            staged = Path(tmp) / "package"
            for name, content in files.items():
                path = staged / "study-hub" / name
                path.parent.mkdir(parents=True, exist_ok=True)
                with path.open("xb") as f:
                    f.write(content)
            try:
                staged.rename(target)
            except OSError:
                if not target.is_dir():
                    raise  # A concurrent first launch may already have finished.
    require(not target.is_symlink() and not root.is_symlink() and root.is_dir(),
            "Unexpected cache location.")
    for name, content in files.items():
        path = root / name
        require(path.resolve() == root.resolve() / name and path.is_file() and
                path.read_bytes() == content, "Cached tools changed. Review before continuing.")
    return root, version, "global"


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--agent", required=True, choices=EDITIONS)
    parser.add_argument("--project", required=True, type=Path)
    args = parser.parse_args()
    try:
        project = args.project.resolve(strict=True)
        require(project.is_dir() and project != Path.home().resolve() and
                project != project.parent and BASE != project and
                BASE not in project.parents and project not in BASE.parents,
                "Open a separate private course folder.")
        root, version, mode = existing(project, args.agent) or prepare(project, args.agent)
        print(json.dumps(dict(agent=args.agent, project=str(project), root=str(root),
                              version=version, mode=mode)))
    except (OSError, ValueError, AttributeError, KeyError, TypeError, zipfile.BadZipFile) as exc:
        sys.exit("Study Hub could not open this edition. " + str(exc))


if __name__ == "__main__":
    main()
