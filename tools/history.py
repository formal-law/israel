"""Read the frozen event journal and check local source conventions."""
import json
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVENTS = ROOT / "israel/events"
BOOK = ROOT.parent / "lawbook-israel"
# The legislative checkout can advance independently of this release.
PIN = "a2d6973da15815d0463f90da77a3e706636e7131"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_event(folder, *, draft=False):
    info = json.loads((folder / "event.json").read_text(encoding="utf-8"))
    publication = date.fromisoformat(info["published"])
    require(draft or folder.name.startswith(f"{publication}-"), f"Check publication date in {folder.name}")
    require(date.fromisoformat(info["enacted"]) <= publication, "Check enactment date")
    require(info["source"].startswith("https://") and info["citation"], "Missing provenance")
    require(datetime.fromisoformat(info["recorded"]).tzinfo, "Use a dated import with timezone")
    path = folder / info["message"]
    require(path.resolve().is_relative_to(folder.resolve()), "Message must belong to the event")
    message = path.read_bytes()
    require(message.decode("utf-8").partition("\n")[0] == info["title"] and message.endswith(b"\n"),
            f"Check title and final newline of {path.name}")
    files = {}
    require(not (folder / "files").is_symlink(), "Expected a local snapshot directory")
    for src in sorted((folder / "files").rglob("*")):
        name = src.relative_to(folder / "files")
        require(not src.is_symlink() and all(not p.startswith(".") for p in name.parts),
                f"Unexpected path in event: {name}")
        if src.is_dir():
            continue
        require(len(name.parts) == 2 and name.name in ("text.he.txt", "rules.law", "תוספת.png"),
                f"Unrecognized statute file: {name}")
        files[name] = src.read_bytes()
    require(files, f"No statute files in {folder.name}")
    return info, message, files


def publications():
    events = [read_event(folder) for folder in sorted(EVENTS.iterdir()) if folder.is_dir()]
    require(events, "No events found")
    return events
