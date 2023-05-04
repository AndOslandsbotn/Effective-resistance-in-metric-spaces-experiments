import scipy.io
import os
import numpy as np

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from definitions import CONFIG_MATPLOTSTYLE_PATH
plt.style.use(CONFIG_MATPLOTSTYLE_PATH)

from utilities.plotstyle_maps import get_color_map_selection
from scipy.integrate import quad
from scipy.spatial.distance import cdist

def distribution_shape(x):
    mu1 = 0.1
    mu2 = 0.3
    mu3 = 0.9
    sigma1 = 0.1
    sigma2 = 0.4
    sigma3 = 0.1

    return (0.3*np.exp(-(x - mu1)**2 / (2*sigma1**2)) / np.sqrt(2.0 * np.pi*sigma1**2)\
           + 0.4*np.exp(-(x - mu2) ** 2 / (2 * sigma2 ** 2)) / np.sqrt(2.0 * np.pi * sigma2 ** 2)\
           + 0.3*np.exp(-(x-mu3)**2 / (2*sigma3**2)) / np.sqrt(2.0 * np.pi*sigma3**2))

def normalized_dist(x):
    norm_const = quad(distribution_shape, 0, 1)[0]
    return distribution_shape(x)/norm_const

if __name__ == '__main__':
    lvl = 6
    color_maps = get_color_map_selection()
    num_samples = [1000, 5000, 40000]
    density_list = []
    center_list = []

    x = np.linspace(0, 1, 10000)
    y = normalized_dist(x)

    colors = [color_maps['color_darkblue'], color_maps['color_pink'], color_maps['color_darkgreen']]

    for n in num_samples:
        data = scipy.io.loadmat(os.path.join('Data', 'nonuniform1D_lvl' + f'{lvl}' + '_n' + f'{n}'))
        densities = data['densities']
        centers = data['centers']
        density_list.append(densities.flatten(),)
        center_list.append(centers.flatten())

    fig, ax = plt.subplots(figsize=(10, 3))
    for i in range(0, len(num_samples)):
        centers = center_list[i]
        bin_width = (max(centers) - min(centers)) / len(centers)

        densities = density_list[i]
        indices = np.where(densities == 0)[0]
        densities[indices] = 1/len(centers)

        ax.bar(centers, densities / bin_width, width=bin_width, label=f'{num_samples[i]}', color=colors[i], zorder=1)
        ax.plot(x, y, color=color_maps['color_darkgray'], zorder=10)
    ax.set_yticks([])
    ax.set_xticks([0, 0.5, 1])
    ax.set_xticklabels([0, 0.5, 1])
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.set_xlabel('x')
    ax.set_ylabel('Density')
    plt.legend()
    fig.savefig(os.path.join('Figures/data_density_estimate_nonuni1D.pdf'), format='pdf', transparent=True)
    fig.savefig(os.path.join('Figures/data_density_estimate_nonuni1D.eps'), format='eps', transparent=True)
    plt.show()