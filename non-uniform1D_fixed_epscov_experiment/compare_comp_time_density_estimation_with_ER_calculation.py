import numpy as np
import os

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from definitions import CONFIG_MATPLOTSTYLE_PATH
plt.style.use(CONFIG_MATPLOTSTYLE_PATH)


if __name__ == '__main__':
    lvl_of_interest = 7
    data = np.load(os.path.join('Results', 'time_logg_density_estimation.npz'))
    time_logg = data['time_logg']
    lvls = data['lvls']
    idx = np.where(lvls==lvl_of_interest)[0]
    num_samples = data['num_samples']
    time_logg_lvl_of_interest = time_logg[idx[0],:]

    plt.figure()
    plt.plot(num_samples, time_logg[idx[0],:])
    #plt.yscale('log')
    plt.show()