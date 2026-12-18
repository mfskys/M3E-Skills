#!/usr/bin/env python3
"""check_upstream.py - compare the skill's recorded baseline with Google Maven.

Queries the Google Maven repository for the artifacts this skill tracks and
reports the latest stable / latest pre-release of each. It then greps
``references/version-baseline.md`` for the versions it finds recorded there
and prints a verdict per artifact, so refreshing the knowledge baseline starts
from data instead of memory.

Maintenance tooling — excluded from the packaged skill.

Usage:
    python scripts/check_upstream.py            # online check
    python scripts/check_upstream.py --offline  # only re-check the docs vs the recorded pins
"""

import argparse
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except AttributeError:  # pragma: no cover
    pass

ROOT = Path(__file__).resolve().parent.parent
BASELINE = ROOT / "references" / "version-baseline.md"

METADATA_URL = ("https://dl.google.com/android/maven2/{group_path}/{artifact}/"
                "maven-metadata.xml")

# (group, artifact, label) — keep in sync with the version matrix in
# references/version-baseline.md.
TRACKED = [
    ("androidx.compose.material3", "material3", "Compose Material 3"),
    ("androidx.compose.material3", "material3-adaptive-navigation-suite", "M3 adaptive nav suite"),
    ("androidx.compose.material3", "material3-a2ui", "material3-a2ui"),
    ("androidx.compose.material3.adaptive", "adaptive", "M3 adaptive"),
    ("androidx.compose.ui", "ui", "Compose UI (core)"),
    ("androidx.compose.foundation", "foundation", "Compose Foundation"),
    ("androidx.compose", "compose-bom", "Compose BOM"),
    ("androidx.compose", "compose-bom-alpha", "Compose BOM (alpha)"),
    ("androidx.navigation3", "navigation3-runtime", "Navigation 3"),
    ("androidx.lifecycle", "lifecycle-runtime-compose", "Lifecycle"),
    ("androidx.activity", "activity-compose", "Activity"),
    ("androidx.window", "window", "WindowManager"),
]

# Artifacts whose Maven metadata still lists a long-abandoned pre-release that
# is not the current preview channel; ignore `pre` for these.
NO_PRE = {"compose-bom"}

# What the docs currently pin, as regexes applied to version-baseline.md.
# Each pattern must match the full version string (e.g. "1.6.0-alpha03").
# Pre-release patterns are anchored to the version-matrix cells
# ("**1.14.0-alpha03**") so historical churn-log mentions don't false-match.
# Update these when the baseline is refreshed — the script tells you whether
# the doc still matches Maven.
DOC_PINS = {
    "Compose Material 3": {
        "stable": re.compile(r"material3:1\.\d+\.\d+(?!-)"),
        "pre": re.compile(r"\*\*1\.6\.0-alpha\d+\*\*"),
    },
    "M3 adaptive nav suite": {
        "stable": re.compile(r"\*\*1\.5\.0\*\*"),
        "pre": re.compile(r"\*\*1\.6\.0-alpha\d+\*\*"),
    },
    "material3-a2ui": {
        "pre": re.compile(r"material3-a2ui.{0,80}?1\.0\.0-alpha\d+", re.S),
    },
    "M3 adaptive": {
        "stable": re.compile(r"Compose Material 3 Adaptive \| \*\*1\.\d+\.\d+\*\*"),
        "pre": re.compile(r"\*\*1\.4\.0-alpha\d+\*\*"),
    },
    "Compose UI (core)": {
        "stable": re.compile(r"androidx\.compose\.ui:ui:1\.\d+\.\d+(?!-)"),
        "pre": re.compile(r"\*\*1\.14\.0-alpha\d+\*\*"),
    },
    "Compose Foundation": {
        "stable": re.compile(r"foundation:foundation:1\.\d+\.\d+(?!-)"),
        "pre": re.compile(r"\*\*1\.14\.0-alpha\d+\*\*"),
    },
    "Compose BOM": {
        "stable": re.compile(r"compose-bom:2026\.\d+\.\d+"),
    },
    "Compose BOM (alpha)": {
        "stable": re.compile(r"compose-bom-alpha:2026\.\d+\.\d+"),
    },
    "Navigation 3": {
        "stable": re.compile(r"Navigation 3 \| \*\*1\.\d+\.\d+\*\*"),
        "pre": re.compile(r"navigation3-runtime:1\.3\.0-alpha\d+"),
    },
    "Lifecycle": {
        "stable": re.compile(r"Lifecycle \| \*\*2\.\d+\.\d+\*\*"),
        "pre": re.compile(r"\*\*2\.12\.0-(?:alpha|beta|rc)\d+\*\*"),
    },
    "Activity": {
        "stable": re.compile(r"Activity \| \*\*1\.\d+\.\d+\*\*"),
        "pre": re.compile(r"Activity.{0,40}?\*\*1\.14\.0-alpha\d+\*\*", re.S),
    },
    "WindowManager": {
        "stable": re.compile(r"WindowManager \| \*\*1\.\d+\.\d+\*\*"),
        "pre": re.compile(r"WindowManager.{0,40}?\*\*1\.6\.0-alpha\d+\*\*", re.S),
    },
}


def latest_versions(versions):
    """Split the maven version list into (latest stable, latest pre-release)."""
    stable = [v for v in versions if "-" not in v]
    pre = [v for v in versions if "-" in v]
    return (stable[-1] if stable else None, pre[-1] if pre else None)


def fetch_metadata(group, artifact):
    url = METADATA_URL.format(group_path=group.replace(".", "/"), artifact=artifact)
    request = urllib.request.Request(url, headers={"User-Agent": "m3e-skill-baseline-check"})
    with urllib.request.urlopen(request, timeout=30) as response:
        root = ET.fromstring(response.read())
    last_updated = root.findtext("./versioning/lastUpdated")
    versions = [el.text for el in root.findall("./versioning/versions/version") if el.text]
    return versions, last_updated


def doc_records(label):
    """Versions the baseline doc currently records for `label` (full matches).

    Takes the first occurrence: the version matrix sits at the top of the doc,
    while historical churn-log rows come later and must not win.
    """
    text = BASELINE.read_text(encoding="utf-8")
    pins = DOC_PINS.get(label, {})
    return {kind: matches[0]
            for kind, pattern in pins.items()
            if (matches := pattern.findall(text))}


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--offline", action="store_true",
                        help="skip Maven queries; only show doc-recorded pins")
    args = parser.parse_args()

    if not BASELINE.is_file():
        sys.exit(f"error: {BASELINE} not found")

    if args.offline:
        for _, _, label in TRACKED:
            recorded = doc_records(label)
            print(f"{label}: doc pins -> {recorded or 'nothing matched'}")
        return

    drift = []
    for group, artifact, label in TRACKED:
        try:
            versions, last_updated = fetch_metadata(group, artifact)
        except OSError as exc:
            print(f"{label}: FAILED to reach Maven ({exc})")
            drift.append(label)
            continue
        stable, pre = latest_versions(versions)
        if artifact in NO_PRE:
            pre = None
        print(f"{label}")
        print(f"  Maven latest : stable={stable}  pre-release={pre}  (metadata {last_updated})")
        recorded = doc_records(label)
        print(f"  Doc pins     : {recorded or 'nothing matched'}")
        if stable and stable not in str(recorded):
            drift.append(f"{label} stable={stable}")
        if pre and pre not in str(recorded):
            drift.append(f"{label} pre-release={pre}")

    print()
    if drift:
        print("DRIFT detected — refresh references/version-baseline.md for:")
        for item in drift:
            print(f"  - {item}")
        sys.exit(1)
    print("Baseline doc matches Maven for all tracked artifacts.")


if __name__ == "__main__":
    main()
