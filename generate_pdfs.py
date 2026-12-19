#!/usr/bin/env python3
"""Generate descriptor PDFs for the three DOI works (standard library only)."""
import os
import textwrap

WORKS = [
    {
        "path": "multi-site-decision-governance/multi-site-decision-governance.pdf",
        "title": "Multi-Site Decision Governance",
        "meta": "Software, version 0.1.1. Published 17 December 2026. Zenodo. License CC BY 4.0.",
        "doi": "10.5281/zenodo.25316555",
        "url": "https://tejaa92.github.io/publications/multi-site-decision-governance/",
        "abstract": "An auditable practitioner toolkit for multi-site decision governance. It provides ADIV (Authority, Dependency, Incentive, Velocity) decision diagnostics, a decision record template, deployment sequencing guidance, and post-implementation benefit validation for organizations rolling out systems across multiple sites. The toolkit is designed so that each governance decision, its rationale, its dependencies and its expected benefits can be recorded, reviewed and checked after implementation.",
        "keywords": "decision governance; multi-site deployment; ADIV; decision diagnostics; deployment sequencing; benefit validation; industrial IoT",
        "cite": "Chayanam, Surya Teja (2026). Multi-Site Decision Governance (Version 0.1.1) [Software]. Zenodo. https://doi.org/10.5281/zenodo.25316555",
    },
    {
        "path": "andonlife-6000/andonlife-6000.pdf",
        "title": "ANDONLIFE-6000: A Synthetic Andon Event-Lifecycle Dataset for Exception-Management Research",
        "meta": "Dataset, version 3. Published 16 December 2026. Zenodo. License CC BY 4.0.",
        "doi": "10.5281/zenodo.25312430",
        "url": "https://tejaa92.github.io/publications/andonlife-6000/",
        "abstract": "ANDONLIFE-6000 is a synthetic andon event-lifecycle dataset for exception-management research. It contains 6,000 simulated andon events and models the full lifecycle of a production exception - detection, escalation, acknowledgement, containment, resolution and closure - together with event severity, timing, ownership and outcome attributes. The dataset supports reproducible research on exception management, escalation policy and incident response without exposing operational data from real production environments. All records are synthetic.",
        "keywords": "andon; exception management; event lifecycle; synthetic dataset; manufacturing; escalation; incident response",
        "cite": "Chayanam, Surya Teja (2026). ANDONLIFE-6000: A Synthetic Andon Event-Lifecycle Dataset for Exception-Management Research (Version 3) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25312430",
    },
    {
        "path": "syndeploy-240/syndeploy-240.pdf",
        "title": "SYNDEPLOY-240: A Synthetic Multi-Site Industrial IoT Deployment Planning Dataset for Rollout Sequencing Research",
        "meta": "Dataset. Published 11 December 2026. Zenodo. License CC BY 4.0.",
        "doi": "10.5281/zenodo.23648012",
        "url": "https://tejaa92.github.io/publications/syndeploy-240/",
        "abstract": "SYNDEPLOY-240 is a synthetic multi-site industrial IoT deployment planning dataset for rollout sequencing research. It describes 240 candidate industrial sites with attributes for site readiness, infrastructure and dependency constraints, deployment risk, cost, expected benefit and sequencing priority. The dataset supports reproducible research on how multi-site rollouts should be ordered when sites differ in readiness, risk and value. All records are synthetic and do not describe real facilities.",
        "keywords": "industrial IoT; multi-site deployment; rollout sequencing; synthetic dataset; deployment planning; site readiness",
        "cite": "Chayanam, Surya Teja (2026). SYNDEPLOY-240: A Synthetic Multi-Site Industrial IoT Deployment Planning Dataset for Rollout Sequencing Research [Data set]. Zenodo. https://doi.org/10.5281/zenodo.23648012",
    },
]


def esc(text):
    return text.replace(chr(92), chr(92) * 2).replace("(", chr(92) + "(").replace(")", chr(92) + ")")


def make_pdf(work):
    lines = []
    for part in textwrap.wrap(work["title"], 58):
        lines.append((part, 15, 19, 0))
    lines.append(("Surya Teja Chayanam", 12, 16, 14))
    lines.append(("ORCID: 0009-0006-1284-0770", 11, 15, 0))
    for part in textwrap.wrap(work["meta"], 88):
        lines.append((part, 11, 15, 0))
    lines.append(("DOI: https://doi.org/" + work["doi"], 11, 15, 6))
    lines.append(("Canonical page: " + work["url"], 11, 15, 0))
    lines.append(("Abstract", 13, 17, 18))
    for part in textwrap.wrap(work["abstract"], 88):
        lines.append((part, 11, 15, 0))
    lines.append(("Keywords", 13, 17, 18))
    for part in textwrap.wrap(work["keywords"], 88):
        lines.append((part, 11, 15, 0))
    lines.append(("How to cite", 13, 17, 18))
    for part in textwrap.wrap(work["cite"], 88):
        lines.append((part, 11, 15, 0))
    note = "This is the descriptor PDF for the DOI-registered work above. The full work, its files and its version history are available at the DOI link."
    for part in textwrap.wrap(note, 88):
        lines.append((part, 11, 15, 12 if part == textwrap.wrap(note, 88)[0] else 0))
    stream = ""
    y = 756
    for text, size, leading, gap in lines:
        y -= gap
        font = "F2" if size > 11 else "F1"
        stream += "BT /%s %d Tf 56 %d Td (%s) Tj ET\n" % (font, size, y, esc(text))
        y -= leading
    stream_bytes = stream.encode("ascii")
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R /Resources << /Font << /F1 5 0 R /F2 6 0 R >> >> >>",
        b"<< /Length " + str(len(stream_bytes)).encode() + b" >>\nstream\n" + stream_bytes + b"endstream",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>",
        ("<< /Title (%s) /Author (Surya Teja Chayanam) /Subject (%s) /Keywords (%s) /Creator (tejaa92/publications) >>" % (esc(work["title"]), esc(work["abstract"][:180]), esc(work["keywords"]))).encode("ascii"),
    ]
    out = b"%PDF-1.4\n"
    offsets = []
    for i, obj in enumerate(objects, start=1):
        offsets.append(len(out))
        out += str(i).encode() + b" 0 obj\n" + obj + b"\nendobj\n"
    xref = len(out)
    out += b"xref\n0 " + str(len(objects) + 1).encode() + b"\n"
    out += b"0000000000 65535 f \n"
    for off in offsets:
        out += ("%010d 00000 n \n" % off).encode()
    out += b"trailer\n<< /Size " + str(len(objects) + 1).encode() + b" /Root 1 0 R /Info 7 0 R >>\nstartxref\n" + str(xref).encode() + b"\n%%EOF\n"
    return out


if __name__ == "__main__":
    for work in WORKS:
        folder = os.path.dirname(work["path"])
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(work["path"], "wb") as handle:
            handle.write(make_pdf(work))
        print("wrote", work["path"])
