"""Calculate the demo's resistances independently of the browser code, and write expected.js.

Open test.html to compare. Here the links come from a k-d tree and the equations are solved
directly (sparse LU), while the browser uses boxes and conjugate gradients. Needs numpy and scipy.
"""
import base64, json, re
from pathlib import Path
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree

HERE = Path(__file__).resolve().parent.parent


def numbers(text):
    return np.frombuffer(base64.b64decode(text), "<u2").astype(float)


def resistance(W, source, sink):
    L = (diags(np.asarray(W.sum(1)).ravel()) - W).tocsr()
    v = np.zeros(L.shape[0])
    v[source] = 1
    free = np.ones(len(v), bool)
    free[source] = free[sink] = False
    into = -np.asarray(L[free][:, source].sum(1)).ravel()
    v[free] = splu(L[free][:, free].tocsc()).solve(into)
    return 1 / float(v @ (L @ v))


# Two other placements for each example, as a visitor may choose them: on and beside the moon, and on the clamp's surface.
MOVED = {
    "half-moon": [[[0.5, 0.8], [0.22, 0.35], [0.79, 0.6]],
                  [[0.15, 0.15], [0.5, 0.5], [0.85, 0.75]]],
    "clamp": [[[-0.355, -8.646, 1.355], [-3.652, 1.55, 2.057], [3.27, 5.077, 2.887]],
              [[3.733, 6.897, 0.67], [2.902, -3.094, 2.589], [-5.411, 4.093, 1.283]]],
}


def all_nets(name, data, points, places):
    nets = []
    for level in data["levels"]:
        share = numbers(level["share"])
        tree, M = cKDTree(points[:len(share)]), diags(share / share.sum())
        A = tree.sparse_distance_matrix(tree, data["rho"], output_type="coo_matrix").tocsr()
        A.setdiag(0)
        A.eliminate_zeros()
        A.data[:] = 1
        single = [[tree.query(p)[1]] for p in places]
        regions = [tree.query_ball_point(p, data["radius"]) or s for p, s in zip(places, single)]
        values = [[resistance(W, sets[0], s) for s in sets[1:]]
                  for sets, W in ((single, A), (single, M @ A @ M), (regions, A), (regions, M @ A @ M))]
        degree = [A[s[0]].nnz for s in single]
        ends = [1 / degree[0] + 1 / other for other in degree[1:]]
        nets.append(dict(n=len(share), links=A.nnz // 2, values=values, ends=ends))
        print(name, len(share), " | ".join(f"{b:.4g} {c:.4g} C/B {c / b:.2f}" for b, c in values), flush=True)
    return nets


expected, moved = {}, {}
for name in ("half-moon", "clamp"):
    data = json.loads(re.search(r"= (\{\"dims.*\});", (HERE / f"{name}.js").read_text()).group(1))
    points = np.array(data["low"]) + data["step"] * numbers(data["points"]).reshape(-1, data["dims"])
    expected[name] = all_nets(name, data, points, data["places"])
    moved[name] = [dict(places=places, nets=all_nets(name, data, points, places)) for places in MOVED[name]]
(HERE / "expected.js").write_text("// Made by tools/make_expected.py\nself.ER_EXPECTED = " + json.dumps(expected)
                                  + ";\nself.ER_MOVED = " + json.dumps(moved) + ";\n")
