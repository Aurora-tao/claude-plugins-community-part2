#!/usr/bin/env python3
"""Sync this split marketplace (part 2) from upstream claude-plugins-community.

Usage: python3 scripts/sync_upstream.py <upstream-clone> <this-repo-root>

Behavior:
  * Plugins whose name is already recorded in sync-known-names.json are
    considered "known" (either part of this part or added by an earlier
    sync). Upstream plugins with unknown names are treated as new and
    appended to marketplace.json; their names are added to the known set.
    This is what keeps part-1's historical plugins out of this repo.
  * Entries for known plugins that live in this repo are refreshed in
    place (picks up SHA bumps / description edits from the upstream
    pipeline). Plugins present here but absent upstream are never removed.
  * Local-directory plugins (string source "./dir") are re-copied from the
    upstream clone so bundled plugin content stays current.
  * The `renames` map is refreshed from upstream, keeping only entries that
    resolve to plugins in this marketplace.
  * Refuses to write if the resulting plugin count would exceed LIMIT
    (exits 2 without touching marketplace.json).

Writes <repo-root>/sync-report.json describing what changed, and prints it.
"""
import json
import os
import shutil
import sys

LIMIT = 2000
KNOWN_NAMES_FILE = "sync-known-names.json"


def main() -> int:
    upstream_root, root = sys.argv[1], sys.argv[2]
    up = json.load(open(os.path.join(upstream_root, ".claude-plugin", "marketplace.json"), encoding="utf-8"))
    mkt_path = os.path.join(root, ".claude-plugin", "marketplace.json")
    m = json.load(open(mkt_path, encoding="utf-8"))
    known_path = os.path.join(root, KNOWN_NAMES_FILE)
    known = set(json.load(open(known_path, encoding="utf-8")))

    ours = m["plugins"]
    index = {p["name"]: i for i, p in enumerate(ours)}

    added, updated = [], []
    for p in up["plugins"]:
        if p["name"] in index:
            i = index[p["name"]]
            if ours[i] != p:
                ours[i] = p
                updated.append(p["name"])
        elif p["name"] not in known:
            # genuinely new plugin since the split (and since last sync)
            index[p["name"]] = len(ours)
            ours.append(p)
            added.append(p["name"])
            known.add(p["name"])

    if len(ours) > LIMIT:
        report = {
            "changed": False,
            "error": "plugin count %d would exceed the %d limit; manual re-split required" % (len(ours), LIMIT),
            "added": added,
            "updated": updated,
            "total": len(ours),
        }
        with open(os.path.join(root, "sync-report.json"), "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)
        print(json.dumps(report, indent=2))
        return 2

    # Refresh local-directory plugin content from the upstream clone.
    refreshed, missing = [], []
    for p in ours:
        s = p.get("source")
        if isinstance(s, str) and s.startswith("./"):
            d = s[2:]
            src_dir, dst_dir = os.path.join(upstream_root, d), os.path.join(root, d)
            if os.path.isdir(src_dir):
                if os.path.isdir(dst_dir):
                    shutil.rmtree(dst_dir)
                shutil.copytree(src_dir, dst_dir)
                refreshed.append(d)
            else:
                missing.append(d)  # broken in upstream (e.g. cowork-plugin-management)

    # Refresh the renames map, keeping only entries resolvable in this part.
    names = set(index)
    renames = {
        old: new
        for old, new in up.get("renames", {}).items()
        if new is None or new in names
    }
    m["renames"] = renames
    m["plugins"] = ours

    with open(mkt_path, "w", encoding="utf-8") as f:
        f.write(json.dumps(m, indent=2, ensure_ascii=False) + "\n")
    with open(known_path, "w", encoding="utf-8") as f:
        json.dump(sorted(known), f, indent=2, ensure_ascii=False)
        f.write("\n")

    report = {
        "added": added,
        "updated": updated,
        "local_dirs_refreshed": refreshed,
        "local_dirs_missing_in_upstream": missing,
        "total": len(ours),
    }
    with open(os.path.join(root, "sync-report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
