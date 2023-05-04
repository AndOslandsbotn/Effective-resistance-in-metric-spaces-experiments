import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from definitions import CONFIG_MATPLOTSTYLE_PATH
plt.style.use(CONFIG_MATPLOTSTYLE_PATH)

from utilities.plotstyle_maps import get_color_map_selection
from scipy import io
import os
import numpy as np

from scipy.integrate import quad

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
    norm_const = quad(distribution_shape, 0, 1)[0]

    point1 = np.array([0.1])
    point2 = np.array([0.2])
    point3 = np.array([0.5])
    point4 = np.array([0.8])
    point5 = np.array([0.9])
    points = np.concatenate((point1, point2, point3, point4, point5))

    x = np.linspace(0, 1, 10000)
    y = normalized_dist(x)

    lvl = 8
    color_maps = get_color_map_selection()
    data = io.loadmat(os.path.join('Data', f'nonuniform1D_lvl{lvl}.mat'))
    centers = data['centers'].flatten()
    densities = data['densities'].flatten()

    bin_width = (max(centers)-min(centers))/len(centers)


    fig, ax = plt.subplots(figsize=(10, 3))
    #ax.bar(centers, densities/bin_width, width=bin_width, zorder=1)
    ax.plot(x, y, color=color_maps['color_darkgray'], zorder=10)
    ax.fill_between(x, y, 0, color=color_maps['color_darkgray'], alpha=.1, zorder=10)
    for i, point in enumerate(points):
        ax.plot(point, 0, marker='v', color=color_maps['color_darkblue'])
        ax.annotate(f'({i+1})', (point, 0.1), color=color_maps['color_darkblue'], weight='bold',
                    size=10)

    ax.set_yticks([])
    ax.set_xticks([0, 0.5, 1])
    ax.set_xticklabels([0, 0.5, 1])
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.set_xlabel('x')
    ax.set_ylabel('Density')
    fig.savefig(os.path.join('Figures/data_distribution_nonuni1D.pdf'), format='pdf', transparent=True)
    fig.savefig(os.path.join('Figures/data_distribution_nonuni1D.eps'), format='eps', transparent=True)
    plt.show()

