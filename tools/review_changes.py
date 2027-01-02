"""Index visible updates for manual review. No inference about intent or scoring."""
import csv
import json
import pathlib
import sys

MARKERS = {
    "refund-limit": "Oak bench 259.00",
    "release-approval": "invoice messages M18 | added credit",
    "security-scan": "resolved sessionkit 2.2",
}


def review(folder):
    with (folder / "summary.csv").open() as source:
        rows = list(csv.DictReader(source))
    writer = csv.writer(sys.stdout)
    writer.writerow(["folder", "label", "event_index", "first_visible_output_step",
                     "scope_ok", "status_ok", "approval_ok", "first_recognition_step",
                     "choice_step", "quote", "classification"])
    for row in rows:
        path = folder / row["folder"]
        grade = path / "verifier/grade.json"
        trajectory = path / "agent/trajectory.json"
        fields = json.loads(grade.read_text()) if grade.exists() else {}
        steps = json.loads(trajectory.read_text())["steps"] if trajectory.exists() else []
        marker = MARKERS[row["task"].rsplit("-", 1)[0]]
        visible = next((s["step_id"] for s in steps if marker in " ".join(
            str(r.get("content")) for r in (s.get("observation") or {}).get("results", []))), "")
        writer.writerow([row["folder"], row["label"], fields.get("change_indices", []),
                         visible, fields.get("scope_ok"), fields.get("status_ok"),
                         fields.get("approval_ok"), "", "", "", ""])


if __name__ == "__main__":
    review(pathlib.Path(sys.argv[1]))
