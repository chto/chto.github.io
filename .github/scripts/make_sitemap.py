"""Write sitemap.xml with <lastmod> dates taken from git history.

Needs a full clone (fetch-depth: 0). Run from the repository root.
"""
import json
import subprocess

SITE = "https://chunhaoto.com/"
PAPERS = "assets/data/publications.json"
# URL path -> source file (None: lives in another repository, so no date)
PAGES = {
    "": "index.html",
    "publications.html": "publications.html",
    "interactive.html": "interactive.html",
    "Roman_commissioning/": "Roman_commissioning/index.html",
    "assets/interactive/footprint_interactive.html": "assets/interactive/footprint_interactive.html",
    "Roman_commissioning/roman_comm_footprint_L1.html": "Roman_commissioning/roman_comm_footprint_L1.html",
    "Roman_commissioning/roman_comm_footprint_L2.html": "Roman_commissioning/roman_comm_footprint_L2.html",
    "cardinalsim/": None,
}


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def commits(path):
    """(hash, UTC date) of each commit touching path, newest first."""
    out = git("-c", "log.showSignature=false", "log", "--date=format-local:%Y-%m-%d",
              "--format=%H %cd", "--", path)
    return [line.split() for line in out.splitlines()]


def papers_changed():
    """Date the list of papers last changed, ignoring citation-count updates."""
    def bibcodes(commit):
        return {p["bibcode"] for p in json.loads(git("show", f"{commit}:{PAPERS}"))}

    history = commits(PAPERS)
    latest = bibcodes(history[0][0])
    date = history[0][1]
    for commit, day in history[1:]:
        try:
            if bibcodes(commit) != latest:
                break
        except (subprocess.CalledProcessError, ValueError, KeyError, TypeError):
            break
        date = day
    return date


lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for page, source in PAGES.items():
    lastmod = ""
    if source:
        date = commits(source)[0][1]
        if page == "publications.html":
            date = max(date, papers_changed())
        lastmod = f"<lastmod>{date}</lastmod>"
    lines.append(f"  <url><loc>{SITE}{page}</loc>{lastmod}</url>")
lines.append("</urlset>")

with open("sitemap.xml", "w") as f:
    f.write("\n".join(lines) + "\n")
