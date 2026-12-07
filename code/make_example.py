"""Draw the worked example (I, then J, then T) as docs/figures/example_solution.svg.
Board read from the TTPC screenshots: 4 rows x 10 columns, '#' = filled.
Each step lists the cells (row, col) the new piece occupies BEFORE line clears."""
import os

START = ["####....##", "####...###", "####..####", "####...###"]
COLORS = {"I": "#4dd0e1", "J": "#1e5bd8", "T": "#8e24aa"}
# (piece, rows still on the board, cells the piece fills)
STEPS = [("I", [0, 1, 2, 3], [(0, 4), (0, 5), (0, 6), (0, 7)]),   # flat on the top row, clears it
         ("J", [1, 2, 3],    [(3, 4), (3, 5), (3, 6), (2, 4)]),   # bottom gap + one block up on the left
         ("T", [1, 2],       [(1, 4), (1, 5), (1, 6), (2, 5)])]   # pointing down into the last gap
S, GAP, PAD = 22, 30, 16
W = 4 * (10 * S) + 3 * GAP + 2 * PAD
H = 4 * S + 70
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
       f'aria-label="Four boards: the starting stack, then I placed flat on the top row, J placed in the bottom gap, and T pointing down into the last gap, which clears the board.">',
       f'<rect width="{W}" height="{H}" fill="#14213d" rx="10"/>']

state = [list(r) for r in START]
panels = [("Start", [list(r) for r in START], None)]
for piece, rows, cells in STEPS:
    cur = [state[r][:] for r in rows]
    idx = {r: i for i, r in enumerate(rows)}
    placed = [(idx[r], c) for r, c in cells]
    panels.append((f"Place {piece}", cur, (piece, placed)))
    new = [row[:] for row in cur]
    for i, c in placed:
        new[i][c] = "#"
    state_rows = {r: row for r, row in zip(rows, new)}
    state = [state_rows.get(r, ["#"] * 10) for r in range(4)]

for p, (title, rows, placed) in enumerate(panels):
    x0 = PAD + p * (10 * S + GAP)
    y0 = 40
    out.append(f'<text x="{x0}" y="26" fill="#fff" font-family="system-ui,sans-serif" font-size="15" font-weight="700">{title}</text>')
    off = 4 - len(rows)  # draw short boards at the bottom
    for i, row in enumerate(rows):
        for c, ch in enumerate(row):
            fill = "#8d93a7" if ch == "#" else "#0d1117"
            if placed and (i, c) in placed[1]:
                fill = COLORS[placed[0]]
            out.append(f'<rect x="{x0 + c*S}" y="{y0 + (i+off)*S}" width="{S-1}" height="{S-1}" fill="{fill}" stroke="#2b3550"/>')
out.append(f'<text x="{PAD}" y="{H-12}" fill="#d6dcf0" font-family="system-ui,sans-serif" font-size="13">Each placement fills a row; after the T the board is empty (a Perfect Clear).</text></svg>')

os.makedirs("docs/figures", exist_ok=True)
open("docs/figures/example_solution.svg", "w").write("\n".join(out))
print("wrote docs/figures/example_solution.svg")