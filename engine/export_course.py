"""Produce an isolated Git tree using only the folders declared by the course."""
from pathlib import Path
import json
import subprocess


def git(*args, data=None):
    return subprocess.check_output(["git", *args], input=data)


def course_tree():
    manifest = json.loads(git("show", "HEAD:structure.json"))
    names = {item["path"] for item in manifest["items"]}
    if not names or any(Path(item).name != item or item.startswith(".") for item in names):
        raise ValueError("Invalid course folder")
    names.add("structure.json")
    records = git("ls-tree", "-z", "HEAD").split(b"\0")
    course = [line for line in records if line.partition(b"\t")[2].decode() in names]
    if len(course) != len(names):
        raise ValueError("A course folder is missing from the commit")
    tree = git("mktree", "-z", data=b"\0".join(course) + b"\0").decode().strip()
    files = set(git("ls-tree", "-r", "--name-only", tree).decode().splitlines())
    expected = {"structure.json"}
    for name in names - {"structure.json"}:
        folder = Path(name)
        expected.add(str(folder / "structure.json"))
        for entry in json.loads((folder / "structure.json").read_text())["items"]:
            lab = folder / entry["path"]
            expected.add(str(lab / "index.json"))
            details = json.loads((lab / "index.json").read_text())["details"]
            expected.update(str(lab / f) for f in details["intro"].values())
            for step in details["steps"]:
                expected.update(str(lab / step[k]) for k in ("text", "verify"))
    if files != expected:
        raise ValueError(f"Unexpected or missing course files: {sorted(files ^ expected)[:5]}")
    return tree


if __name__ == "__main__":
    print(course_tree())
