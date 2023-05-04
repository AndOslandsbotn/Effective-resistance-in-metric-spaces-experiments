import matplotlib
#matplotlib.use('TkAgg')
import matplotlib.pyplot as plt

from dumbbell_experiment.generate_dumbbell_data import dumbbell_special_points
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
    
def load_data(filename):
    path = os.path.join('Data', filename + '.npz')
    npzfile = np.load(path)
    return npzfile['dumbbell']

if __name__ == '__main__':

    dsphere = 3
    dplane = 1
    filename = f'dumbbell_Dsphere{dsphere}_Dplane{dplane}'
    lvls = [5, 6, 7, 8, 9, 10, 11, 12]

    special_points = dumbbell_special_points(dsphere)
    dumbbell_data = load_data(filename=filename)

    dumbbell = np.concatenate((special_points, dumbbell_data), axis=0)
    centers_dict, indices_dict, densities_dict, init_radius = build_epsilon_covers(dumbbell)

    for lvl in lvls:
        print("lvl", lvl)
        dumbbell = np.array(centers_dict[lvl])
        indcies = np.array(indices_dict[lvl])
        densities = np.array(densities_dict[lvl])
        save_to_file(dumbbell, indcies, densities, filename=f'dumbbell_Dsphere{dsphere}_Dplane{dplane}_lvl{lvl}')






