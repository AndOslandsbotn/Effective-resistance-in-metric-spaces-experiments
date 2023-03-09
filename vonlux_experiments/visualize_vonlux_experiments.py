import os
from definitions import ROOT_DIR
import numpy as np
from pathlib import Path

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from definitions import CONFIG_MATPLOTSTYLE_PATH
plt.style.use(CONFIG_MATPLOTSTYLE_PATH)

from utilities.plotstyle_maps import get_color_map_selection, get_dash_map_models

class VisualizeVonLuxExp():
    def __init__(self, data_set_name):
        self.data_set_name = data_set_name
        self.data_folder_normal = os.path.join(ROOT_DIR, 'vonlux_experiments','Results', data_set_name, 'loopSamples', 'normal')
        self.data_folder_region = os.path.join(ROOT_DIR, 'vonlux_experiments','Results', data_set_name, 'loopSamples', 'region')

        self.figures_folder_name = 'Figures'
        Path(self.figures_folder_name).mkdir(parents=True, exist_ok=True)

        self.knn_reldec_nosc = None
        self.radial_reldec_nosc = None
        self.gauss_reldec_nosc = None

        self.color_map_selection = get_color_map_selection()
        self.dash_map_models = get_dash_map_models()

        self.xlabel_text = 'Number of samples'
        if data_set_name == 'Uniform':
            self.info = f'Uniform data, dim = 3, k= n/10'
        if self. data_set_name == 'Usps':
            self.info = f'USPS data set'

        self.colors = {}
        self.colors['radial'] = self.color_map_selection['color_darkgray']
        self.colors['gaussian'] = self.color_map_selection['color_darkblue']
        self.colors['knn'] =  self.color_map_selection['color_red']


        self.dashes = {}
        self.dashes['radial'] = self.dash_map_models['rik']
        self.dashes['gaussian'] = self.dash_map_models['rsij']
        self.dashes['knn'] = self.dash_map_models['refline1']

        self.markers = {}
        self.markers['radial'] = 'o'
        self.markers['gaussian'] = 'x'
        self.markers['knn'] = 'v'
        return

    def load_data(self, use_region):
        if use_region:
            folder = self.data_folder_region
        else:
            folder = self.data_folder_normal
        path = os.path.join(ROOT_DIR, folder, 'knn_reldev_nosc.txt')
        self.knn_reldec_nosc = np.loadtxt(path, delimiter=',')

        path = os.path.join(ROOT_DIR, folder, 'radial_reldev_nosc.txt')
        self.radial_reldec_nosc = np.loadtxt(path, delimiter=',')

        path = os.path.join(ROOT_DIR, folder, 'gauss_reldev_nosc.txt')
        self.gauss_reldec_nosc = np.loadtxt(path, delimiter=',')

    def plot(self, use_region):

        fig = plt.figure()
        if use_region:
            text = self.info + f', Region source/sink'
        else:
            text = self.info + f', Normal source/sink'
        plt.title(text)

        plt.plot(self.knn_reldec_nosc[0, :], self.knn_reldec_nosc[1, :],
                 color=self.colors['knn'], marker=self.markers['knn'], label=r'k-nn')
        plt.plot(self.knn_reldec_nosc[0, :], self.knn_reldec_nosc[2, :],
                 color=self.colors['knn'], marker=self.markers['knn'], dashes = self.dashes['knn'])

        plt.plot(self.radial_reldec_nosc[0, :], self.radial_reldec_nosc[1, :],
                 color=self.colors['radial'], marker=self.markers['radial'], label=r'Radial')
        plt.plot(self.radial_reldec_nosc[0, :], self.radial_reldec_nosc[2, :],
                 color=self.colors['radial'], marker=self.markers['radial'], dashes = self.dashes['radial'])

        plt.plot(self.radial_reldec_nosc[0, :], self.gauss_reldec_nosc[1, :],
                 color=self.colors['gaussian'], marker=self.markers['gaussian'], label=r'Gaussian')
        plt.plot(self.radial_reldec_nosc[0, :], self.gauss_reldec_nosc[2, :],
                 color=self.colors['gaussian'], marker=self.markers['gaussian'], dashes = self.dashes['gaussian'])
        plt.xlabel(self.xlabel_text)
        plt.legend()
        if not use_region:
            plt.yscale('log')
        plt.ylabel(r'relative deviation')
        plt.tight_layout()
        plt.savefig(os.path.join(self.figures_folder_name, f'{self.data_set_name}_vonlux_region_{use_region}.pdf'))


if __name__ == '__main__':
    data_set_name = 'Uniform'
    #data_set_name = 'Usps'
    visualizeVonLuxExp = VisualizeVonLuxExp(data_set_name)

    visualizeVonLuxExp.load_data(use_region=False)
    visualizeVonLuxExp.plot(use_region=False)

    visualizeVonLuxExp.load_data(use_region=True)
    visualizeVonLuxExp.plot(use_region=True)
    plt.show()