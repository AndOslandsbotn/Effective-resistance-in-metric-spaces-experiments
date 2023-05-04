import numpy as np
import os
from pathlib import Path
from scipy import io as sci_io

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from definitions import CONFIG_MATPLOTSTYLE_PATH
plt.style.use(CONFIG_MATPLOTSTYLE_PATH)

from utilities.generate_toy_datasets import sample_data_uniform_ball, generate_plane, embedding

def get_union(list1, list2):
    """Get union of two lists"""
    return list(set(list1 + list2))

def generate_dumbbell(nsphere, dsphere, nplane, dplane):
    sphere_left = sample_data_uniform_ball(nsphere, dsphere)
    sphere1_right = sample_data_uniform_ball(nsphere, dsphere)
    sphere1_right[:, 0] = sphere1_right[:, 0] + 3
    plane = generate_plane(nplane, dplane) + 1
    plane = embedding(plane, dsphere)

    return np.concatenate((sphere_left, plane, sphere1_right), axis=0)

def save_data_matlab(dumbbell, x_i, x_j, x_k, filename):
    results = {}
    results['x_i'] = x_i
    results['x_j'] = x_j
    results['x_k'] = x_k
    results['dumbbell'] = dumbbell
    path = os.path.join('Data', filename + '.mat')
    Path(os.path.join('Data')).mkdir(parents=True, exist_ok=True)
    sci_io.savemat(path, results)

def save_data(dumbbell, filename):
    path = os.path.join('Data', filename + '.npz')
    Path(os.path.join('Data')).mkdir(parents=True, exist_ok=True)
    np.savez(path, dumbbell=dumbbell)

def dumbbell_special_points(dsphere):
    x_i = np.array([[0, 0, 0]])
    x_j = np.array([[-0.3, -0.3, -0.3]])
    dist_ij = np.linalg.norm(x_i-x_j)
    #x_k = np.zeros((1, dsphere))
    x_k = np.array([[3, 0, 0]])
    dist_ik = np.linalg.norm(x_i - x_k)
    print("dist_ij: ", dist_ij)
    print("dist_ik: ", dist_ik)
    print('ratio dist_ij/dist_ik: ', dist_ij/dist_ik)
    return np.concatenate((x_i, x_j, x_k))

if __name__ == '__main__':
    nsphere = 1000000
    dsphere = 3
    nplane = 100000
    dplane = 1
    dumbbell = generate_dumbbell(nsphere, dsphere, nplane, dplane)

    #special points
    x_i, x_j, x_k = dumbbell_special_points(dsphere)
    save_data_matlab(dumbbell, x_i, x_j, x_k, filename=f'dumbbell_Dsphere{dsphere}_Dplane{dplane}')
    save_data(dumbbell, filename=f'dumbbell_Dsphere{dsphere}_Dplane{dplane}')

    #fig = plt.figure()
    #ax = plt.axes(projection='3d')
    #ax.scatter(dumbbell[:, 0], dumbbell[:, 1], dumbbell[:, 2])
    #ax.scatter(x_i[0], x_i[1], x_i[2], marker='s', s = 100)
    #ax.scatter(x_j[0], x_j[1], x_j[2], marker='o', s = 100)
    #ax.scatter(x_k[0], x_k[1], x_k[2], marker='v', s = 100)
    #plt.show()