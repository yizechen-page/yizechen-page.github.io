from pathlib import Path
from html import escape
from datetime import date
import json, re, shutil
import markdown
from pybtex.database import parse_file, BibliographyData
from pybtex.richtext import Text
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"
OUT.mkdir(exist_ok=True)
shutil.copytree(ROOT / "assets", OUT / "assets", dirs_exist_ok=True)
shutil.copy(ROOT / "publications.bib", OUT / "publications.bib")
(OUT / "papers").mkdir(exist_ok=True)
(OUT / "citations").mkdir(exist_ok=True)
env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=select_autoescape())
base = env.get_template("base.html")
nav = [("About", "about.html"), ("Group", "people.html"), ("Publications", "publications.html"), ("Courses", "courses.html")]

def render(path, title, body, active, root=""):
    (OUT / path).write_text(base.render(title=title, body=body, active=active, root=root, navigation=nav, year=date.today().year), encoding="utf-8")

def plain(value):
    return Text.from_latex(value).render_as("text")

def safe_url(value):
    return value if value.startswith(("https://", "http://")) else ""

bib = parse_file(str(ROOT / "publications.bib"))
metadata = json.loads((ROOT / "papers/index.json").read_text())
papers = []
for key, entry in bib.entries.items():
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", key):
        raise ValueError(f"Citation key must be filename-safe: {key}")
    fields = {k: plain(v) for k, v in entry.fields.items()}
    fields.update(key=key, title=plain(entry.fields.get("title", key)), authors=", ".join(plain(" ".join(p.first_names + p.middle_names + p.prelast_names + p.last_names + p.lineage_names)) for p in entry.persons.get("author", [])))
    citation = BibliographyData({key: entry}).to_string("bibtex")
    fields["bibtex"] = citation
    (OUT / "citations" / f"{key}.bib").write_text(citation, encoding="utf-8")
    papers.append(fields)
papers.sort(key=lambda p: (p.get("year", ""), p["title"]), reverse=True)
rows = []
for p in papers:
    venue = ". ".join(filter(None, [p.get("journal") or p.get("booktitle"), p.get("year"), p.get("note")]))
    links = []
    for field, label in [("url", "Paper"), ("doi", "DOI"), ("code", "Code"), ("project", "Project"), ("slides", "Slides"), ("video", "Video")]:
        value = p.get(field, "")
        if field == "doi" and value and not value.startswith("http"):
            value = "https://doi.org/" + value
        if safe_url(value):
            links.append(f'<a href="{escape(value, quote=True)}">{label}</a>')
    slug = p.get("overview")
    if slug in metadata:
        links.append(f'<a href="papers/{escape(slug)}.html">Overview</a>')
    links.append(f'<a download href="citations/{p["key"]}.bib">Download citation</a>')
    rows.append(f'<article class="paper"><h3>{escape(p["title"])}</h3><p>{escape(p["authors"])}</p><p class="venue">{escape(venue)}</p><div class="links">{"".join(links)}</div><details><summary>BibTeX</summary><pre>{escape(p["bibtex"])}</pre></details></article>')
body = '<h1>Publications</h1><p><a href="publications.bib" download>Download bibliography</a> · <a href="https://scholar.google.com/citations?user=G1NiRmwAAAAJ">Google Scholar</a></p><label for="search">Search publications</label><input id="search" type="search" placeholder="Title, author, year, or venue"><p id="empty" hidden>No publications match your search.</p>' + "".join(rows)
body += """<script>const search=document.getElementById('search');const rows=[...document.querySelectorAll('.paper')];search.addEventListener('input',()=>{const query=search.value.toLowerCase().trim();let count=0;for(const row of rows){row.hidden=!row.textContent.toLowerCase().includes(query);if(!row.hidden)count++;}document.getElementById('empty').hidden=count>0;});</script>"""
render("publications.html", "Publications", body, "publications.html")
highlights = []
for slug, meta in metadata.items():
    p = next(p for p in papers if p["key"] == meta["citation_key"])
    p.update(overview=slug, summary=meta["summary"])
    highlights.append(p)
    body = '<p><a href="../index.html">Home</a> · <a href="../publications.html">Publications</a></p>' + markdown.markdown((ROOT / "papers" / f"{slug}.md").read_text())
    body += '<h2>Paper</h2><p>' + escape(p["title"]) + '</p><p>' + escape(p["authors"]) + '</p>'
    if safe_url(p.get("url", "")):
        body += '<p><a href="' + escape(p["url"], quote=True) + '">Read the paper</a></p>'
    body += '<p><a download href="../citations/' + p["key"] + '.bib">Download BibTeX</a></p>'
    render(f"papers/{slug}.html", p["title"], body, "publications.html", "../")
home = env.from_string((ROOT / "content/home.html").read_text()).render(news=(ROOT / "content/news.html").read_text(), highlights=highlights)
render("index.html", "Home", home, "index.html")
groups = json.loads((ROOT / "content/members.json").read_text())
for group in groups:
    for member in group["members"]:
        stem = member["photo"]
        if not re.fullmatch(r"[a-z0-9-]+", stem):
            raise ValueError(f"Invalid member photo name: {stem}")
        photo = next((f"assets/people/{stem}{ext}" for ext in (".jpg", ".jpeg", ".png", ".webp")
                      if (ROOT / f"assets/people/{stem}{ext}").is_file()), "assets/people/default.png")
        member.update(photo_url=photo, is_default=photo.endswith("/default.png"))
group_body = env.from_string((ROOT / "content/people.html").read_text()).render(groups=groups)
render("people.html", "Group", group_body, "people.html")
for page, title in [("about", "About"), ("courses", "Courses")]:
    render(page + ".html", title, (ROOT / "content" / (page + ".html")).read_text(), page + ".html")
(OUT / ".nojekyll").touch()
print(f"Built {len(papers)} publications and {len(highlights)} paper introductions in {OUT}")
