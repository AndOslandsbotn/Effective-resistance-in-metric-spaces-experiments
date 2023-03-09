import matplotlib
#matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from utilities.kernels import select_kernel
from utilities.cover_tree import build_epsilon_covers
import scipy
import os

from utilities.generate_toy_datasets import unit_square_domain, swiss_roll_domain
import numpy as np

def picewise_distance(data, start_point_idx, end_point_idx):
    distance = 0
    for idx in range(start_point_idx, end_point_idx):
        distance += np.linalg.norm(data[idx] - data[idx+1])
    return distance

def save_to_file(centers, indices, densities, filename):
    results = {}
    results['centers'] = list(centers)
    results['indices'] = list(indices)
    results['densities'] = list(densities)
    path = os.path.join('Data', filename+'.mat')
    scipy.io.savemat(path, results)

if __name__ == '__main__':
    special_points = np.array([[0.2, 0.5], [0.6, 0.5], [0.8, 0.5]])
    omega = 12
    N = 300000
    eps = 10**(-4)
    bw = 0.2
    dim = 3
    if dim == 2:
        lvls = [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
    elif dim == 3:
        lvls = [3, 4, 5, 6, 7, 8]
    print("N ", N)

    X = unit_square_domain(N, eps)
    swissRoll, xcoord = swiss_roll_domain(X, omega)
    if dim == 2:
        swissRoll = swissRoll[:, [0, 2]]
    idx = np.argsort(xcoord)
    swissRoll = swissRoll[idx]
    xcoord = xcoord[idx]

    swissRoll_special_points, xcoord_special_points = swiss_roll_domain(special_points, omega)
    if dim == 2:
        swissRoll_special_points = swissRoll_special_points[:, [0, 2]]
    swissRoll = np.concatenate((swissRoll_special_points, swissRoll), axis=0)

    idx_point_0 = 0  # np.where(idx == 0)[0][0]
    idx_point_1 = 1  # np.where(idx == 1)[0][0]
    idx_point_2 = 2  # np.where(idx == 2)[0][0]

    centers_dict, indices_dict, densities_dict = build_epsilon_covers(swissRoll)

    for lvl in lvls:
        print("lvl", lvl)
        swissRoll = np.array(centers_dict[lvl])
        indcies = np.array(indices_dict[lvl])
        densities = np.array(densities_dict[lvl])
        save_to_file(swissRoll, indcies, densities, filename=f'swissRoll{dim}D_lvl{lvl}')






