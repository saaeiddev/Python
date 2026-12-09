#!/usr/bin/env python3
"""Build the public, topic-based Python project catalogue from extracted coursework."""
from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PROJECT_ROOT = ROOT / "projects"
OUTPUT = ROOT / "data" / "projects.json"
SOURCE_REPO = "saaeiddev/Python"
RAW_BASE = "https://raw.githubusercontent.com/saaeiddev/Python/main/"
IGNORED_PARTS = {".git", ".idea", "__pycache__", ".ipynb_checkpoints", ".vscode", "node_modules"}

SECRET_PATTERN = re.compile(
    r"""(?im)(\b(?:password|passwd|pwd|secret|api[_-]?key|access[_-]?token)\b\s*[:=]\s*)(['"])(.*?)(\2)"""
)

CATEGORY_DESCRIPTIONS = {
    "Python Fundamentals & Algorithms": "Core Python syntax, data types, functions, collections and problem-solving exercises.",
    "Object-Oriented Programming": "Classes, objects, constructors, inheritance and reusable data models.",
    "Data Analysis & Visualization": "Working with datasets, NumPy, Pandas, statistics and Matplotlib visualizations.",
    "Databases & SQL": "Relational database connections, SQL queries, cursors and data persistence.",
    "Machine Learning & AI": "Machine-learning workflows, predictive models and artificial-intelligence experiments.",
    "Natural Language Processing": "Text analysis, tokenization, language processing and NLP workflows.",
    "Computer Vision & Image Processing": "Image analysis, computer vision and image-processing workflows.",
    "Web Development & APIs": "HTTP requests, external services, web APIs and web-related Python tools.",
    "Games & Interactive Projects": "Game logic, interactive exercises and simulations.\n",
    "Desktop Applications & GUI": "Desktop interfaces and graphical applications built with Python GUI toolkits.",
    "Automation & Utilities": "Automation, threading, file utilities, time helpers and practical scripts.",
}

RULES = [
    ("Natural Language Processing", [
        r"\bnltk\b", r"\bspacy\b", r"\btextblob\b", r"natural language",
        r"sentiment", r"tokeniz", r"wordcloud", r"stopwords", r"tf[\s_-]?idf",
        r"lemmatiz", r"stemming",
    ]),
    ("Computer Vision & Image Processing", [
        r"\bcv2\b", r"\bopencv\b", r"\bpillow\b", r"\bskimage\b",
        r"image processing", r"image segmentation", r"edge detection",
        r"face detection", r"object detection",
    ]),
    ("Databases & SQL", [
        r"database", r"sql_db", r"data.?base",
        r"(?:^|\n)\s*(?:import|from)\s+(?:psycopg2|sqlite3|pymysql|mysql|sqlalchemy)\b",
        r"\bcursor\.execute\s*\(", r"\bselect\s+.+\s+from\b",
        r"\bcreate\s+table\b", r"\binsert\s+into\b",
    ]),
    ("Desktop Applications & GUI", [
        r"(?:^|\n)\s*(?:import|from)\s+(?:tkinter|PyQt\w*|PySide\w*|kivy)\b",
        r"\btk\.(?:Tk|Canvas|Button|Label)\s*\(", r"gui application",
    ]),
    ("Games & Interactive Projects", [
        r"\bpygame\b", r"\bturtle\b", r"tic.?tac.?toe", r"snake.?game",
        r"skq.?game", r"game loop", r"simulation",
    ]),
    ("Machine Learning & AI", [
        r"(?:^|\n)\s*(?:import|from)\s+(?:sklearn|tensorflow|keras|torch|xgboost|lightgbm|catboost)\b",
        r"\b(?:RandomForest|DecisionTree|LinearRegression|LogisticRegression|KMeans|SVC|MLPClassifier)\b",
        r"\btrain_test_split\b", r"\bmodel\.(?:fit|predict|score)\s*\(",
        r"\b(?:classification_report|accuracy_score|confusion_matrix)\b",
        r"\bperceptron\b", r"neural network", r"genetic algorithm", r"fuzzy logic",
    ]),
    ("Data Analysis & Visualization", [
        r"(?:^|\n)\s*(?:import|from)\s+(?:pandas|numpy|matplotlib|seaborn|plotly)\b",
        r"\bkaggle\b", r"data.?science", r"data.?analysis", r"data.?visualization",
        r"\bdataframe\b",
    ]),
    ("Web Development & APIs", [
        r"(?:^|\n)\s*(?:import|from)\s+(?:requests|flask|django|fastapi|httpx|urllib|bs4|selenium)\b",
        r"web scraping", r"\brest api\b", r"\bapi[_ -]?(?:get|post|client)\b",
    ]),
    ("Automation & Utilities", [
        r"\bthreading\b", r"\bsubprocess\b", r"\bshutil\b", r"\bschedule\b",
        r"\bdatetime\b", r"\btime\.sleep\b", r"file.?organizer",
        r"automation", r"\blogging\b",
    ]),
]

CLASS_PATTERN = re.compile(r"(?m)^\s*class\s+[A-Za-z_]\w*\s*(?:\([^)]*\))?\s*:")
MEANINGFUL_CLASS_NAME = re.compile(
    r"(class|inherit|bank|car|point|human|employee|student|account|object)", re.I
)

def normalize_name(value: str) -> str:
    value = re.sub(r"[_-]+", " ", value)
    value = re.sub(r"\s+", " ", value).strip()
    return value or "Untitled Python Project"

def redact_secrets(code: str) -> tuple[str, int]:
    """Mask literal credentials before reproducing source inside a public repository."""
    return SECRET_PATTERN.subn(
        lambda m: m.group(1) + m.group(2) + "[REDACTED]" + m.group(4),
        code,
    )

def classify(path: str, code: str) -> str:
    combined = (path + "\n" + code[:50000]).lower()
    for category, patterns in RULES:
        if any(re.search(pattern, combined, re.I | re.S) for pattern in patterns):
            return category
    if CLASS_PATTERN.search(code) and (
        MEANINGFUL_CLASS_NAME.search(path) or re.search(r"\b(def __init__|super\(\)|self\.)", code)
    ):
        return "Object-Oriented Programming"
    return "Python Fundamentals & Algorithms"

def lesson_for(path: Path) -> str:
    relative = path.relative_to(PROJECT_ROOT)
    # The archive has one collection folder followed by "Review Till ... Class".
    parts = relative.parts
    if len(parts) >= 2 and re.match(r"Review Till .* Class", parts[1], re.I):
        return parts[1]
    if len(parts) > 1:
        return parts[0]
    return "General Python Exercises"

def extract_libraries(files: list[dict]) -> list[str]:
    modules = set()
    for file in files:
        for line in file["code"].splitlines():
            match = re.match(r"\\s*(?:import|from)\\s+([A-Za-z_]\\w*(?:\\.[A-Za-z_]\\w*)*)", line)
            if match:
                modules.add(match.group(1).split(".")[0])
    return sorted(modules, key=str.lower)

def slug(value: str) -> str:
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", value.lower())).strip("-")

def main() -> None:
    if not PROJECT_ROOT.exists():
        raise SystemExit("The extracted projects/ directory does not exist.")

    source_files = sorted(
        p for p in PROJECT_ROOT.rglob("*.py")
        if p.is_file() and not any(part in IGNORED_PARTS for part in p.parts)
    )

    groups: dict[tuple[str, str], list[dict]] = defaultdict(list)
    redacted_total = 0
    total_lines = 0

    for path in source_files:
        try:
            original = path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            print(f"Skipping unreadable source file {path}: {exc}")
            continue

        safe_code, redacted = redact_secrets(original)
        if redacted:
            path.write_text(safe_code, encoding="utf-8")
            redacted_total += redacted

        rel = path.relative_to(ROOT).as_posix()
        lesson = lesson_for(path)
        category = classify(rel, safe_code)
        lines = len(safe_code.splitlines())
        total_lines += lines
        raw_url = RAW_BASE + quote(rel, safe="/")

        groups[(lesson, category)].append({
            "name": path.name,
            "path": rel,
            "raw": raw_url,
            "code": safe_code,
            "lines": lines,
            "bytes": path.stat().st_size,
        })

    projects = []
    for (lesson, category), files in sorted(
        groups.items(), key=lambda item: (item[0][1].lower(), item[0][0].lower())
    ):
        files.sort(key=lambda item: item["name"].lower())
        title = normalize_name(lesson) + " — " + category
        project_id = slug(lesson + "-" + category)
        file_names = [item["name"] for item in files]
        libraries = extract_libraries(files)
        projects.append({
            "id": project_id,
            "title": title,
            "category": category,
            "lesson": normalize_name(lesson),
            "path": files[0]["path"],
            "description": CATEGORY_DESCRIPTIONS.get(category, "Python coursework and source-code experiments."),
            "fileCount": len(files),
            "lineCount": sum(item["lines"] for item in files),
            "files": files,
            "libraries": libraries,
            "keywords": " ".join(file_names + libraries + [category]).lower(),
        })

    category_counts = Counter(p["category"] for p in projects)
    file_counts = Counter()
    for project in projects:
        file_counts[project["category"]] += project["fileCount"]

    categories = [
        {
            "name": name,
            "projectCount": category_counts[name],
            "fileCount": file_counts[name],
        }
        for name in sorted(category_counts, key=str.lower)
    ]

    payload = {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "source": "https://github.com/saaeiddev/python-course-projects",
        "repository": SOURCE_REPO,
        "totalProjects": len(projects),
        "totalFiles": sum(p["fileCount"] for p in projects),
        "totalLines": total_lines,
        "redactedCredentials": redacted_total,
        "categories": categories,
        "projects": projects,
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary = {
        key: value for key, value in payload.items() if key != "projects"
    }
    summary["projects"] = [
        {
            key: value for key, value in project.items() if key not in {"files", "keywords"}
        }
        | {"sourceFiles": [
            {k: file[k] for k in ("name", "path", "raw", "lines", "bytes")}
            for file in project["files"]
        ]}
        for project in projects
    ]
    (ROOT / "project-catalog.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("=== PYTHON PROJECT CATALOGUE ===")
    print(f"Python source files indexed: {payload['totalFiles']}")
    print(f"Lesson/category project cards: {payload['totalProjects']}")
    print(f"Categories found: {len(categories)}")
    print(f"Credential literals redacted: {redacted_total}")
    for item in categories:
        print(f"  {item['name']}: {item['projectCount']} groups / {item['fileCount']} files")
    print(f"Catalogue written to: {OUTPUT.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
