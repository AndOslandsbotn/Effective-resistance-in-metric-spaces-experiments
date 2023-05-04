from utilities.cover_tree import build_covertree

from scipy.spatial.distance import cdist
from scipy import io
import os
from time import perf_counter

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from definitions import CONFIG_MATPLOTSTYLE_PATH
plt.style.use(CONFIG_MATPLOTSTYLE_PATH)

import numpy as np


def save_to_file(centers, indices, densities, n, time_density_estimation, filename):
    results = {}
    results['centers'] = list(centers)
    results['indices'] = list(indices)
    results['densities'] = list(densities)
    results['num_samples_estimate_density'] = n
    results['time_density_estimation'] = time_density_estimation
    path = os.path.join('Data', filename+'.mat')
    io.savemat(path, results)


def data_distribution(n):
    mu1 = 0.1
    mu2 = 0.3
    mu3 = 0.9
    sigma1 = 0.1
    sigma2 = 0.4
    sigma3 = 0.1

    f = np.concatenate((np.random.normal(loc=mu1, scale=sigma1, size=int(0.3*n)),
                           np.random.normal(loc=mu2, scale=sigma2, size= int(0.4*n)),
                           np.random.normal(loc=mu3, scale=sigma3, size=int(0.3*n))))
    return f[(f >= 0) & (f <= 1)]

def estimate_densities(centers, samples):
    distances = cdist(samples, centers)
    idx_nn_center = np.argmin(distances, axis=1)
    center_indices = np.arange(0, len(centers))
    densities = np.array([np.count_nonzero(idx_nn_center == idx) for idx in center_indices])
    idx_zeros = np.where(densities==0)
    densities[idx_zeros] = 1
    densities = densities/len(samples)
    return densities

if __name__ == '__main__':
    n = 100000
    distribution = data_distribution(n)
    lvls = [6, 7, 8, 9, 10]
    num_samples = [1000, 5000, 10000, 20000, 40000, 60000, 80000]
    path = os.path.join('Data', 'nonuniform1D.npy')
    x = np.load(path)
    x = x.reshape(-1, 1)

    special_indices = np.array([0, 1, 2, 3, 4])
    covertree = build_covertree(x, special_indices)

    special_points = x[special_indices]
    time_logg = np.zeros((len(lvls), len(num_samples)))
    for i, n in enumerate(num_samples):
        indices = np.random.choice(np.arange(1, len(distribution)), size=n)
        data_for_density_estimation = distribution[indices].reshape(-1, 1)
        data_for_density_estimation = np.concatenate((special_points, data_for_density_estimation))

        centers_dict = covertree.get_centers()
        indices_dict = covertree.get_indices()

        for j, lvl in enumerate(lvls):
            print("lvl", lvl)
            centers = np.array(centers_dict[lvl])
            indcies = np.array(indices_dict[lvl])

            start_time = perf_counter()
            densities = estimate_densities(centers, data_for_density_estimation)
            time_density_estimation = perf_counter() - start_time

            save_to_file(centers, indcies, densities, n, time_density_estimation, filename=f'nonuniform1D_lvl{lvl}_n{n}')
            time_logg[j, i] = time_density_estimation
            print("time_density_estimation ", time_density_estimation)

        path = os.path.join('Results/', 'time_logg_density_estimation')
        np.savez(path, time_logg=time_logg, lvls=lvls, num_samples=num_samples)