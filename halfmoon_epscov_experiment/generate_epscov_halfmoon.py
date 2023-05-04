from utilities.cover_tree import build_epsilon_covers
from scipy import io
import os

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from definitions import CONFIG_MATPLOTSTYLE_PATH
plt.style.use(CONFIG_MATPLOTSTYLE_PATH)

from scipy import io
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
    io.savemat(path, results)

if __name__ == '__main__':
    omega = 12
    eps = 10**(-4)
    bw = 0.01
    lvls = [4, 5, 6, 7, 8, 9, 10, 11, 12]

    path = os.path.join('Data', 'halfmoon_data_factor2.mat')
    data = io.loadmat(path)

    points = np.zeros(4)
    xi = data['x_i']
    xj = data['x_j']
    xk = data['x_k']
    xp = data['x_p']
    background = data['background']
    halfmoon = data['halfmoon']

    x = np.concatenate((xi, xj, xk, xp, halfmoon, background))

    special_indices = np.array([0, 1, 2, 3, 4])
    centers_dict, indices_dict, densities_dict, init_radius = build_epsilon_covers(x, special_indices)

    for lvl in lvls:
        print("lvl", lvl)
        centers = np.array(centers_dict[lvl])
        indcies = np.array(indices_dict[lvl])
        densities = np.array(densities_dict[lvl])
        save_to_file(centers, indcies, densities, filename=f'halfmoon_lvl{lvl}')

    centers = np.array(centers_dict[6])
    plt.figure()
    plt.scatter(centers[:, 0], centers[:, 1])
    plt.show()





