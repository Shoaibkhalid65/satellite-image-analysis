import pathlib, subprocess

root = pathlib.Path(".")
skip = {".git", "__pycache__", ".ipynb_checkpoints", "data", "venv", ".venv"}
text_ext = {".py", ".md", ".yaml", ".yml", ".json", ".csv", ".txt", ".toml"}
MAX = 40_000  # bytes per file; longer files are cut

files = [p for p in sorted(root.rglob("*"))
         if p.is_file() and not any(s in skip for s in p.parts) and p.name != "project_digest.md"]

out = ["# GIT LOG (latest 60 commits)\n"]
try:
    out.append(subprocess.run(["git", "log", "--date=short", "--pretty=%ad %s", "-n", "60"],
                              capture_output=True, text=True).stdout)
except Exception as e:
    out.append(f"(git log failed: {e})")

out.append("\n# FILE TREE\n")
out += [f"{p.as_posix()}  ({p.stat().st_size/1024:.1f} KB)" for p in files]

out.append("\n# FILE CONTENTS\n")
for p in files:
    if p.suffix.lower() not in text_ext:
        continue
    data = p.read_bytes()
    text = data[:MAX].decode("utf-8", errors="ignore")
    note = "\n[... cut ...]" if len(data) > MAX else ""
    out.append(f"\n\n===== {p.as_posix()} =====\n{text}{note}")

pathlib.Path("project_digest.md").write_text("\n".join(out), encoding="utf-8")
print("Wrote project_digest.md")