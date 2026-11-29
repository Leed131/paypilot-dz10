"""Prepare and time a new L11 round without writing participant tests.

Commands: setup, start, finish, status. Run start/finish in a normal terminal.
No generation, mutation runs, push, or changes to the previous project occur.
"""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import ast
import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

KIND = "l11_new_round_after_disclosed_prior_ai_exposure"
KIT_URL = "https://github.com/TarasFedorenkoFTV/paypilot-l11-eval.git"
KIT_HEAD = "d6c471a79e3bb4da33756c6e1026d3366f98faf5"
TARGET_URL = "https://github.com/Leed131/paypilot-dz10.git"
TOOL = "tools/l11_new_round.py"
REPORT = "ai-adoption-impact-report.md"
PROTOCOL = "reports/new-round/protocol.json"
TIMER = "reports/new-round/writing-timer.json"
CLASSES = ["\u0437\u043d\u0430\u0447\u0435\u043d\u043d\u044f \u0442\u0456\u0440\u0443", "\u043c\u0435\u0436\u0430 EUR 1 000", "\u0430\u0440\u0438\u0444\u043c\u0435\u0442\u0438\u043a\u0430", "\u0444\u043e\u0440\u043c\u0430 \u0440\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442\u0443"]
PROTECTED = {
    "app/engines/fx.py": "b0a2262dc6b3da959bb9b87cdd9ee3a2f77447b6d4eb04ba78dd206cd88e51b2",
    "app/engines/policy.py": "a1d17a111bb57181d065cd3f0f388ba62c68ed808c0fb7664090f1a2c11a8f91",
    ".claude/settings.json": "5c02b6c508e896ea25d9c96a5c395d037b931cf7a9e8e29662e22257a6b79cc4",
}


def now():
    instant = datetime.now(timezone.utc)
    return {"utc": instant.isoformat(), "local": instant.astimezone().isoformat(),
            "epoch_seconds": instant.timestamp(), "monotonic_seconds": time.monotonic()}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True, encoding="utf-8").strip()


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def index_clear(root):
    if subprocess.run(["git", "-C", str(root), "diff", "--cached", "--quiet"]).returncode != 0:
        raise ValueError("Git has staged changes; preserved. Review the index first.")


def commit(root, selected, message):
    index_clear(root)
    subprocess.run(["git", "-C", str(root), "add", "--", *selected], check=True)
    subprocess.run(["git", "-C", str(root), "commit", "-m", message], check=True)
    return git(root, "rev-parse", "HEAD")


def check(root):
    data = json.loads((root / PROTOCOL).read_text(encoding="utf-8"))
    if data.get("kind") != KIND or data.get("kit_head") != KIT_HEAD:
        raise ValueError("This is not the prepared new-round folder; preserved.")
    if git(root, "rev-parse", "--show-toplevel") != str(root):
        raise ValueError("Unexpected Git root; preserved.")
    for name, digest in PROTECTED.items():
        if (root / name).is_symlink() or sha(root / name) != digest:
            raise ValueError("Protected source differs; preserved: " + name)
    if list((root / "tests/generated").glob("test_*.py")) or (root / "reports/generation.json").exists():
        raise ValueError("Generation already exists. Do not change or retime this baseline.")
    return data


def functions(root):
    rows = []
    for path in sorted((root / "tests/manual").glob("test_*.py")):
        if path.is_symlink():
            raise ValueError("Linked manual test file; preserved.")
        for node in ast.parse(path.read_text(encoding="utf-8-sig")).body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test_"):
                rows.append({"file": path.relative_to(root).as_posix(), "name": node.name})
    return rows


def baseline_section(report):
    match = re.search(r"(?ms)^## 1\. .*?(?=^## 2\. )", report)
    if match is None:
        raise ValueError("Official section 1 is missing; preserved.")
    return match


def set_cell(section, label, value):
    pattern = r"(?m)^\| " + re.escape(label) + r" \| [^\n]*$"
    result, count = re.subn(pattern, lambda _: "| " + label + " | " + value + " |", section)
    if count != 1:
        raise ValueError("Official baseline table differs: " + label)
    return result


def update_report(root, timer=None, forecast=None, summary=None):
    path = root / REPORT
    report = path.read_text(encoding="utf-8")
    if forecast:
        replacements = {
            "| \u0421\u043a\u0456\u043b\u044c\u043a\u0438 \u043c\u0443\u0442\u0430\u043d\u0442\u0456\u0432 \u0456\u0437 12 \u0432\u0431'\u0454 \u0440\u0443\u0447\u043d\u0438\u0439 \u043d\u0430\u0431\u0456\u0440 | <\u2026> | <\u2026> |": "| \u0421\u043a\u0456\u043b\u044c\u043a\u0438 \u043c\u0443\u0442\u0430\u043d\u0442\u0456\u0432 \u0456\u0437 12 \u0432\u0431'\u0454 \u0440\u0443\u0447\u043d\u0438\u0439 \u043d\u0430\u0431\u0456\u0440 | %s/12 | \u0429\u0435 \u043d\u0435 \u0432\u0438\u043c\u0456\u0440\u044f\u043d\u043e |" % forecast["manual_kills"],
            "| \u0421\u043a\u0456\u043b\u044c\u043a\u0438 \u043c\u0443\u0442\u0430\u043d\u0442\u0456\u0432 \u0456\u0437 12 \u0432\u0431'\u0454 \u0437\u0433\u0435\u043d\u0435\u0440\u043e\u0432\u0430\u043d\u0438\u0439 \u043d\u0430\u0431\u0456\u0440 | <\u2026> | <\u2026> |": "| \u0421\u043a\u0456\u043b\u044c\u043a\u0438 \u043c\u0443\u0442\u0430\u043d\u0442\u0456\u0432 \u0456\u0437 12 \u0432\u0431'\u0454 \u0437\u0433\u0435\u043d\u0435\u0440\u043e\u0432\u0430\u043d\u0438\u0439 \u043d\u0430\u0431\u0456\u0440 | %s/12 | \u0429\u0435 \u043d\u0435 \u0432\u0438\u043c\u0456\u0440\u044f\u043d\u043e |" % forecast["generated_kills"],
            "| \u0423 \u044f\u043a\u043e\u043c\u0443 \u043a\u043b\u0430\u0441\u0456 \u0441\u043b\u0430\u0431\u0448\u0438\u0439 \u043a\u043e\u0436\u0435\u043d \u043d\u0430\u0431\u0456\u0440 (\u0440\u0443\u0447\u043d\u0438\u0439 / \u0437\u0433\u0435\u043d\u0435\u0440\u043e\u0432\u0430\u043d\u0438\u0439) | <\u2026> | <\u2026> |": "| \u0423 \u044f\u043a\u043e\u043c\u0443 \u043a\u043b\u0430\u0441\u0456 \u0441\u043b\u0430\u0431\u0448\u0438\u0439 \u043a\u043e\u0436\u0435\u043d \u043d\u0430\u0431\u0456\u0440 (\u0440\u0443\u0447\u043d\u0438\u0439 / \u0437\u0433\u0435\u043d\u0435\u0440\u043e\u0432\u0430\u043d\u0438\u0439) | %s / %s | \u0429\u0435 \u043d\u0435 \u0432\u0438\u043c\u0456\u0440\u044f\u043d\u043e |" % (forecast["manual_weak_class"], forecast["generated_weak_class"]),
        }
        for old, new in replacements.items():
            if report.count(old) != 1:
                raise ValueError("Forecast table differs; preserved.")
            report = report.replace(old, new, 1)
    if timer:
        match = baseline_section(report)
        section = match.group(0)
        finish = (timer.get("finish") or {}).get("utc", "\u0449\u0435 \u0442\u0440\u0438\u0432\u0430\u0454")
        section = set_cell(section, "\u0422\u0430\u0439\u043c\u0435\u0440: \u0441\u0442\u0430\u0440\u0442 / \u0444\u0456\u043d\u0456\u0448", timer["start"]["utc"] + " / " + finish + " (UTC)")
        if summary:
            section = set_cell(section, "\u041a\u0456\u043b\u044c\u043a\u0456\u0441\u0442\u044c \u0442\u0435\u0441\u0442\u043e\u0432\u0438\u0445 \u0444\u0443\u043d\u043a\u0446\u0456\u0439 (5\u20138; \u043f\u0430\u0440\u0430\u043c\u0435\u0442\u0440\u0438\u0437\u043e\u0432\u0430\u043d\u0438\u0439 \u0442\u0435\u0441\u0442 \u2014 \u043e\u0434\u043d\u0430)", str(len(summary["functions"])) + "; \u0432\u0438\u043f\u0430\u0434\u043a\u0456\u0432 pytest: " + str(summary["cases"]))
            section = set_cell(section, "\u0424\u0430\u043a\u0442\u0438\u0447\u043d\u0438\u0439 \u0447\u0430\u0441, \u0445\u0432", "%.6f; \u043f\u043e\u0432\u043d\u0438\u0439 \u0456\u043d\u0442\u0435\u0440\u0432\u0430\u043b \u0440\u0435\u0430\u043b\u044c\u043d\u043e\u0433\u043e \u0442\u0430\u0439\u043c\u0435\u0440\u0430, \u0432\u043a\u043b\u044e\u0447\u043d\u043e \u0437 \u043f\u0435\u0440\u0435\u0432\u0456\u0440\u043a\u043e\u044e" % timer["elapsed_minutes"])
            section = set_cell(section, "\u0423\u0441\u0456 \u0442\u0435\u0441\u0442\u0438 \u0437\u0435\u043b\u0435\u043d\u0456 \u043d\u0430 \u043e\u0440\u0438\u0433\u0456\u043d\u0430\u043b\u044c\u043d\u043e\u043c\u0443 \u043c\u043e\u0434\u0443\u043b\u0456 (`pytest tests/manual`)", "\u0422\u0430\u043a; `reports/new-round/baseline-original.log` \u0442\u0430 `.xml`")
            section = set_cell(section, "\u041a\u043e\u043c\u0456\u0442 \u043d\u0430\u0431\u043e\u0440\u0443", "`git log -1 --format=%h -- tests/manual` (\u0442\u043e\u0447\u043d\u0438\u0439 SHA \u0442\u0430\u043a\u043e\u0436 \u0443 `reports/new-round/baseline-summary.json`)")
            table_start = section.index("| ID | \u0406\u043c'\u044f \u0442\u0435\u0441\u0442\u0443 |")
            table_end = section.find("\n---", table_start)
            if table_end < 0:
                table_end = len(section)
            table = "| ID | \u0406\u043c'\u044f \u0442\u0435\u0441\u0442\u0443 | \u042f\u043a\u0435 \u043f\u0440\u0430\u0432\u0438\u043b\u043e \u043f\u0435\u0440\u0435\u0432\u0456\u0440\u044f\u0454 | \u041a\u043b\u0430\u0441 (\u0437\u043d\u0430\u0447\u0435\u043d\u043d\u044f \u0442\u0456\u0440\u0443 / \u043c\u0435\u0436\u0430 / \u0430\u0440\u0438\u0444\u043c\u0435\u0442\u0438\u043a\u0430 / \u0444\u043e\u0440\u043c\u0430) |\n| --- | --- | --- | --- |\n"
            table += "\n".join("| M-%02d | `%s` | \u0417\u0430\u043f\u043e\u0432\u043d\u044e\u0454 \u0443\u0447\u0430\u0441\u043d\u0438\u0446\u044f | \u0417\u0430\u043f\u043e\u0432\u043d\u044e\u0454 \u0443\u0447\u0430\u0441\u043d\u0438\u0446\u044f |" % (i + 1, row["name"]) for i, row in enumerate(summary["functions"])) + "\n"
            section = section[:table_start] + table + section[table_end:]
            section += "\n**\u041f\u043e\u0445\u043e\u0434\u0436\u0435\u043d\u043d\u044f:** \u043f\u043e\u0442\u043e\u0447\u043d\u0435 \u043d\u0430\u043f\u0438\u0441\u0430\u043d\u043d\u044f \u0437\u0430\u044f\u0432\u043b\u0435\u043d\u0435 \u0443\u0447\u0430\u0441\u043d\u0438\u0446\u0435\u044e \u044f\u043a: " + summary["writing_assistance"].replace("|", "/").replace("\n", " ") + ". \u041f\u043e\u043f\u0435\u0440\u0435\u0434\u043d\u0454 \u0437\u043d\u0430\u0439\u043e\u043c\u0441\u0442\u0432\u043e \u0437 AI-\u043a\u043e\u0434\u043e\u043c \u0440\u043e\u0437\u043a\u0440\u0438\u0442\u043e; \u043d\u0435\u0437\u0430\u043b\u0435\u0436\u043d\u0435 \u0430\u0432\u0442\u043e\u0440\u0441\u0442\u0432\u043e \u0430\u0432\u0442\u043e\u043c\u0430\u0442\u0438\u0447\u043d\u043e \u043d\u0435 \u0434\u043e\u0432\u043e\u0434\u0438\u0442\u044c\u0441\u044f.\n\n"
            if len(summary["functions"]) > 8:
                section += "\u0424\u0443\u043d\u043a\u0446\u0456\u0439 \u0431\u0456\u043b\u044c\u0448\u0435 \u0432\u043e\u0441\u044c\u043c\u0438; \u043a\u0456\u043b\u044c\u043a\u0456\u0441\u0442\u044c \u0437\u0430\u0437\u043d\u0430\u0447\u0435\u043d\u0430 \u044f\u0432\u043d\u043e \u0432\u0456\u0434\u043f\u043e\u0432\u0456\u0434\u043d\u043e \u0434\u043e \u043f\u0440\u0438\u043c\u0456\u0442\u043a\u0438 \u0440\u0443\u0431\u0440\u0438\u043a\u0438 \u0414\u0417.\n\n"
        report = report[:match.start()] + section + report[match.end():]
    path.write_text(report, encoding="utf-8")


def setup(root):
    if root.exists():
        if (root / PROTOCOL).is_file():
            check(root)
            print("New-round folder already prepared:", root)
            return
        raise ValueError("Destination exists and was not prepared by this helper; preserved: " + str(root))
    root.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "clone", "--branch", "main", "--", KIT_URL, str(root)], check=True)
    if git(root, "rev-parse", "HEAD") != KIT_HEAD:
        raise ValueError("Official kit HEAD changed; cloned folder preserved for review.")
    for name, digest in PROTECTED.items():
        if sha(root / name) != digest:
            raise ValueError("Official input differs: " + name)
    if functions(root):
        raise ValueError("Expected the official empty baseline scaffold.")
    subprocess.run(["git", "-C", str(root), "remote", "rename", "origin", "upstream"], check=True)
    subprocess.run(["git", "-C", str(root), "remote", "add", "origin", TARGET_URL], check=True)
    template = (root / "ai-adoption-impact-report.template.md").read_text(encoding="utf-8")
    note = "\n\n**\u041d\u043e\u0432\u0438\u0439 \u0440\u0430\u0443\u043d\u0434 \u0414\u041710:** \u043f\u043e\u043f\u0435\u0440\u0435\u0434\u043d\u0456\u0439 assisted-\u043f\u0456\u043b\u043e\u0442 \u0437\u0431\u0435\u0440\u0435\u0436\u0435\u043d\u043e \u043e\u043a\u0440\u0435\u043c\u043e. \u0423\u0447\u0430\u0441\u043d\u0438\u0446\u044f \u0432\u0436\u0435 \u0431\u0430\u0447\u0438\u043b\u0430 AI-\u043a\u043e\u0434 \u0456 \u0440\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442\u0438 \u043f\u043e\u043f\u0435\u0440\u0435\u0434\u043d\u044c\u043e\u0433\u043e \u0440\u0430\u0443\u043d\u0434\u0443; \u0446\u0435 \u043d\u0435 \u0441\u043b\u0456\u043f\u0438\u0439 \u043f\u043e\u0447\u0430\u0442\u043a\u043e\u0432\u0438\u0439 \u0435\u043a\u0441\u043f\u0435\u0440\u0438\u043c\u0435\u043d\u0442. \u041f\u043e\u0442\u043e\u0447\u043d\u0456 \u0442\u0435\u0441\u0442\u0438 \u0432\u043e\u043d\u0430 \u043c\u0430\u0454 \u043d\u0430\u043f\u0438\u0441\u0430\u0442\u0438 \u0441\u0430\u043c\u043e\u0441\u0442\u0456\u0439\u043d\u043e \u0434\u043e \u043d\u043e\u0432\u043e\u0457 \u0433\u0435\u043d\u0435\u0440\u0430\u0446\u0456\u0457. ChatGPT/Codex \u043f\u0456\u0434\u0433\u043e\u0442\u0443\u0432\u0430\u0432 \u043b\u0438\u0448\u0435 \u043f\u0430\u043f\u043a\u0443, \u0430\u0432\u0442\u043e\u043c\u0430\u0442\u0438\u0437\u0430\u0446\u0456\u044e \u0447\u0430\u0441\u0443 \u0439 \u043e\u0444\u043e\u0440\u043c\u043b\u0435\u043d\u043d\u044f. \u0427\u0430\u0441 \u0456 \u0440\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442\u0438 \u043f\u043e\u043f\u0435\u0440\u0435\u0434\u043d\u044c\u043e\u0433\u043e \u0440\u0430\u0443\u043d\u0434\u0443 \u0441\u044e\u0434\u0438 \u043d\u0435 \u043f\u0435\u0440\u0435\u043d\u043e\u0441\u044f\u0442\u044c\u0441\u044f.\n"
    first, rest = template.split("\n", 1)
    template = first + note + "\n" + rest
    template = template.replace("<SHA \u043a\u0456\u0442\u0430 \u043e\u0434\u0440\u0430\u0437\u0443 \u043f\u0456\u0441\u043b\u044f \u043a\u043b\u043e\u043d\u0443\u0432\u0430\u043d\u043d\u044f: `git log -1 --format=%h` \u0434\u043e \u043f\u0435\u0440\u0448\u043e\u0433\u043e \u0432\u0430\u0448\u043e\u0433\u043e \u043a\u043e\u043c\u0456\u0442\u0443>", KIT_HEAD)
    (root / REPORT).write_text(template, encoding="utf-8")
    (root / TOOL).write_bytes(Path(__file__).read_bytes())
    write_json(root / PROTOCOL, {"kind": KIND, "kit_head": KIT_HEAD, "created_at": now(),
        "participant": "\u041b\u0456\u0434\u0456\u044f", "target_repository": TARGET_URL, "prior_ai_exposure": True,
        "independent_blind_baseline": False, "current_writing_assistance": "not yet measured",
        "ai_assistance": "Setup, timer automation and report formatting only; no test functions supplied.",
        "previous_project": "Separate prior assisted pilot; unchanged by this helper.",
        "status": "prepared_before_manual_writing", "model_calls_during_setup": 0})
    ignore = root / ".gitignore"
    previous = ignore.read_text(encoding="utf-8") if ignore.exists() else ""
    addition = "\n# New-round local files and credentials\n.env\n.env.*\n!.env.example\n.venv/\nvenv/\n__pycache__/\n*.pyc\n.pytest_cache/\n.coverage\nhtmlcov/\n.local-verification/\n"
    ignore.write_text(previous.rstrip() + addition, encoding="utf-8")
    head = commit(root, [REPORT, TOOL, PROTOCOL, ".gitignore"], "L11: prepare new round with disclosed prior AI exposure")
    print("Prepared new round:", root)
    print("Setup commit:", head)
    print("Next: python3 tools/l11_new_round.py start")
    print("The previous project was not changed; no tests or model calls were created.")


def ask_number(label, minimum, maximum):
    while True:
        value = input(label).strip()
        if value.isdigit() and minimum <= int(value) <= maximum:
            return int(value)
        print("\u0412\u0432\u0435\u0434\u0456\u0442\u044c \u0446\u0456\u043b\u0435 \u0447\u0438\u0441\u043b\u043e \u0432\u0456\u0434 %s \u0434\u043e %s." % (minimum, maximum))


def open_editor(root):
    code = Path("/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code")
    if code.is_file():
        try:
            subprocess.run([str(code), "--new-window", str(root)], check=False)
            subprocess.run([str(code), "--reuse-window", str(root / "tests/manual/test_fx_manual.py"), str(root / "app/engines/policy.py"), str(root / "app/engines/fx.py")], check=False)
        except OSError:
            print("Editor could not be opened automatically; the saved timer remains valid.")
            print("Open this folder in VS Code:", root)
    else:
        print("Open this folder in VS Code:", root)


def start(root, forecasts_path=None):
    check(root)
    index_clear(root)
    if functions(root):
        raise ValueError("Test functions already exist; a new writing start cannot be assigned retrospectively.")
    if (root / TIMER).exists():
        data = json.loads((root / TIMER).read_text(encoding="utf-8"))
        print("A timer already exists; its start will not be overwritten:", data["start"]["utc"])
        return
    print("\u041f\u0440\u043e\u0433\u043d\u043e\u0437 \u043d\u043e\u0432\u043e\u0433\u043e \u0440\u0430\u0443\u043d\u0434\u0443. \u041f\u043e\u043f\u0435\u0440\u0435\u0434\u043d\u0456 \u0440\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442\u0438 \u0432\u0430\u043c \u0443\u0436\u0435 \u0432\u0456\u0434\u043e\u043c\u0456; \u0446\u0435 \u0437\u0430\u0437\u043d\u0430\u0447\u0435\u043d\u043e \u0432 \u043f\u0440\u043e\u0442\u043e\u043a\u043e\u043b\u0456.")
    if forecasts_path:
        supplied = json.loads(Path(forecasts_path).read_text(encoding="utf-8"))
        manual, generated = supplied.get("manual_kills"), supplied.get("generated_kills")
        manual_class, generated_class = supplied.get("manual_weak_class"), supplied.get("generated_weak_class")
        if (type(manual) is not int or type(generated) is not int or not 0 <= manual <= 12
                or not 0 <= generated <= 12 or manual_class not in CLASSES or generated_class not in CLASSES):
            raise ValueError("Forecast file needs integer manual_kills/generated_kills (0..12) and both weak_class strings from the four documented classes.")
    else:
        manual = ask_number("\u0420\u0443\u0447\u043d\u0438\u0439 \u043d\u0430\u0431\u0456\u0440: \u0441\u043a\u0456\u043b\u044c\u043a\u0438 \u043c\u0443\u0442\u0430\u043d\u0442\u0456\u0432 \u0456\u0437 12 \u0432\u0438\u044f\u0432\u0438\u0442\u044c? ", 0, 12)
        generated = ask_number("Claude: \u0441\u043a\u0456\u043b\u044c\u043a\u0438 \u043c\u0443\u0442\u0430\u043d\u0442\u0456\u0432 \u0456\u0437 12 \u0432\u0438\u044f\u0432\u0438\u0442\u044c? ", 0, 12)
        for i, name in enumerate(CLASSES, 1):
            print(str(i) + ": " + name)
        manual_class = CLASSES[ask_number("\u041d\u0430\u0439\u0441\u043b\u0430\u0431\u0448\u0438\u0439 \u043a\u043b\u0430\u0441 \u0440\u0443\u0447\u043d\u043e\u0433\u043e \u043d\u0430\u0431\u043e\u0440\u0443 (1\u20134): ", 1, 4) - 1]
        generated_class = CLASSES[ask_number("\u041d\u0430\u0439\u0441\u043b\u0430\u0431\u0448\u0438\u0439 \u043a\u043b\u0430\u0441 Claude (1\u20134): ", 1, 4) - 1]
    forecast = {"recorded_at": now(), "source": ("participant-provided forecast file" if forecasts_path else "participant terminal responses before current writing and generation"),
        "prior_ai_exposure": True, "manual_kills": manual, "generated_kills": generated,
        "manual_weak_class": manual_class, "generated_weak_class": generated_class}
    write_json(root / "reports/new-round/forecast.json", forecast)
    update_report(root, forecast=forecast)
    commit(root, ["reports/new-round/forecast.json", REPORT], "L11: record new-round forecasts before writing")
    timer = {"status": "running", "method": "automatic host UTC/local wall clock plus monotonic readings",
        "start": now(), "finish": None, "elapsed_minutes": None, "breaks": "not yet reported",
        "includes": "manual writing, reading requirements, local fixes and original-module pytest run",
        "prior_ai_exposure": True, "test_functions_at_start": 0}
    write_json(root / TIMER, timer)
    update_report(root, timer=timer)
    head = commit(root, [TIMER, REPORT], "L11: record actual manual-writing timer start")
    print("\u0422\u0410\u0419\u041c\u0415\u0420 \u0417\u0410\u041f\u0423\u0429\u0415\u041d\u041e:", timer["start"]["local"], flush=True)
    print("\u0421\u0430\u043c\u043e\u0441\u0442\u0456\u0439\u043d\u043e \u043d\u0430\u043f\u0438\u0448\u0456\u0442\u044c 5\u20138 \u0444\u0443\u043d\u043a\u0446\u0456\u0439 \u0443 tests/manual/test_fx_manual.py; \u0437\u0431\u0435\u0440\u0435\u0436\u0456\u0442\u044c \u0444\u0430\u0439\u043b.")
    print("\u041d\u0435 \u043a\u043e\u043f\u0456\u044e\u0439\u0442\u0435 \u043f\u043e\u043f\u0435\u0440\u0435\u0434\u043d\u0456 AI-\u0442\u0435\u0441\u0442\u0438. \u041f\u043e\u0442\u0456\u043c \u0443 \u0442\u0435\u0440\u043c\u0456\u043d\u0430\u043b\u0456 \u0446\u0456\u0454\u0457 \u043d\u043e\u0432\u043e\u0457 \u043f\u0430\u043f\u043a\u0438:")
    print("python3 tools/l11_new_round.py finish")
    print("Timer-start commit:", head)
    open_editor(root)


def finish(root):
    check(root)
    index_clear(root)
    timer = json.loads((root / TIMER).read_text(encoding="utf-8"))
    if timer.get("status") != "running":
        raise ValueError("Timer is not running; no historical start or finish will be invented.")
    tests = functions(root)
    if len(tests) < 5:
        raise ValueError("Write at least five test functions yourself; the timer remains running.")
    test_hashes_before = {str(p.relative_to(root)): sha(p) for p in sorted((root / "tests/manual").glob("test_*.py"))}
    assistance = input("\u042f\u043a\u043e\u044e \u0431\u0443\u043b\u0430 \u0434\u043e\u043f\u043e\u043c\u043e\u0433\u0430 \u043f\u0456\u0434 \u0447\u0430\u0441 \u0446\u044c\u043e\u0433\u043e \u043d\u0430\u043f\u0438\u0441\u0430\u043d\u043d\u044f? \u0412\u0432\u0435\u0434\u0456\u0442\u044c \xab\u0441\u0430\u043c\u043e\u0441\u0442\u0456\u0439\u043d\u043e\xbb \u0430\u0431\u043e \u043e\u043f\u0438\u0448\u0456\u0442\u044c \u0434\u043e\u043f\u043e\u043c\u043e\u0433\u0443: ").strip()
    breaks = input("\u041f\u0435\u0440\u0435\u0440\u0432\u0438 \u0437\u0430 \u0446\u0435\u0439 \u0456\u043d\u0442\u0435\u0440\u0432\u0430\u043b, \u0445\u0432 (\u043f\u043e\u0440\u043e\u0436\u043d\u044c\u043e = \u043d\u0435\u0432\u0456\u0434\u043e\u043c\u043e): ").strip()
    try:
        breaks_minutes = float(breaks.replace(",", ".")) if breaks else None
    except ValueError:
        raise ValueError("Break time is not a number; timer remains running.")
    if breaks_minutes is not None and (not math.isfinite(breaks_minutes) or breaks_minutes < 0):
        raise ValueError("Break time must be a finite nonnegative number; timer remains running.")
    out = root / "reports/new-round"
    xml = out / "baseline-original.xml"
    command = ["docker", "compose", "run", "--rm", "-T", "kit", "python", "-m", "pytest", "tests/manual", "-q", "-p", "no:cacheprovider", "--junitxml=reports/new-round/baseline-original.xml"]
    print("\u041f\u0435\u0440\u0435\u0432\u0456\u0440\u043a\u0430 \u0432\u043b\u0430\u0441\u043d\u043e\u0433\u043e \u043d\u0430\u0431\u043e\u0440\u0443 \u043d\u0430 \u043e\u0440\u0438\u0433\u0456\u043d\u0430\u043b\u044c\u043d\u043e\u043c\u0443 \u043c\u043e\u0434\u0443\u043b\u0456\u2026", flush=True)
    proc = subprocess.run(command, cwd=root, capture_output=True, text=True, encoding="utf-8", errors="replace")
    (out / "baseline-original.log").write_text(proc.stdout + proc.stderr, encoding="utf-8")
    print(proc.stdout + proc.stderr)
    if proc.returncode != 0:
        print("\u0422\u0435\u0441\u0442\u0438 \u0449\u0435 \u043d\u0435 \u043f\u0440\u043e\u0439\u0448\u043b\u0438; \u0442\u0430\u0439\u043c\u0435\u0440 \u0442\u0440\u0438\u0432\u0430\u0454. \u0417\u0431\u0435\u0440\u0435\u0436\u0456\u0442\u044c \u0432\u0438\u043f\u0440\u0430\u0432\u043b\u0435\u043d\u043d\u044f \u0439 \u043f\u043e\u0432\u0442\u043e\u0440\u0456\u0442\u044c finish.")
        return 1
    cases = list(ET.parse(xml).getroot().iter("testcase"))
    if not cases or any(c.find(tag) is not None for c in cases for tag in ("failure", "error", "skipped")):
        raise ValueError("Unexpected JUnit result; timer remains running.")
    check(root)
    test_hashes_after = {str(p.relative_to(root)): sha(p) for p in sorted((root / "tests/manual").glob("test_*.py"))}
    if test_hashes_after != test_hashes_before:
        raise ValueError("Manual tests changed during pytest; saved files preserved and timer remains running. Run finish again.")
    stopped = now()
    elapsed = stopped["epoch_seconds"] - timer["start"]["epoch_seconds"]
    if elapsed < 0 or (breaks_minutes is not None and breaks_minutes * 60 > elapsed):
        raise ValueError("Clock or break interval is inconsistent; preserved without a finish.")
    timer.update(status="finished", finish=stopped, elapsed_minutes=elapsed / 60,
        elapsed_monotonic_seconds=stopped["monotonic_seconds"] - timer["start"]["monotonic_seconds"],
        breaks_minutes_participant_reported=breaks_minutes, writing_assistance=assistance or "\u043d\u0435 \u0437\u0430\u0437\u043d\u0430\u0447\u0435\u043d\u043e")
    summary = {"status": "green_original", "functions": tests, "cases": len(cases),
        "writing_assistance": assistance or "\u043d\u0435 \u0437\u0430\u0437\u043d\u0430\u0447\u0435\u043d\u043e", "authorship_verification": "participant declaration only",
        "independent_blind_baseline": False, "prior_ai_exposure": True,
        "command": command, "exit_code": 0, "test_sha256": test_hashes_after,
        "timer": timer}
    write_json(root / TIMER, timer)
    update_report(root, timer=timer, summary=summary)
    head = commit(root, ["tests/manual", TIMER, REPORT, "reports/new-round/baseline-original.log", "reports/new-round/baseline-original.xml"], "L11: commit participant baseline before new generation")
    committed_at = datetime.fromisoformat(git(root, "show", "-s", "--format=%cI", head))
    finish_at = datetime.fromisoformat(stopped["utc"])
    gap = (committed_at - finish_at).total_seconds()
    summary.update(baseline_commit=head, baseline_committed_at=committed_at.isoformat(),
        commit_clock_resolution_seconds=1,
        timer_finish_within_commit_tolerance=-1 < gap <= 300)
    write_json(root / "reports/new-round/baseline-summary.json", summary)
    report = (root / REPORT).read_text(encoding="utf-8")
    report = report.replace("`git log -1 --format=%h -- tests/manual` (\u0442\u043e\u0447\u043d\u0438\u0439 SHA \u0442\u0430\u043a\u043e\u0436 \u0443 `reports/new-round/baseline-summary.json`)", "`" + head + "`", 1)
    (root / REPORT).write_text(report, encoding="utf-8")
    commit(root, ["reports/new-round/baseline-summary.json", REPORT], "L11: record baseline commit and measured writing summary")
    print("Baseline committed:", head)
    print("Actual start:", timer["start"]["utc"])
    print("Actual finish:", stopped["utc"])
    print("Elapsed minutes: %.6f; functions: %s; passing cases: %s" % (timer["elapsed_minutes"], len(tests), len(cases)))
    print("Do not modify tests/manual after the upcoming generation.")
    if not summary["timer_finish_within_commit_tolerance"]:
        print("Actual finish/commit gap falls outside the homework tolerance; disclosed in baseline-summary.json.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("setup", "start", "finish", "status"))
    parser.add_argument("--project", type=Path, default=Path.home() / "Downloads/paypilot-dz10")
    parser.add_argument("--forecasts-json", type=Path, help="Optional participant-supplied forecast JSON for start")
    args = parser.parse_args()
    root = args.project.expanduser().resolve()
    if args.command == "setup":
        return setup(root)
    if args.command == "start":
        return start(root, args.forecasts_json)
    if args.command == "finish":
        return finish(root)
    check(root)
    print("Project:", root)
    print("HEAD:", git(root, "rev-parse", "HEAD"))
    if (root / TIMER).exists():
        print((root / TIMER).read_text(encoding="utf-8"))
    else:
        print("Timer not started; run start in a normal terminal.")


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, SyntaxError, EOFError, subprocess.CalledProcessError) as exc:
        raise SystemExit(str(exc))
