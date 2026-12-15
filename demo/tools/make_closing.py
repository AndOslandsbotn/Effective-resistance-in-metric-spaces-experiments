"""Make the data of the demo's second tab, clamp-closing.js: the scanned clamp while its jaws close.

    python make_closing.py path/to/051_large_clamp/google_16k/nontextured.ply [eps]

The scan (YCB Object and Model Set, object 051, CC BY 4.0) is of the closed clamp. Here it is cut into its two halves, which
are rigid and turn around the pivot. The faces where the jaws meet are hidden in the scan, so two flat ones are added.

For every opening it stores three distances between the jaw tips: straight, the shortest path along the edges of the graph, and
the effective resistance between two regions with the Voronoi-mass measure. Needs numpy and scipy.
"""
import base64, json, sys
from pathlib import Path
import numpy as np
from scipy.sparse import diags
from scipy.sparse.csgraph import dijkstra
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
from make_data import nets, on_surface, read_mesh

HERE = Path(__file__).resolve().parent.parent
RHO, RADIUS = 0.6, 0.5                  # cm: the longest edge, and the radius of the regions at the jaw tips
PIVOT = np.array([1.15, -0.70])
FACE_X, FACE_Y, FACE_Z = (7.6, 9.3), -0.66, (0.15, 2.75)
ARM = np.mean(FACE_X) - PIVOT[0]        # from the pivot to the middle of the faces, where the opening is measured
OPENINGS = np.r_[np.arange(6, 0.95, -0.25), 0.9, 0.8, 0.75, 0.7, np.arange(0.68, 0.495, -0.01), 0.4, 0.3, 0.2, 0.1, 0]


def pose(points, side, opening):
    """side: 1 and -1 for the two rigid halves, and between them in the hinge."""
    angle = side * np.arcsin(opening / 2 / ARM)
    x, y = (points[:, :2] - PIVOT).T
    c, s = np.cos(angle), np.sin(angle)
    return np.c_[PIVOT[0] + c * x - s * y, PIVOT[1] + s * x + c * y, points[:, 2]]


def three_distances(points, side, mass, tips, opening):
    now = pose(points, side, opening)
    ends = pose(tips, np.array([1.0, -1.0]), opening)
    tree = cKDTree(now)
    length = tree.sparse_distance_matrix(tree, RHO, output_type="coo_matrix").tocsr()
    length.setdiag(0)
    length.eliminate_zeros()
    edges = length.copy()
    edges.data[:] = 1
    weights = (diags(mass) @ edges @ diags(mass)).tocsr()
    a, b = (np.array(tree.query_ball_point(p, RADIUS)) for p in ends)
    laplacian = (diags(np.asarray(weights.sum(1)).ravel()) - weights).tocsr()
    volt = np.zeros(len(now))
    volt[a] = 1
    free = np.ones(len(now), bool)
    free[a] = free[b] = False
    volt[free] = splu(laplacian[free][:, free].tocsc()).solve(-np.asarray(laplacian[free][:, a].sum(1)).ravel())
    i, j = (tree.query(p)[1] for p in ends)
    far, via = dijkstra(length, indices=i, return_predecessors=True)
    route = [int(j)]
    while route[-1] != i:
        route.append(int(via[route[-1]]))
    return np.linalg.norm(ends[0] - ends[1]), far[j], 1 / float(volt @ (laplacian @ volt)), route


def text(a, kind):
    return base64.b64encode(np.asarray(a, kind).tobytes()).decode()


if __name__ == "__main__":
    eps = float(sys.argv[2]) if len(sys.argv) > 2 else 0.22
    rng = np.random.default_rng(0)
    corners, faces = read_mesh(sys.argv[1])
    turn = np.radians(82)               # lying, with the jaws to the right
    corners = corners @ np.array([[np.cos(turn), np.sin(turn), 0], [-np.sin(turn), np.cos(turn), 0], [0, 0, 1]])
    many = 400_000
    cloud = on_surface(corners, faces, many, rng)
    a, b, c = (corners[faces[:, i]] for i in range(3))
    area = np.linalg.norm(np.cross(b - a, c - a), axis=1).sum() / 2
    extra = int(many / area * np.ptp(FACE_X) * np.ptp(FACE_Z))
    for above in (1e-6, -1e-6):
        cloud = np.r_[cloud, np.c_[rng.uniform(*FACE_X, extra), np.full(extra, FACE_Y + above), rng.uniform(*FACE_Z, extra)]]
    side = np.where(cloud[:, 0] > 4, np.sign(cloud[:, 1] - FACE_Y), np.clip((cloud[:, 1] - PIVOT[1]) / 0.8, -1, 1))

    # A cover of each half, so that no cell holds points of both jaws
    upper = side >= 0
    parts = [nets(cloud[half], (eps,), np.random.default_rng(1))[0] for half in (upper, ~upper)]
    centres = np.r_[parts[0], parts[1]]
    of_upper = np.arange(len(centres)) < len(parts[0])
    low, step = centres.min(0), float(np.ptp(centres, axis=0).max() / 65535)
    raw = np.round((centres - low) / step).astype(np.uint16)
    centres = low + step * raw
    apart = lambda p, up: np.c_[p[:, :2], p[:, 2] + np.where(up, 0, 100)]
    cell = cKDTree(apart(centres, of_upper)).query(apart(cloud, upper))[1]
    share = np.bincount(cell, minlength=len(centres))
    assert 0 < share.min() and share.max() < 65536
    own = np.where(centres[:, 0] > 4, np.where(of_upper, 1.0, -1.0), np.clip((centres[:, 1] - PIVOT[1]) / 0.8, -1, 1))
    side8 = np.round(own * 127).astype(np.int8)
    own = side8 / 127
    mass = share / share.sum()
    tree = cKDTree(cloud)
    tips = np.array([cloud[tree.query([9.05, FACE_Y + s * 0.45, 1.5])[1]] for s in (1, -1)]).round(3)

    rows = [three_distances(centres, own, mass, tips, g) for g in OPENINGS]
    straight, path, resistance = (np.array([r[k] for r in rows]) for k in range(3))
    print(f"eps {eps}, {len(centres)} centers\nopening  straight   path   resistance")
    for g, *r in zip(OPENINGS, straight, path, resistance / resistance[0]):
        print(f"{g:7.2f}  {r[0]:8.2f}  {r[1]:5.2f}  {r[2]:8.3f}")
    if len(sys.argv) <= 2:
        data = dict(rho=RHO, radius=RADIUS, eps=eps, arm=float(ARM), pivot=PIVOT.tolist(), low=low.tolist(), step=step,
                    tips=tips.tolist(), points=text(raw, "<u2"), share=text(share, "<u2"), side=text(side8, "i1"),
                    openings=OPENINGS.round(3).tolist(), straight=straight.round(4).tolist(), path=path.round(4).tolist(),
                    resistance=[float(f"{v:.8g}") for v in resistance], routes=[r[3] for r in rows],
                    credit="YCB Object and Model Set, 051 large clamp, CC BY 4.0")
        file = HERE / "clamp-closing.js"
        file.write_text("// Made by tools/make_closing.py\nself.ER_CLOSING = " + json.dumps(data, separators=(",", ":")) + ";\n")
        print(file.name, f"{file.stat().st_size / 1e3:.0f} kB")
