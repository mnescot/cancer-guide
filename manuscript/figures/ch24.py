"""Figures for Chapter 24, Azure for Governed Model Delivery."""
import numpy as np
from style import COPPER, GREY, NAVY, PALE, SAND, TEAL, Diagram, new_figure, save


def architecture():
    """Figure 24.1: the workload on Azure, with the identity that acts at each hop."""
    d = Diagram(10, 5.5)
    d.band(0.2, 9.8, 3.6, 5.35, label="Data (storage account with private endpoint; keys in Key Vault)")
    src = d.box(1.2, 4.3, "Health Data\nServices\n(FHIR, DICOM)", w=1.7, h=1.0)
    cur = d.box(4.2, 4.3, "Curated\nParquet snapshot\n(data asset cohort:8)", w=2.3, h=1.0, fill="white")
    att = d.box(6.6, 4.3, "Attempt\noutputs", w=1.5, h=1.0, fill="white")
    rel = d.box(8.7, 4.3, "Approved\nrelease", w=1.6, h=1.0, fill=SAND, edge=COPPER)
    d.band(0.2, 9.8, 1.45, 3.4, fill="#F4F7F8", label="Azure Machine Learning workspace (managed virtual network)")
    dev = d.box(1.2, 2.3, "Developer\n(Entra user)", w=1.7, h=0.9)
    job = d.box(4.2, 2.3, "Command job on\ncompute cluster", w=2.3, h=0.9, fill=PALE)
    reg = d.box(6.75, 2.3, "Registry: model,\nenvironment", w=1.8, h=0.9)
    gate = d.box(8.7, 2.3, "Release\ngate", w=1.3, h=0.9, fill=SAND, edge=COPPER)
    d.arrow(src, cur, "export")
    d.arrow(dev, job, "submit")
    d.arrow(cur, job)
    d.arrow(job, att)
    d.arrow(reg, job)
    d.arrow(att, gate)
    d.arrow(gate, rel)
    d.note(1.2, 0.95, "identity: the person\nmay submit, not approve", size=7)
    d.note(4.1, 0.95, "identity: compute's managed\nidentity reads curated,\nwrites attempts only", size=7)
    d.note(6.75, 0.95, "identity: compute pulls\nimage by digest", size=7)
    d.note(8.7, 0.95, "identity: release\nidentity, separate\nfrom both", size=7, color=COPPER)
    d.note(5, 0.2, "Each arrow is a request made by one principal and checked by one control.", italic=True)
    d.save("ch24-architecture")


def scope():
    """Figure 24.2: scopes inherit downward; management and data access are separate."""
    d = Diagram(10, 4.7)
    levels = [("Management group", 4.3), ("Subscription", 3.5), ("Resource group", 2.7),
              ("Resource: storage account", 1.9), ("Container: curated", 1.1)]
    boxes = [d.box(2.2, y, name, w=3.4, h=0.55, fill=PALE if i < 3 else "white")
             for i, (name, y) in enumerate(levels)]
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    d.note(2.2, 0.35, "a role assigned at any level applies\nto everything beneath it", size=7.5, italic=True)
    d.box(7.3, 3.7, "Control plane\ncreate, configure, delete resources\ne.g. role Contributor", w=4.4, h=1.0, fill="white")
    d.box(7.3, 1.7, "Data plane\nread and write the stored data\ne.g. role Storage Blob Data Reader", w=4.4, h=1.0,
          fill=SAND, edge=COPPER)
    d.note(7.3, 2.7, "a grant on one plane\ndoes not imply the other", italic=True)
    d.save("ch24-scope")


def promotion():
    """Figure 24.3: gates between a candidate and the release."""
    d = Diagram(10, 3.3)
    steps = [("Candidate", "model, image\nand schema\ndigests", "white", NAVY),
             ("Provenance", "built by the\npipeline from\npinned inputs?", PALE, NAVY),
             ("Fixtures", "boundary cases:\nfeatures, scores\nand decisions", PALE, NAVY),
             ("Review", "independent\napprover signs\nthe digests", PALE, NAVY),
             ("Release", "deploy by digest;\nrollback target\nverified", SAND, COPPER)]
    boxes = []
    for i, (title, body, fill, edge) in enumerate(steps):
        x = 1.05 + i * 1.97
        boxes.append(d.box(x, 2.0, body, w=1.7, h=1.25, fill=fill, edge=edge, size=7.5))
        d.note(x, 2.9, title, bold=True, color=edge, size=8)
    for a, b in zip(boxes, boxes[1:]):
        d.arrow(a, b)
    d.note(5, 0.75, "Any gate that cannot be evaluated stops the promotion (fail closed).\n"
                    "A change to any artifact creates a new candidate and restarts at the left.", italic=True)
    d.save("ch24-promotion")


def data_path():
    """Figure 24.4: bytes moved by a download and by on-demand reads."""
    fig, ax = new_figure(2.8)
    fraction = np.linspace(0, 1, 101)
    ax.plot(fraction * 100, np.full_like(fraction, 24), color=NAVY, linestyle="-", label="download once (24 GiB)")
    for rereads, color, style in [(1, TEAL, "--"), (5, COPPER, "-."), (13, GREY, ":")]:
        label = "mount, each file read once" if rereads == 1 else f"mount, {rereads} remote reads per file"
        ax.plot(fraction * 100, np.minimum(24 * fraction * rereads, 60), color=color, linestyle=style, label=label)
    ax.axvline(8, color=GREY, lw=0.8)
    ax.text(8.7, 18.5, "job reads 8%\nof the files", fontsize=7.5, color=GREY, va="top")
    ax.set(xlabel="Share of the cohort's files the job actually reads (%)", ylabel="Data moved (GiB)", xlim=(0, 50),
           ylim=(0, 48))
    ax.legend(loc="upper right")
    save(fig, "ch24-data-path")


if __name__ == "__main__":
    architecture()
    scope()
    promotion()
    data_path()
