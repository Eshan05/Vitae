"""Generate the fictional input PDF independently of LaTeX, from the repo root."""
from pathlib import Path

import pymupdf as pdf

doc = pdf.open()
page = doc.new_page(width=612, height=792)
ink = (0.1, 0.16, 0.21)
teal = (0.02, 0.39, 0.39)


def line(y, text, font="helv", size=11, color=ink, right=False):
    width = pdf.get_text_length(text, fontname=font, fontsize=size)
    x = 562 - width if right else 50
    page.insert_text((x, y), text, fontname=font, fontsize=size, color=color)


def section(y, title):
    line(y, title, "hebo", 12, teal)
    page.draw_line((50, y + 6), (562, y + 6), color=teal, width=0.7)


def role(y, name, dates, *lines):
    line(y, name, "hebo", 12)
    line(y, dates, size=10, right=True)
    for i, text in enumerate(lines):
        line(y + 19 + 15 * i, text)


page.draw_line((50, 39), (562, 39), color=teal, width=4)
line(84, "Iris Fenley", "tibo", 38)
line(107, "Exhibition Designer", "hebo", 14, teal)
line(129, "Seattle, WA   /   iris@example.org   /   example.org/iris")
for left, right, uri in [(129, 216, "mailto:iris@example.org"), (236, 315, "https://example.org/iris")]:
    page.insert_link(dict(kind=pdf.LINK_URI, **{"from": pdf.Rect(left, 117, right, 132)}, uri=uri))

section(166, "EXPERIENCE")
role(196, "Senior Exhibition Designer, Soundline Museum", "2022 to present",
     "Led the redesign of four permanent galleries with a team of six fabricators and educators.",
     "Tested tactile maps with 28 visitors and moved the orientation station to the entrance.",
     "Reduced installation time from ten days to six by standardizing wall panel connections.")
role(282, "Exhibition Designer, Alder Pier Studio", "2018 to 2022",
     "Designed a traveling exhibition on coastal migration for nine public libraries.",
     "Built a modular display that fits through a standard doorway and packs into two crates.",
     "Trained library staff to install each exhibit without a specialist crew.")
role(368, "Design Assistant, Foldworks", "2016 to 2018",
     "Produced scale models and fabrication drawings for 14 community history exhibits.",
     "Created a materials library with cost, lead time and reuse notes for each sample.")

section(448, "SELECTED WORK")
role(478, "The Sound Beneath the Pier", "2025",
     "Paired underwater recordings with a tactile shoreline model for a marine science gallery.",
     "Worked with local fishers to identify the sounds of seasonal boat traffic.")
role(549, "Letters from Home", "2023",
     "Designed adjustable reading tables for a collection of 120 handwritten letters.",
     "Tested lighting angles with conservators to limit glare and protect fragile paper.")

section(629, "EDUCATION")
role(659, "BFA in Industrial Design, West Harbor College", "2016")
section(708, "TOOLS AND METHODS")
line(738, "Rhino, AutoCAD, Illustrator, scale modeling, accessible wayfinding and visitor interviews")
doc.set_metadata({"author": "Iris Fenley", "title": "Iris Fenley - Exhibition Designer"})
doc.save(Path(__file__).with_name("original.pdf"), deflate=True, no_new_id=True)
