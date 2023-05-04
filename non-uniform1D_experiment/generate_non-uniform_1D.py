import numpy as np

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from definitions import CONFIG_MATPLOTSTYLE_PATH
plt.style.use(CONFIG_MATPLOTSTYLE_PATH)

import os
import scipy
from scipy import io

def data_distribution(n):
    mu1 = 0.1
    mu2 = 0.3
    mu3 = 0.9
    sigma1 = 0.1
    sigma2 = 0.4
    sigma3 = 0.1
    f = np.concatenate((np.random.normal(loc=mu1, scale=sigma1, size=int(0.5*n)),
                           np.random.normal(loc=mu2, scale=sigma2, size= int(0.05*n)),
                           np.random.normal(loc=mu3, scale=sigma3, size=int(0.45*n))))
    return f[(f >= 0) & (f <= 1)]

def distribution_shape(x):
    mu1 = 0.1
    mu2 = 0.3
    mu3 = 0.9
    sigma1 = 0.1
    sigma2 = 0.6
    sigma3 = 0.1

    return 0.5*np.exp(-(x - mu1)**2 / (2*sigma1**2)) / np.sqrt(2.0 * np.pi**sigma1**2)\
           + 0.05*np.exp(-(x - mu2) ** 2 / (2 * sigma2 ** 2)) / np.sqrt(2.0 * np.pi ** sigma2 ** 2)\
           + 0.45*np.exp(-(x-mu3)**2 / (2*sigma3**2)) / np.sqrt(2.0 * np.pi**sigma3**2)


if __name__ == '__main__':
    n = 10**5
    x = data_distribution(n)
    np.random.shuffle(x)

    point1 = np.array([0.1])
    point2 = np.array([0.2])
    point3 = np.array([0.5])
    point4 = np.array([0.8])
    point5 = np.array([0.9])
    points = np.concatenate((point1, point2, point3, point4, point5))
    x = np.concatenate((points, x))

    filename = 'nonuniform1D'
    path = os.path.join('Data', filename+'.mat')
    results = {}
    results['data'] = x
    io.savemat(path, results)

    path = os.path.join('Data', filename)
    np.save(path, x)

    plt.figure()
    plt.hist(x, bins=100)
    plt.show()


