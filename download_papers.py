import arxiv
import os

papers = [
    {"id": "2405.20947", "title": "OR-Bench"},
    {"id": "2406.14598", "title": "SORRY-Bench"},
    {"id": "2311.08253", "title": "Persona_Helpful_Assistant"},
    {"id": "2408.11049", "title": "Persona_Features_Misalignment"},
    {"id": "2410.10645", "title": "FalseReject"},
]

for p in papers:
    print(f"Downloading {p['title']} ({p['id']})...")
    search = arxiv.Search(id_list=[p['id']])
    paper = next(search.results())
    paper.download_pdf(dirpath="papers", filename=f"{p['id']}_{p['title'].replace(' ', '_')}.pdf")
