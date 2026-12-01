"""Check this repository's Markdown subset and parse Bash without executing it.

This is not a full CommonMark/GFM parser or an external URL checker. Supported
links are inline [label](relative/path#anchor), without spaces in the URL.
"""

from collections import Counter
from pathlib import Path
import os
import re
import shutil
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^\s*(`{3,}|~{3,})([^`]*)$")
LINK = re.compile(r"\[[^\]\n]+\]\(([^\s)]+)\)")
HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.+?)(?:\s+#+)?$")
ANCHOR = re.compile(r'<a\s+(?:id|name)="([^"]+)"\s*></a>')


def slug(text):
    """GitHub-style slugs for the plain-text headings used by this guide."""
    text = re.sub(r"<[^>]+>", "", text).lower().replace("`", "")
    text = re.sub(r"[^\w\-\s]", "", text, flags=re.UNICODE)
    return text.replace(" ", "-")


def scan(text, label):
    errors, links, blocks = [], [], []
    anchors, counts = set(), Counter()
    fence, start, language, body = None, 0, "", []
    details = 0
    h1 = 0
    for number, line in enumerate(text.splitlines(), 1):
        match = FENCE.match(line)
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                if language == "bash":
                    blocks.append((start, "\n".join(body) + "\n"))
                fence = None
            else:
                # Four spaces are a Markdown list container, not shell code.
                body.append(line[4:] if line.startswith("    ") else line)
            continue
        if match:
            fence, start = match[1], number
            language, body = match[2].strip(), []
            if not language:
                errors.append(f"{label}:{number}: fence needs a language (use text for output)")
            continue
        if "<details>" in line:
            details += 1
        if "</details>" in line:
            details -= 1
            if details < 0:
                errors.append(f"{label}:{number}: unmatched </details>")
        if line.rstrip() != line:
            errors.append(f"{label}:{number}: trailing whitespace")
        heading = HEADING.match(line)
        if heading:
            h1 += len(heading[1]) == 1
            base = slug(heading[2])
            name = base if not counts[base] else f"{base}-{counts[base]}"
            counts[base] += 1
            anchors.add(name)
        for name in ANCHOR.findall(line):
            if name in anchors:
                errors.append(f"{label}:{number}: duplicate explicit anchor {name}")
            anchors.add(name)
        # Ignore inline code: it may contain examples of Markdown syntax.
        prose = re.sub(r"`[^`]*`", "", line)
        links.extend((number, url) for url in LINK.findall(prose))
    if fence:
        errors.append(f"{label}:{start}: unclosed fence")
    if details:
        errors.append(f"{label}: unbalanced details tags")
    if h1 != 1:
        errors.append(f"{label}: expected one H1, found {h1}")
    return anchors, links, blocks, errors


def validate(root, bash=None):
    errors = []
    documents = {}
    for path in sorted(root.rglob("*.md")):
        if ".git" not in path.relative_to(root).parts:
            documents[path.resolve()] = scan(path.read_text(encoding="utf-8"), path.relative_to(root))
    total_links = total_blocks = 0
    bash = bash or shutil.which("bash")
    if not bash:
        errors.append("Bash not found in PATH; syntax validation is required")
    env = os.environ.copy()
    # Do not let a caller's startup hooks or exported shell options affect parsing.
    for key in ("BASH_ENV", "ENV", "SHELLOPTS", "BASHOPTS"):
        env.pop(key, None)
    for path, (_, links, blocks, scan_errors) in documents.items():
        errors.extend(scan_errors)
        for line, url in links:
            parsed = urlsplit(url)
            if parsed.scheme or parsed.netloc:
                continue
            total_links += 1
            target = (path.parent / unquote(parsed.path)).resolve() if parsed.path else path
            if not target.is_relative_to(root.resolve()):
                errors.append(f"{path.name}:{line}: link escapes repository: {url}")
            elif not target.exists():
                errors.append(f"{path.name}:{line}: missing target: {url}")
            elif parsed.fragment:
                if target not in documents or unquote(parsed.fragment) not in documents[target][0]:
                    errors.append(f"{path.name}:{line}: missing anchor: {url}")
        for line, code in blocks:
            total_blocks += 1
            if bash:
                result = subprocess.run(
                    [bash, "--noprofile", "--norc", "-n"], input=code,
                    text=True, encoding="utf-8", capture_output=True,
                    env=env, timeout=10, check=False,
                )
                if result.returncode:
                    errors.append(f"{path.name}:{line}: Bash syntax: {result.stderr.strip()}")
    return errors, (len(documents), total_links, total_blocks)


def main():
    errors, counts = validate(ROOT)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"OK: {counts[0]} Markdown files, {counts[1]} internal links, {counts[2]} Bash blocks parsed (not executed).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
