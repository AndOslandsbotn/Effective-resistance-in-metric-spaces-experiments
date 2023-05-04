import os
import numpy as np
from definitions import ROOT_DIR
from pathlib import Path

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from definitions import CONFIG_MATPLOTSTYLE_PATH
plt.style.use(CONFIG_MATPLOTSTYLE_PATH)

from utilities.plotstyle_maps import get_color_map_selection, get_color_maps_numbered, get_dash_map_numbered, get_names_map_numbered, get_marker_map_numbered

class VisualizeNonUniform1DExp():
    def __init__(self, tag):
        self.tag = tag
        self.data_folder = os.path.join(ROOT_DIR, 'non-uniform1D_experiment', 'Results')
        self.folder_name = os.path.join('Figures')
        Path(self.folder_name).mkdir(parents=True, exist_ok=True)

        self.er = None
        self.ers = None
        self.num_samples_grid = None
        self.init_radius = 2

        self.color_maps_selection = get_color_map_selection()
        self.assigned_color_maps = get_color_maps_numbered()
        self.dash_map_models = get_dash_map_numbered()
        self.marker_map_models = get_marker_map_numbered()
        self.names_map = get_names_map_numbered()

    def load_data(self):
        self.levels = np.loadtxt(os.path.join(self.data_folder, f'levels.txt'), delimiter=',')
        self.epsilon_grid = self.init_radius/2**(self.levels)

        self.er = np.loadtxt(os.path.join(self.data_folder, f'er_{self.tag}.txt'), delimiter=',')
        self.ers = np.loadtxt(os.path.join(self.data_folder, f'ers_{self.tag}.txt'), delimiter=',')

        self.num_samples_grid = np.loadtxt(os.path.join(self.data_folder, f'num_samples_grid_{self.tag}.txt'), delimiter=',')

        self.d = np.loadtxt(os.path.join(self.data_folder, f'node_degrees_{self.tag}.txt'), delimiter=',')
        self.ds = np.loadtxt(os.path.join(self.data_folder, f'node_degrees_set_{self.tag}.txt'), delimiter=',')

    def calc_limits(self):
        self.limit_d = 1 / self.d[0, :] + 1 / self.d[1:, :]
        self.limit_ds = 1 / self.ds[0, :] + 1 / self.ds[1:, :]

    def calc_rel_dev(self):
        self.rel_dev_er = abs(self.er - self.limit_d) / self.er
        self.rel_dev_ers = abs(self.ers - self.limit_ds) / self.ers

    def calc_ratios(self):
        self.ratio_er = self.er / self.er[-1, :]
        self.ratio_ers = self.ers / self.ers[-1, :]

        self.ratio_lim_d = self.limit_d / self.limit_d[-1]
        self.ratio_lim_ds = self.limit_ds / self.limit_ds[-1]

    def calc_quantities(self):
        self.calc_limits()
        self.calc_rel_dev()
        self.calc_ratios()

    def plot_effres(self):
        plt.figure()

        if tag == 'no_epscov':
            grid = self.num_samples_grid
        else:
            grid = self.epsilon_grid

        for i in range(0, len(self.er)):
            string = f'{1}{i+2}'

            plt.plot(grid, self.ers[i, :],
                    color=self.assigned_color_maps[f'rs{1}{i+2}'],
                    marker=self.marker_map_models[f'rs{1}{i+2}'],
                    dashes=self.dash_map_models[f'rs{1}{i+2}'],
                    label=r'$R^s_{%s}$' % string)

        for i in range(0, len(self.ers)):
            plt.plot([min(self.num_samples_grid), max(self.num_samples_grid)],
                     [self.ers[i, -1], self.ers[i, -1]], dashes =(4,2),
                     linewidth=2, alpha=0.2, color=self.color_maps_selection['color_darkgray'])


        plt.legend(bbox_to_anchor=(0.83, 0.5), ncol=1)
        #plt.yscale('log')
        if tag != 'no_epscov':
            plt.yscale('log')
            plt.xlim([max(self.epsilon_grid), min(self.epsilon_grid)])
            plt.xscale('log', basex=2)
            plt.xlabel(r'$\varepsilon$ (in epsilon-cover)')
        else:
            plt.ylim([0.6*10**2, 10**4])
            plt.yscale('log')
            plt.xlabel('Number of samples')
        plt.ylabel('Effective resistance')
        plt.tight_layout()

        filename = 'effres'
        plt.savefig(os.path.join(self.folder_name, filename + f'_{self.tag}' + '.pdf'), format='pdf')
        plt.savefig(os.path.join(self.folder_name, filename + f'_{self.tag}' + '.eps'), format='eps')

    def plot_ratios(self):
        # Standard er

        if tag == 'no_epscov':
            grid = self.num_samples_grid
        else:
            grid = self.epsilon_grid

        plt.figure()
        for i in range(0, len(self.ratio_ers)):
            string = f'{1}{i+2}'
            plt.plot(grid,  self.ratio_ers[i, :],
                    color=self.assigned_color_maps[f'rs{1}{i+2}'],
                    marker=self.marker_map_models[f'rs{1}{i+2}'],
                    dashes=self.dash_map_models[f'rs{1}{i+2}'],
                    label=r'$R^s_{%s}/R^s_{15}$' % string)

        plt.legend(bbox_to_anchor=(0.77, 0.5), ncol=1)
        if tag != 'no_epscov':
            plt.xlim([max(self.epsilon_grid), min(self.epsilon_grid)])
            plt.xscale('log', basex=2)
            plt.xlabel(r'$\varepsilon$ (in epsilon-cover)')
        else:
            plt.xlabel('Number of samples')
        plt.ylabel('Relative distance')
        plt.tight_layout()
        plt.ylim([0, 1.05])

        filename = 'ratio_er'
        plt.savefig(os.path.join(self.folder_name, filename + f'_{self.tag}' + '.pdf'), format='pdf')
        plt.savefig(os.path.join(self.folder_name, filename + f'_{self.tag}' + '.eps'), format='eps')


if __name__ == '__main__':
    #tag = 'uniform_scaling'
    tag = 'density_scaling'
    #tag ='no_epscov'

    visualizeNonUni1DExp = VisualizeNonUniform1DExp(tag)
    visualizeNonUni1DExp.load_data()
    visualizeNonUni1DExp.calc_quantities()
    visualizeNonUni1DExp.plot_effres()
    visualizeNonUni1DExp.plot_ratios()
    plt.show()