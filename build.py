"""Build index.html from site.json + every subject folder in ./subjects.

    python build.py

Each subjects/<id>/ folder needs a subject.json (see subjects/_template).
Folders whose name starts with "_" are skipped.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def sections(text):
    """Split markdown on '## key' headings -> {key: body}."""
    out = {}
    for part in re.split(r"\n(?=## )", "\n" + text):
        m = re.match(r"## ([^\n]+)\n", part)
        if m:
            out[m.group(1).strip()] = part[m.end():].strip()
    return out


def load_subject(folder: Path):
    cfg = json.loads((folder / "subject.json").read_text(encoding="utf-8"))
    files = cfg.pop("files", {})

    def read(key, default=None):
        names = files.get(key, default)
        if not names:
            return ""
        names = names if isinstance(names, list) else [names]
        return "\n\n".join((folder / n).read_text(encoding="utf-8") for n in names if (folder / n).exists())

    answers = sections(read("answers", "answers.md"))
    cfg["index"] = read("index", "index.md")
    cfg["outline"] = read("outline", "outline.md")
    cfg["test"] = read("tests", "tests.md")
    cfg["answers"] = answers
    cfg["examples"] = sections(read("examples", "examples.md"))
    cfg["outline_bn"] = read("outline_bn")
    cfg["test_bn"] = read("tests_bn")
    cfg["index_bn"] = read("index_bn")
    cfg["classnotes"] = read("classnotes")
    cfg["classnotes_bn"] = read("classnotes_bn")
    cfg["examples_bn"] = sections(read("examples_bn"))

    summaries = {}
    for key, body in sections(read("summaries", "summaries.md")).items():
        langs = dict((m.group(1).lower(), m.group(2).strip())
                     for m in re.finditer(r"### (EN|BN)\n(.*?)(?=\n### (?:EN|BN)\n|\Z)", body, re.S))
        summaries[key] = langs
    cfg["summaries"] = summaries

    classtests = []
    for head, body in sections(read("classtests", "classtests.md")).items():
        parts = [x.strip() for x in head.split("|")]
        if len(parts) != 3 or "\n???\n" not in body:
            continue
        q, a = body.split("\n???\n", 1)
        a = re.sub(r"\{\{(\w+)\}\}", lambda m: answers.get(m.group(1), m.group(0)), a)
        classtests.append({"test": parts[0], "q": parts[1], "marks": parts[2], "question": q.strip(), "answer": a.strip()})
    answers_bn = sections(read("answers_bn"))
    cfg["answers_bn"] = answers_bn
    bn_ct = {}
    for head, body in sections(read("classtests_bn")).items():
        if "\n???\n" in body:
            bn_ct[head.replace(" ", "")] = body.split("\n???\n", 1)[1].strip()
    for ct in classtests:
        key = f"{ct['test']}|{ct['q']}|{ct['marks']}".replace(" ", "")
        if key in bn_ct:
            ct["answer_bn"] = re.sub(r"\{\{(\w+)\}\}", lambda m: answers_bn.get(m.group(1)) or answers.get(m.group(1), m.group(0)), bn_ct[key])
    cfg["classtests"] = classtests

    vids = read("videos", "videos.json")
    cfg["videos"] = json.loads(vids) if vids.strip() else []
    return cfg


site = json.loads((HERE / "site.json").read_text(encoding="utf-8"))
subjects = [load_subject(d) for d in sorted((HERE / "subjects").iterdir())
            if d.is_dir() and not d.name.startswith("_") and (d / "subject.json").exists()]
subjects.sort(key=lambda s: (s.get("order", 99), s.get("name", "")))

blob = json.dumps({"site": site, "subjects": subjects}, ensure_ascii=False).replace("</", "<\\/")
html = (HERE / "template.html").read_text(encoding="utf-8").replace("/*__DATA__*/", blob, 1)
(HERE / "index.html").write_text(html, encoding="utf-8")
print(f"Built index.html ({len(html):,} bytes)")
for s in subjects:
    print(f"  {s['id']}: {len(s['answers'])} answers, {len(s['examples'])} examples, "
          f"{len(s['summaries'])} summaries, {len(s['classtests'])} class-test Qs, {len(s['videos'])} videos")
