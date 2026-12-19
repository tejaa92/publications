import textwrap
from pathlib import Path

DOCS = [
    ("multi-site-decision-governance/multi-site-decision-governance.pdf", "Multi-Site Decision Governance", [
        "Multi-Site Decision Governance", "", "Surya Teja Chayanam", "ORCID: 0009-0006-1284-0770", "",
        "Software, v0.1.1. Published 17 December 2026. Zenodo.",
        "Version DOI: 10.5281/zenodo.25316555",
        "Concept DOI (all versions): 10.5281/zenodo.25316554",
        "License: Apache-2.0", "", "Abstract", "",
        "Generic decision-rights and ADIV (Authority, Disposition, Implementation, Verification) templates with synthetic examples only. No deployment or adoption is claimed.", "",
        "Keywords: ADIV; Authority Disposition Implementation Verification; decision governance; decision provenance; deployment governance; Industrial IoT; multi-site operations; decision records", "",
        "How to cite: Chayanam, Surya Teja (2026). Multi-Site Decision Governance (v0.1.1) [Software]. Zenodo. https://doi.org/10.5281/zenodo.25316555",
        "Canonical page: https://tejaa92.github.io/publications/multi-site-decision-governance/",
    ]),
    ("andonlife-6000/andonlife-6000.pdf", "ANDONLIFE-6000", [
        "ANDONLIFE-6000: A Synthetic Andon Event-Lifecycle Dataset for Exception-Management Research", "",
        "Surya Teja Chayanam", "ORCID: 0009-0006-1284-0770", "",
        "Dataset, v3. Published 16 December 2026. Zenodo.",
        "Version DOI: 10.5281/zenodo.25312430",
        "Concept DOI (all versions): 10.5281/zenodo.23649336",
        "License: CC BY 4.0", "", "Abstract", "",
        "A synthetic andon event-lifecycle dataset of 6,000 records for exception-management research, covering event creation, acknowledgement, escalation and resolution. Synthetic data only; no claim of external adoption or production use is made.", "",
        "Keywords: andon; exception management; event lifecycle; synthetic dataset; manufacturing operations", "",
        "How to cite: Chayanam, Surya Teja (2026). ANDONLIFE-6000 (v3) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.25312430",
        "Canonical page: https://tejaa92.github.io/publications/andonlife-6000/",
    ]),
    ("syndeploy-240/syndeploy-240.pdf", "SYNDEPLOY-240", [
        "SYNDEPLOY-240: A Synthetic Multi-Site Industrial IoT Deployment Planning Dataset for Rollout Sequencing Research", "",
        "Surya Teja Chayanam", "ORCID: 0009-0006-1284-0770", "",
        "Dataset, v1.1.0. Published 25 October 2026. Zenodo.",
        "Version DOI: 10.5281/zenodo.23648012",
        "Concept DOI (all versions): 10.5281/zenodo.23648011",
        "License: CC BY 4.0", "", "Abstract", "",
        "A synthetic dataset for studying multi-site industrial IoT deployment planning and rollout sequencing: 240 sites across 5 region bands (north, south, east, west, central) in 4 rollout waves. Synthetic data only; no claim of external adoption or production use is made.", "",
        "Keywords: industrial IoT; multi-site deployment; rollout sequencing; synthetic dataset; deployment planning", "",
        "How to cite: Chayanam, Surya Teja (2026). SYNDEPLOY-240 (v1.1.0) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.23648012",
        "Canonical page: https://tejaa92.github.io/publications/syndeploy-240/",
    ]),
]

def esc(s):
    return s.replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)')

def make_pdf(path, title, lines):
    wrapped = []
    for line in lines:
        wrapped.extend(textwrap.wrap(line, 92) or [''])
    content = ['BT', '/F1 11 Tf', '50 750 Td', '14 TL']
    for i, line in enumerate(wrapped):
        if i:
            content.append('T*')
        content.append(f"({esc(line)}) Tj")
    content.append('ET')
    stream = '\n'.join(content).encode('latin-1', 'replace')
    objects = [
        b'<< /Type /Catalog /Pages 2 0 R >>',
        b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
        b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>',
        b'<< /Length ' + str(len(stream)).encode() + b' >>\nstream\n' + stream + b'\nendstream',
        b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',
        ('<< /Title (' + esc(title) + ') /Author (Surya Teja Chayanam) >>').encode('latin-1', 'replace'),
    ]
    out = bytearray(b'%PDF-1.4\n')
    offsets = []
    for i, obj in enumerate(objects, 1):
        offsets.append(len(out))
        out += f"{i} 0 obj\n".encode() + obj + b"\nendobj\n"
    xref = len(out)
    out += f"xref\n0 {len(objects)+1}\n".encode()
    out += b'0000000000 65535 f \n'
    for off in offsets:
        out += f"{off:010d} 00000 n \n".encode()
    out += f"trailer\n<< /Size {len(objects)+1} /Root 1 0 R /Info 6 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    Path(path).write_bytes(bytes(out))
    print(path, len(out))

for path, title, lines in DOCS:
    make_pdf(path, title, lines)
