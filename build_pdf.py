"""Build the research notes. Requires Pandoc 3.15 on PATH. See README for packages."""
from io import BytesIO
from pathlib import Path
import subprocess

from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen.canvas import Canvas
import typst

ROOT = Path(__file__).resolve().parent
SOURCES = ("overview.md", "incidences.md", "construction.md")
TITLE = "Distinct circumradii in the plane"
STYLE = r"""
#set page(paper: "a4", margin: (x: 25mm, y: 24mm))
#set text(font: "Libertinus Serif", size: 11.6pt, fill: rgb("#161e29"), lang: "en")
#set par(leading: 0.70em, justify: true, spacing: 0.86em)
#show link: set text(fill: rgb("#00655d"))
#show heading.where(level: 1): set text(size: 19pt, fill: rgb("#112f48"))
#show heading.where(level: 2): set text(size: 14pt, fill: rgb("#112f48"))
#set table(stroke: (x,y) => (bottom: 0.35pt + rgb("#cadae1")),
           inset: (x: 8pt, y: 4pt))
#show table: set text(size: 10pt)
"""


def typeset(source):
    md = (ROOT / source).read_text(encoding="utf-8")
    return subprocess.run(
        ["pandoc", "-f", "markdown", "-t", "typst", "--wrap=none"],
        input=md, text=True, capture_output=True, check=True
    ).stdout


def page_furniture(width, height, index, pages, title):
    stream = BytesIO()
    canvas = Canvas(stream, pagesize=(width, height), invariant=1)
    canvas.setStrokeColorRGB(.73, .79, .82)
    canvas.setLineWidth(.55)
    canvas.line(71, height-47, width-71, height-47)
    canvas.setFillColorRGB(.09, .25, .34)
    canvas.setFont("Helvetica-Bold", 8)
    canvas.drawString(71, height-39, "DISCRETE GEOMETRY    /    827  +  831")
    canvas.setFont("Helvetica", 8)
    canvas.drawRightString(width-71, height-39, "RESEARCH NOTE     •     DECEMBER 2026")
    canvas.drawString(71, 37, "Fahd Afwallah     /     " + title)
    canvas.drawRightString(width-71, 37, f"{index}    /    {pages}")
    canvas.save()
    return PdfReader(stream).pages[0]


def build(sources, title, filename):
    sections = [typeset(s) for s in sources]
    if filename in ("paths.pdf", "metrics.pdf", "motions.pdf", "rigidity.pdf", "nested.pdf", "projection.pdf"):
        sections[0] = "#set text(size: 11.25pt)\n" + sections[0]
    if filename in ("bounds.pdf", "fields.pdf"):
        sections[-1] = "#set text(size: 11pt)\n" + sections[-1]
    if filename == "barrier.pdf":
        sections[0] = "#set text(size: 11.35pt)\n" + sections[0]
    if filename == "descent.pdf":
        sections[0] = "#set text(size: 11pt)\n" + sections[0]
        sections[2] = "#set text(size: 11pt)\n" + sections[2]
    if filename == "images.pdf":
        sections[1] = "#set text(size: 11pt)\n" + sections[1]
    if filename == "hyperbola.pdf":
        for num in (3, 4, 5, 6):
            marker = f"== {num}. "
            sections[0] = sections[0].replace(marker, "#pagebreak(weak: true)\n" + marker)
        sections[0] = "#set text(size: 10.85pt)\n" + sections[0]
    body = STYLE + "\n#pagebreak(weak: true)\n".join(sections)
    pdf = PdfReader(BytesIO(typst.compile(body.encode(), timestamp=1797811200)))
    output = PdfWriter(clone_from=pdf)
    output.add_metadata({"/Title": title, "/Author": "Fahd Afwallah"})
    for i, page in enumerate(output.pages, 1):
        page.merge_page(page_furniture(float(page.mediabox.width),
                                       float(page.mediabox.height), i, len(pdf.pages), title))
    path = ROOT / "output" / "pdf" / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    output.write(path)
    print(f"{len(pdf.pages)} pages written to {path}")


if __name__ == "__main__":
    build(SOURCES, TITLE, "circumradii.pdf")
    build(("curves.md",), "Points on an algebraic curve", "curves.pdf")
    build(("reconstruction.md",), "Reconstructing counterexamples", "reconstruction.pdf")
    build(("exchange.md",), "Reconstruction by a single exchange", "exchange.pdf")
    build(("filter.md",), "Counting possible extensions", "filter.pdf")
    build(("hyperbola.md",), "Repeated circumradii on a hyperbola", "hyperbola.pdf")
    build(("tangent.md", "paths.md"), "A power saving for distinct circumradii", "paths.pdf")
    build(("metrics.md",), "Distinct circumradii in an affine class", "metrics.pdf")
    build(("projective.md", "degrees.md"), "Projective images and metric degrees", "images.pdf")
    build(("scales.md", "radial.md"), "Upper and lower bounds for distinct circumradii", "bounds.pdf")
    build(("five.md", "translate.md", "quadratic.md"), "Arithmetic restrictions and translations", "fields.pdf")
    build(("six.md", "cycle.md", "four.md"), "Sidon selection and four conjugate metrics", "sidon.pdf")
    build(("two.md", "three.md", "pencils.md"), "Two and three conjugate metrics", "descent.pdf")
    build(("arithmetic.md",), "Arithmetic bounds for distinct circumradii", "arithmetic.pdf")
    build(("frequency.md", "nash.md"), "A Fourier bound for Sidon subsets", "frequency.pdf")
    build(("barrier.md",), "Limits of the shell argument", "barrier.pdf")
    build(("motions.md",), "Filtering by repeated motions", "motions.pdf")
    build(("angular.md", "angular-limit.md"), "An angular kernel for distinct circumradii", "angular.pdf")
    build(("close.md",), "Close triples on algebraic curves", "close.pdf")
    build(("rigidity.md",), "Product rigidity for circumradius comparisons", "rigidity.pdf")
    build(("nested.md",), "Nested partitions for distinct circumradii", "nested.pdf")
    build(("projection.md",), "Projection kernels and distinct circumradii", "projection.pdf")
    build(("local.md",), "Local distributions on a lattice shell", "local.pdf")
    build(("moments.md",), "Fourth moments for distinct circumradii", "moments.pdf")
    build(("pivots.md",), "Rich comparisons and distinct circumradii", "pivots.pdf")
    build(("definable.md",), "Distinct circumradii on definable curves", "definable.pdf")
    build(("arrays.md",), "Circumradii in three arrays and in group tables", "arrays.pdf")
    build(("displacement.md",), "Displacement grids for distinct circumradii", "displacement.pdf")
    build(("shared.md",), "How many groups must share a circumradius?", "shared.pdf")
    build(("tubes.md",), "Distinct circumradii from projection estimates", "tubes.pdf")
    build(("annuli.md",), "Distinct circumradii across many distance scales", "annuli.pdf")
    build(("joint.md",), "Joint partitions and conditional ranks of circumradii", "joint.pdf")
    build(("gaps.md",), "Distinct circumradii in separated clusters", "gaps.pdf")
    build(("special.md",), "Three integer evaluations for distinct circumradii", "special.pdf")
    build(("binary.md",), "Three projections on a binary hierarchy", "binary.pdf")
    build(("disks.md",), "Heavy balls of the random circumdisk metric", "disks.pdf")
    build(("packing.md",), "Passing the continuous shell test with dense lattices", "packing.pdf")
    build(("gradient.md",), "Distinct circumradii on hierarchies with arbitrary scale gaps", "gradient.pdf")
    build(("height.md",), "Can rounding a convex height recover the whole ball?", "height.pdf")
    build(("transverse.md",), "Three nonlinear projections and distinct circumradii", "transverse.pdf")
    build(("boxes.md",), "A restriction on the scales of near-extremal circumradius sets", "boxes.pdf")
    build(("hierarchy.md",), "Distinct circumradii on separated trees", "hierarchy.pdf")
    build(("phase.md",), "Rounded heights at a fixed phase", "phase.pdf")
    build(("sync.md",), "Common distance scales for Erdős 827", "sync.pdf")
    build(("single.md",), "One dispersed group and triangle scales", "single.pdf")
    build(("asynchronous.md",), "Distinct circumradii on arbitrary separated trees", "asynchronous.pdf")
    build(("jets.md",), "Recovering late digits from a circumradius", "jets.pdf")
    build(("pairjets.md",), "Counting pairs of truncated radius comparisons", "pairjets.pdf")
    build(("chords.md",), "Chord directions and repeated circumradii", "chords.pdf")
    build(("cubes67.md",), "The binary seven-cube and finite bounds for distinct circumradii", "cubes67.pdf")
    build(("visits.md",), "Visits to clusters in the circumradius problem", "visits.pdf")
    build(("contact.md",), "Tangent directions of rich comparison curves", "contact.pdf")
    build(("triples.md",), "Separating algebraic graphs at three common points", "triples.pdf")
    build(("curvature.md",), "Second derivatives and the distinct circumradius threshold", "curvature.pdf")
    build(("cutting.md",), "Cutting algebraic curves to at most two intersections", "cutting.pdf")
    build(("neighbors.md",), "Pairs of points inside triples on algebraic curves", "neighbors.pdf")
    build(("thresholds.md",), "Repeated circumradii and tangent labels", "thresholds.pdf")
