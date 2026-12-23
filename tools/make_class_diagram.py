"""Draw images/class_diagram.png with Matplotlib only (no Graphviz needed).

For maintainers only: students do not need to run this. The picture is
committed; run this again only when the classes change.

Run from the repository root:

    python3 tools/make_class_diagram.py
"""

import os

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

REPOSITORY_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_PATH = os.path.join(REPOSITORY_ROOT, "images", "class_diagram.png")

INSTRUMENT_COLOUR = "#dbe9f6"
CURVE_COLOUR = "#e3f2d9"
LINE_COLOUR = "#333333"
USES_COLOUR = "#8a4b08"

# name: (x centre, y centre, fill colour)
BOXES = {
    "CashFlows": (3.0, 5.0, INSTRUMENT_COLOUR),
    "BankBill": (0.9, 3.0, INSTRUMENT_COLOUR),
    "Bond": (3.0, 3.0, INSTRUMENT_COLOUR),
    "Portfolio": (5.1, 3.0, INSTRUMENT_COLOUR),
    "ZeroCurve": (9.0, 5.0, CURVE_COLOUR),
    "YieldCurve": (9.0, 3.0, CURVE_COLOUR),
}
# A second, smaller line of text under the class name
SECOND_LINES = {"BankBill": "(class Bank_bill)"}
BOX_WIDTH = 1.7
BOX_HEIGHT = 0.8
# (child, parent): the arrow points from the child to the parent
INHERITS = [
    ("BankBill", "CashFlows"),
    ("Bond", "CashFlows"),
    ("Portfolio", "CashFlows"),
    ("YieldCurve", "ZeroCurve"),
]


def edge_point(name, side):
    """Return the middle of one side of a box."""
    x, y, colour = BOXES[name]
    points = {
        "top": (x, y + BOX_HEIGHT / 2),
        "bottom": (x, y - BOX_HEIGHT / 2),
        "left": (x - BOX_WIDTH / 2, y),
        "right": (x + BOX_WIDTH / 2, y),
    }
    return points[side]


def main():
    figure, axes = plt.subplots(figsize=(11, 5.2))

    for name, (x, y, colour) in BOXES.items():
        axes.add_patch(FancyBboxPatch(
            (x - BOX_WIDTH / 2, y - BOX_HEIGHT / 2), BOX_WIDTH, BOX_HEIGHT,
            boxstyle="round,pad=0.03", facecolor=colour, edgecolor=LINE_COLOUR,
        ))
        if name in SECOND_LINES:
            axes.text(x, y + 0.13, name, ha="center", va="center", fontsize=12,
                      family="monospace")
            axes.text(x, y - 0.2, SECOND_LINES[name], ha="center", va="center", fontsize=8,
                      family="monospace")
        else:
            axes.text(x, y, name, ha="center", va="center", fontsize=12, family="monospace")

    # Solid arrows: inheritance, from child to parent
    for child, parent in INHERITS:
        axes.add_patch(FancyArrowPatch(
            edge_point(child, "top"), edge_point(parent, "bottom"),
            arrowstyle="-|>", mutation_scale=18, color=LINE_COLOUR, linewidth=1.5,
        ))

    # Dashed arrows: one class uses objects of another
    dashed = dict(arrowstyle="-|>", mutation_scale=16, color=USES_COLOUR, linewidth=1.3,
                  linestyle="--")
    # A Portfolio contains bills and bonds
    axes.add_patch(FancyArrowPatch((5.1, 2.6), (0.9, 2.6), connectionstyle="arc3,rad=-0.25",
                                   **dashed))
    axes.add_patch(FancyArrowPatch((4.7, 2.6), (3.0, 2.6), connectionstyle="arc3,rad=-0.35",
                                   **dashed))
    axes.text(3.0, 1.55, "contains (has a list of)", ha="center", color=USES_COLOUR, fontsize=10)
    # A YieldCurve is built from a Portfolio
    axes.add_patch(FancyArrowPatch(edge_point("YieldCurve", "left"),
                                   edge_point("Portfolio", "right"), **dashed))
    axes.text(7.05, 3.12, "is built from", ha="center", color=USES_COLOUR, fontsize=10)
    # A ZeroCurve values any CashFlows
    axes.add_patch(FancyArrowPatch(edge_point("ZeroCurve", "left"),
                                   edge_point("CashFlows", "right"), **dashed))
    axes.text(6.0, 5.12, "values (npv, pv)", ha="center", color=USES_COLOUR, fontsize=10)

    axes.text(3.0, 6.0, "instrument_classes.py", ha="center", fontsize=11, style="italic")
    axes.text(9.0, 6.0, "curve_classes_and_functions.py", ha="center", fontsize=11,
              style="italic")
    key = (
        "solid arrow: \"is a\" (inherits from; the child points to the parent)\n"
        "dashed arrow: \"uses\" (holds or takes objects of the other class)"
    )
    axes.text(0.1, 0.75, key, fontsize=9.5, va="center")
    axes.set_xlim(-0.2, 10.4)
    axes.set_ylim(0.3, 6.4)
    axes.axis("off")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    figure.savefig(OUTPUT_PATH, dpi=150, bbox_inches="tight", facecolor="white")
    print("wrote", OUTPUT_PATH)


if __name__ == "__main__":
    main()
