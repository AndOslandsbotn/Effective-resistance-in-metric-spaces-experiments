"""Make the demo's data files, half-moon.js and clamp.js.

    python make_data.py path/to/051_large_clamp/google_16k/nontextured.ply

Half moon: the paper's recipe, 300,000 points on the moon and 200,000 spread evenly behind it.
Clamp: 400,000 points spread evenly over a real 3D scan, object 051 (large clamp) of the
YCB Object and Model Set, CC BY 4.0, https://www.ycbbenchmarks.com/

Both are covered by nested nets of cells. Each cell stores its share of the points.
`along` is the true distance along the shape from the first place to each of the others,
for comparison; the demo does not show it.
Needs numpy and scipy.
"""
import base64, json, sys
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree

HERE = Path(__file__).resolve().parent.parent


def half_moon(rng, moon=300_000, background=200_000, radius=0.3, noise=0.01):
    angle = rng.uniform(-np.pi / 9, np.pi * 10 / 9, moon)
    points = np.c_[radius * np.cos(angle) + 0.5, radius * np.sin(angle) + 0.5]
    return np.r_[points + rng.normal(0, noise, points.shape), rng.random((background, 2))]


def read_mesh(path):
    lines = Path(path).read_text().split("\n")
    end = lines.index("end_header")
    count = {l.split()[1]: int(l.split()[2]) for l in lines[:end] if l.startswith("element")}
    corners = np.array([l.split()[:3] for l in lines[end + 1:end + 1 + count["vertex"]]], float)
    faces = np.array([l.split() for l in lines[end + 1 + count["vertex"]:][:count["face"]]], int)
    assert (faces[:, 0] == 3).all(), "expected triangles"
    return corners * 100, faces[:, 1:]          # centimetres


def on_surface(corners, faces, n, rng):
    a, b, c = (corners[faces[:, i]] for i in range(3))
    area = np.linalg.norm(np.cross(b - a, c - a), axis=1)
    pick = rng.choice(len(faces), n, p=area / area.sum())
    u, v = rng.random((2, n))
    flip = u + v > 1
    u[flip], v[flip] = 1 - u[flip], 1 - v[flip]
    return a[pick] + u[:, None] * (b - a)[pick] + v[:, None] * (c - a)[pick]


def along_moon(places, centre=(0.5, 0.5), radius=0.3):
    """Length of the arc in the middle of the moon, which passes through the three places."""
    out = np.array(places) - centre
    assert np.allclose(np.hypot(*out.T), radius)
    angle = np.arctan2(out[:, 1], out[:, 0])
    return (radius * np.abs(angle[1:] - angle[0])).tolist()


def along_mesh(corners, faces, places, parts=4):
    """Shortest path over the triangles, through corners and through points that divide every side in `parts`."""
    corners, same = np.unique(corners, axis=0, return_inverse=True)     # the seams of the texture repeat corners
    faces = same.ravel()[faces]
    sides, side = np.unique(np.sort(faces[:, [[0, 1], [1, 2], [2, 0]]].reshape(-1, 2), axis=1), axis=0, return_inverse=True)
    t = np.arange(1, parts)[None, :, None] / parts
    extra = corners[sides[:, 0], None] * (1 - t) + corners[sides[:, 1], None] * t
    points = np.r_[corners, extra.reshape(-1, 3)]
    ids = len(corners) + (parts - 1) * side.reshape(-1, 3, 1) + np.arange(parts - 1)
    ids = np.c_[faces, ids.reshape(len(faces), -1)]                     # all points on the rim of each triangle
    a, b = np.nonzero(~np.eye(ids.shape[1], dtype=bool))
    pairs = np.unique(np.c_[ids[:, a].ravel(), ids[:, b].ravel()], axis=0).T
    length = np.linalg.norm(points[pairs[0]] - points[pairs[1]], axis=1)
    at = cKDTree(points).query(places)[1]
    return dijkstra(coo_matrix((length, pairs), (len(points),) * 2).tocsr(), indices=at[0])[at[1:]].tolist()


def nets(points, sizes, rng):
    """Nested eps-covers: no two centres closer than eps, every point within eps of one."""
    tree, order, centres, levels = cKDTree(points), rng.permutation(len(points)), [], []
    for eps in sizes:
        free = np.ones(len(points), bool)
        for near in tree.query_ball_point(points[centres], eps) if centres else []:
            free[near] = False
        for i in order:
            if free[i]:
                centres.append(i)
                free[tree.query_ball_point(points[i], eps)] = False
        levels.append((eps, len(centres)))
    return points[centres], levels


def text(a):
    return base64.b64encode(np.asarray(a, "<u2").tobytes()).decode()


def save(name, points, sizes, rng, **extra):
    centres, levels = nets(points, sizes, rng)
    low = points.min(0)
    step = float(np.ptp(points, axis=0).max() / 65535)
    raw = np.round((centres - low) / step).astype(np.uint16)
    stored = low + step * raw
    out = []
    for eps, n in levels:
        share = np.bincount(cKDTree(stored[:n]).query(points)[1], minlength=n)
        assert 0 < share.min() and share.max() < 65536
        out.append(dict(eps=eps, share=text(share)))
    data = dict(dims=points.shape[1], **extra, low=low.tolist(), step=step, points=text(raw), levels=out)
    body = json.dumps(data, separators=(",", ":"))
    file = HERE / f"{name}.js"
    file.write_text(f"// Made by tools/make_data.py\n(self.ER_DATA = self.ER_DATA || {{}})['{name}'] = {body};\n")
    print(file.name, f"{file.stat().st_size / 1e3:.0f} kB, cells:", [n for _, n in levels])


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    places = [[0.2, 0.5], [0.5, 0.8], [0.8, 0.5]]
    save("half-moon", half_moon(rng), (0.045, 0.032, 0.023, 0.016, 0.012), rng,
         rho=0.1, radius=0.05, places=places, along=along_moon(places))
    mesh = read_mesh(sys.argv[1])
    scan = on_surface(*mesh, 400_000, rng)
    places = scan[cKDTree(scan).query([[-6.6, 5.4, 2.8], [-3.6, -4.0, 1.6], [4.0, 7.2, 1.8]])[1]]
    save("clamp", scan, (0.6, 0.45, 0.33, 0.25, 0.19), rng,
         rho=1.0, radius=0.9, places=places.round(3).tolist(), along=along_mesh(*mesh, places),
         credit="YCB Object and Model Set, 051 large clamp, CC BY 4.0")
