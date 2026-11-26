#!/usr/bin/env python3
import html.parser
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
errors = []


class TagChecker(html.parser.HTMLParser):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.stack = []
        self.void = {
            "area", "base", "br", "col", "embed", "hr", "img", "input",
            "link", "meta", "param", "source", "track", "wbr",
        }

    def handle_starttag(self, tag, attrs):
        if tag not in self.void:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.void:
            return
        if not self.stack:
            errors.append(self.name + ": unexpected </" + tag + ">")
            return
        if self.stack[-1] != tag:
            errors.append(
                self.name + ": mismatched </" + tag + "> (expected </"
                + self.stack[-1] + ">)"
            )
        else:
            self.stack.pop()

    def finish(self):
        for tag in self.stack:
            errors.append(self.name + ": unclosed <" + tag + ">")


html_files = sorted(f for f in os.listdir(SITE) if f.endswith(".html"))
for name in html_files:
    path = os.path.join(SITE, name)
    with open(path, encoding="utf-8") as fh:
        content = fh.read()
    checker = TagChecker(name)
    checker.feed(content)
    checker.finish()
    for match in re.finditer(r'href="([^"]+)"', content):
        href = match.group(1)
        if href.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = os.path.join(SITE, href)
        if not os.path.exists(target):
            errors.append(name + ": broken link " + href)

css_path = os.path.join(SITE, "css", "style.css")
with open(css_path, encoding="utf-8") as fh:
    css = fh.read()
if css.count("{") != css.count("}"):
    errors.append("site/css/style.css: unbalanced braces")

license_path = os.path.join(ROOT, "LICENSE")
with open(license_path, encoding="utf-8") as fh:
    license_text = fh.read()
if "Copyright (c) 2026 Asdale Dynamics, LLC" not in license_text:
    errors.append("LICENSE: missing exact copyright line")

readme_path = os.path.join(ROOT, "README.md")
with open(readme_path, encoding="utf-8") as fh:
    readme = fh.read()
if "Asdale Dynamics, LLC" not in readme:
    errors.append("README: missing Asdale Dynamics, LLC credit")

scan_paths = [readme_path, license_path] + [
    os.path.join(SITE, f) for f in html_files
] + [css_path, os.path.join(SITE, "js", "script.js")]
for path in scan_paths:
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    if re.search(r'(sk-|AKIA|api[_-]?key|(?:password|token|secret)\s*[:=])', text, re.I):
        errors.append(os.path.basename(path) + ": possible secret pattern")

if errors:
    print("VALIDATION FAILED:")
    for error in errors:
        print("  - " + error)
    sys.exit(1)

print(
    "VALIDATION PASSED: "
    + str(len(html_files))
    + " HTML files, CSS, LICENSE, README, secrets"
)
