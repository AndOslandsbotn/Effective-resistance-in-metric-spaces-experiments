import numpy as np
import os
from scipy import io as scipy_io

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from definitions import CONFIG_MATPLOTSTYLE_PATH
plt.style.use(CONFIG_MATPLOTSTYLE_PATH)

from utilities.plotstyle_maps import get_assigned_color_maps, get_dash_map_models, \
    get_marker_map_models, get_names_map, get_color_map_selection


def load_data(data_folder, filename):
    return scipy_io.loadmat(os.path.join(data_folder, filename))

if __name__ == '__main__':
    radius = 0.08
    lvl = 4
    data_folder = 'Data'
    filename = f'swissRoll2D_lvl{lvl}.mat'
    swissroll = load_data(data_folder, filename)
    centers = swissroll['centers']

    plt.figure()
    plt.scatter(centers[:, 0], centers[:, 1])
    plt.show()