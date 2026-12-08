#!/usr/bin/env python3
"""Snapshot talorim.com website code from ERPNext into this repository.

Reads (never writes) Web Pages, Blog Posts, Website Settings, Website Theme,
Website Script and related settings through the Frappe REST API, and writes
them as plain files so every change shows up as a readable git diff.

Env: SITE_URL (default https://talorim.com), FRAPPE_API_KEY, FRAPPE_API_SECRET
"""
import json, os, re, sys, urllib.parse, urllib.request, shutil

SITE = os.environ.get("SITE_URL", "https://talorim.com").rstrip("/")
KEY, SECRET = os.environ.get("FRAPPE_API_KEY"), os.environ.get("FRAPPE_API_SECRET")
if not KEY or not SECRET:
    sys.exit("FRAPPE_API_KEY and FRAPPE_API_SECRET must be set")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {"modified", "modified_by", "creation", "owner", "idx", "docstatus", "doctype", "_user_tags",
        "_comments", "_assign", "_liked_by", "_seen"}

def get(path, params=None):
    url = f"{SITE}/api/resource/{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"Authorization": f"token {KEY}:{SECRET}",
                                               "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["data"]

def q(doctype):
    return urllib.parse.quote(doctype)

def slug(s):
    s = s.strip("/") or "index"
    return re.sub(r"[^\w\-/Ⴀ-ჿ]+", "-", s)

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text if text.endswith("\n") else text + "\n")

# Fields pulled out into their own files: field -> filename
CODE_FIELDS = {
    "main_section_html": "content.html", "main_section": "content.html", "main_section_md": "content.md",
    "content_html": "content.html", "content": "content.html", "content_md": "content.md",
    "css": "style.css", "javascript": "script.js", "context_script": "context_script.py",
    "header": "header.html", "head_html": "head.html", "footer": "footer.html",
    "robots_txt": "robots.txt", "custom_scss": "custom.scss", "theme_scss": "theme.scss",
    "theme_url": None, "script": "script.js", "meta_description": None,
}

def dump(doc, folder):
    meta = {}
    for k, v in sorted(doc.items()):
        if k in SKIP:
            continue
        fname = CODE_FIELDS.get(k)
        if fname and isinstance(v, str) and v.strip():
            write(os.path.join(folder, fname if k not in ("main_section_md", "content_md") else fname), v)
        else:
            meta[k] = v
    write(os.path.join(folder, "meta.json"), json.dumps(meta, ensure_ascii=False, indent=2, default=str))

def collection(doctype, outdir, key):
    target = os.path.join(ROOT, outdir)
    shutil.rmtree(target, ignore_errors=True)
    names = [d["name"] for d in get(q(doctype), {"limit_page_length": 1000})]
    for n in names:
        doc = get(f"{q(doctype)}/{urllib.parse.quote(n, safe='')}")
        dump(doc, os.path.join(target, slug(doc.get(key) or n)))
    print(f"{doctype}: {len(names)}")

def single(doctype, outdir):
    try:
        doc = get(f"{q(doctype)}/{q(doctype)}")
    except Exception as e:  # not installed or no permission
        print(f"{doctype}: skipped ({e})")
        return
    target = os.path.join(ROOT, outdir)
    shutil.rmtree(target, ignore_errors=True)
    dump(doc, target)
    print(f"{doctype}: ok")

collection("Web Page", "pages", "route")
collection("Blog Post", "blog", "route")
collection("Website Theme", "themes", "name")
collection("Web Form", "web-forms", "route")
for dt, d in [("Website Settings", "settings/website-settings"), ("Website Script", "settings/website-script"),
              ("Contact Us Settings", "settings/contact-us"), ("Portal Settings", "settings/portal"),
              ("Blog Settings", "settings/blog")]:
    single(dt, d)
