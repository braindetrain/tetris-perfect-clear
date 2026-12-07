import os
import pandas as pd
from flask import Flask, render_template, request

# Serve the Week 13 figures from docs/ so there is one source of truth
app = Flask(__name__, static_folder="../docs", static_url_path="/docs",
            template_folder="../templates")

PIECES = list("IJLOSTZ")

# Load the dataset once. A lookup dict maps a 4-piece sequence to its success label.
df = pd.read_csv("data/tetris_perfect_clear_sequences.csv")
LOOKUP = {(r.piece_1, r.piece_2, r.piece_3, r.piece_4): int(r.success) for r in df.itertuples()}


def shade(rate):
    """Map a success rate (40-100%) to a red-to-green background colour."""
    if pd.isna(rate):
        return "#eeeeee"
    t = max(0.0, min(1.0, (rate - 40) / 60))
    return f"hsl({int(t * 120)}, 65%, 80%)"


def position_rows():
    """One row per piece with its success rate in each of the 4 positions."""
    t = pd.read_csv("docs/tables/success_by_piece_and_position.csv")
    rows = []
    for p in PIECES:
        cells = []
        for pos in ["piece_1", "piece_2", "piece_3", "piece_4"]:
            rate = float(t[(t.piece == p) & (t.position == pos)].success_rate_pct.iloc[0])
            cells.append({"rate": rate, "color": shade(rate)})
        rows.append({"piece": p, "cells": cells})
    return rows


def pair_rows():
    """Grid of success rates for each (piece_1, piece_2) pair."""
    t = pd.read_csv("docs/tables/success_rate_piece1_piece2.csv", index_col=0)
    rows = []
    for p in PIECES:
        cells = []
        for q in PIECES:
            rate = t.loc[p, q]
            cells.append({"rate": None if pd.isna(rate) else float(rate), "color": shade(rate)})
        rows.append({"piece": p, "cells": cells})
    return rows


@app.route("/")
def index():
    # Sequence checker: read the four chosen pieces from the query string
    chosen = [request.args.get(f"p{i}", "") for i in range(1, 5)]
    result, error = None, None
    if all(chosen):
        if len(set(chosen)) < 4:
            error = "Pick four different pieces (each piece can only appear once)."
        else:
            result = {"seq": chosen, "success": LOOKUP[tuple(chosen)]}

    m = pd.read_csv("docs/tables/model_metrics.csv").set_index("metric")["value"].to_dict()
    return render_template(
        "index.html",
        pieces=PIECES, chosen=chosen, result=result, error=error,
        total=len(df), wins=int(df.success.sum()),
        position_rows=position_rows(), pair_rows=pair_rows(), m=m,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 80)))