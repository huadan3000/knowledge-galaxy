"""Generate an interactive knowledge galaxy from a directory of Markdown files."""
import argparse
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent

def card(label, text):
    lines = re.split(r'\n#{1,6} +(?:举个例子|示例|例子|Example)\s*\n', text, maxsplit=1, flags=re.I)
    return dict(label=label, question=label, answer=lines[0].strip(), example=lines[1].strip() if len(lines)>1 else "")

def branch(label, children):
    return dict(label=label, children=children)

def arrange(items, prefix):
    if len(items) <= 8:
        return items
    size = (len(items) + 7) // 8
    return [branch(f"{prefix} {i+1}–{min(i+size, len(items))}", arrange(items[i:i+size], prefix))
            for i in range(0, len(items), size)]

def read_note(path):
    raw = path.read_text(encoding="utf-8-sig").strip()
    raw = re.sub(r"\A---\s*\n.*?\n---\s*\n", "", raw, count=1, flags=re.S)
    sections = re.split(r"(?m)^#{1,3} +(.+?)\s*$", raw)
    cards = []
    if sections[0].strip():
        cards.append(card("正文", sections[0]))
    for i in range(1, len(sections), 2):
        heading, body = sections[i:i+2]
        if body.strip():
            cards.append(card(heading, body))
    if not cards and raw:
        cards = [card(path.stem, raw)]
    return branch(path.stem, arrange(cards, "段落")) if cards else None

def read_folder(path):
    notes, folders = [], []
    for entry in sorted(path.iterdir(), key=lambda p: p.name.casefold()):
        if entry.name.startswith(".") or entry.is_symlink():
            continue
        if entry.is_dir():
            contents = read_folder(entry)
            if contents:
                folders.append(branch(entry.name, contents))
        elif entry.suffix.lower() == ".md":
            note = read_note(entry)
            if note:
                notes.append(note)
    return arrange(folders + notes, "分组")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("-o", "--output", type=Path, default=Path("galaxy.html"))
    parser.add_argument("--title", default=None)
    args = parser.parse_args()
    if not args.folder.is_dir():
        parser.error("请选择包含 Markdown 文件的目录")
    children = read_folder(args.folder)
    if not children:
        parser.error("目录下没有非空的 Markdown 文件")
    title = args.title or args.folder.resolve().name
    data = dict(tree=branch(title, children), sources=[], references=[])
    template = (HERE / "index.html").read_text(encoding="utf-8")
    # The renderer uses text in HTML contexts. Encode markup and literal entities first.
    def safe(value):
        if isinstance(value, dict):
            return {key:safe(item) for key,item in value.items()}
        if isinstance(value, list):
            return [safe(item) for item in value]
        return html.escape(value) if isinstance(value, str) else value
    payload = json.dumps(safe(data), ensure_ascii=False)
    head, sep, tail = template.partition('<script type="application/json" id="atlas">')
    _, end, tail = tail.partition("</script>")
    if not sep or not end:
        parser.error("模板缺少星图数据标记")
    result = head + sep + payload + end + tail
    result = result.replace("<title>知识宇宙</title>", f"<title>{html.escape(title)}</title>")
    result = result.replace("<h1>知识宇宙</h1>", f"<h1>{html.escape(title)}</h1>")
    if args.output.resolve() == (HERE / "index.html").resolve():
        parser.error("请选择另一个输出文件名，保留原始模板")
    args.output.write_text(result, encoding="utf-8")
    print(args.output.resolve())

if __name__ == "__main__":
    main()
