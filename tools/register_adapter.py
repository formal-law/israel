"""Connect the local journal to shared register checks and reconstruction."""
import os
from pathlib import Path
import sys

from history import ROOT

# A standalone lawbook-tools checkout can be supplied before the workspace moves.
TOOLS = Path(os.environ.get("LAWBOOK_TOOLS", ROOT.parent / "lawbook-tools"))
sys.path.insert(0, str(TOOLS.resolve()))
from publication_history import changes, replay, verified_history
from register_coverage import reconcile


def recording(info):
    return "Lawbook Israel", "lawbook@example.invalid", info["recorded"]


def reconstruct(destination, events, *, expected_tip=None):
    return replay(destination, events, recording, expected_tip=expected_tip)
