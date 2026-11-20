"""Validate the imported research files and their navigation; Python 3, stdlib only."""
import ast
import gzip
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote


def verify():
    here = Path(__file__).resolve().parent
    repo = here.parents[1]
    manifest = json.loads((here / "SOURCE_MANIFEST.json").read_text(encoding="utf-8"))
    expected = set(manifest["scope_filter"]["retained_problem_ids"])
    actual = {int(re.match(r"erdos-(\d+)-", p.parent.name)[1]) for p in repo.glob("erdos-[0-9]*/README.md")}
    assert actual == expected, f"Problem scope mismatch: {actual ^ expected}"
    inventory = (here / "PROBLEM_INDEX.md").read_text(encoding="utf-8")
    headings = {int(n) for n in re.findall(r"^## Erdős (\d+)$", inventory, re.M)}
    assert headings == expected, "Inventory includes missing or reference-only entries"
    topics = manifest["scope_filter"]["retained_topics"]
    assert all((repo / path).is_file() for path in topics.values())
    assert all(set(item["problems"]) <= expected and set(item.get("topics", [])) <= set(topics) and (item["problems"] or item.get("topics")) for item in manifest["files"])
    seen = set()
    counts = {"files": 0, "python": 0, "json": 0, "compressed_certificates": 0, "navigation_links": 0}
    for item in manifest["files"]:
        name = item["destination"]
        assert name not in seen, f"Duplicate destination: {name}"
        seen.add(name)
        path = (repo / name).resolve()
        assert path.is_relative_to(repo), f"Destination escapes repository: {name}"
        data = path.read_bytes()
        canonical = data.replace(b"\r\n", b"\n") if item["hash_mode"] == "lf-text" else data
        assert hashlib.sha256(canonical).hexdigest() == item["repository_sha256"], f"Hash mismatch: {name}"
        counts["files"] += 1
        if path.suffix == ".py":
            ast.parse(data, filename=name)
            counts["python"] += 1
        elif path.suffix == ".json":
            json.loads(data)
            counts["json"] += 1
        elif path.name.endswith(".jsonl.gz"):
            with gzip.open(path, "rt", encoding="utf-8") as stream:
                for line in stream:
                    if line.strip():
                        json.loads(line)
            counts["compressed_certificates"] += 1
        elif path.suffix == ".jsonl":
            for line in data.decode("utf-8").splitlines():
                if line.strip():
                    json.loads(line)

    pages = [repo / "README.md", repo / "meta/README.md", here / "README.md", here / "PROBLEM_INDEX.md", here / "SCOPE.md", here / "SCOPE_VERIFICATION.md"]
    pages += sorted(repo.glob("erdos-*/README.md"))
    for page in pages:
        for target in re.findall(r"\]\((<[^>]+>|[^\n)]*)\)", page.read_text(encoding="utf-8")):
            target = unquote(target.strip("<>").split("#", 1)[0])
            if not target or re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                continue
            path = (page.parent / target).resolve()
            assert path.is_relative_to(repo) and path.exists(), f"Broken navigation link in {page}: {target}"
            counts["navigation_links"] += 1
    print(json.dumps(counts, indent=2))


if __name__ == "__main__":
    verify()
