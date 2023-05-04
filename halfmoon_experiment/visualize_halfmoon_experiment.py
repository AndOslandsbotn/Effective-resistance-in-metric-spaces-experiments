import os
import numpy as np
from definitions import ROOT_DIR
from pathlib import Path

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from definitions import CONFIG_MATPLOTSTYLE_PATH
plt.style.use(CONFIG_MATPLOTSTYLE_PATH)

from utilities.plotstyle_maps import get_assigned_color_maps, get_dash_map_models, get_marker_map_models, get_names_map, get_color_map_selection

class VisualizeHalfMoonExp():
    def __init__(self):
        self.er = None
        self.ers = None
        self.num_samples_grid = None
        self.factor = None

        self.assigned_color_maps = get_assigned_color_maps()
        self.dash_map_models = get_dash_map_models()
        self.marker_map_models = get_marker_map_models()
        self.names_map = get_names_map()

    def load_data(self, factor):
        self.factor = factor
        folder = os.path.join(ROOT_DIR,'halfmoon_experiment', 'Results')

        self.er = np.loadtxt(os.path.join(folder, f'er_factor{factor}_scaling.txt'), delimiter=',')
        self.ers = np.loadtxt(os.path.join(folder, f'ers_factor{factor}_scaling.txt'), delimiter=',')

        self.num_samples_grid = np.loadtxt(os.path.join(folder, f'num_samples_grid_factor{factor}_scaling.txt'), delimiter=',')

        self.d = np.loadtxt(os.path.join(folder, f'node_degrees_factor{factor}_scaling.txt'), delimiter=',')
        self.ds = np.loadtxt(os.path.join(folder, f'node_degrees_set_factor{factor}_scaling.txt'), delimiter=',')

    def calc_limits(self):
        self.limit_d = 1/self.d[0, :] + 1/self.d[1:, :]
        self.limit_ds = 1/self.ds[0, :] + 1/self.ds[1:, :]

    def calc_rel_dev(self):
        self.rel_dev_er = abs(self.er - self.limit_d)/self.er
        self.rel_dev_ers = abs(self.ers - self.limit_ds)/self.ers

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
        folder_name = 'Figures'
        Path(folder_name).mkdir(parents=True, exist_ok=True)


        plt.figure()
        plt.plot(self.num_samples_grid, self.er[0, :],
                 color=self.assigned_color_maps['rij'],
                 marker=self.marker_map_models['rij'],
                 label=self.names_map['rij'])
        plt.plot(self.num_samples_grid, self.limit_d[0, :],
                 color=self.assigned_color_maps['rij'],
                 dashes=self.dash_map_models['rij'],
                 label=self.names_map['lim_rij'])

        plt.plot(self.num_samples_grid, self.er[1, :],
                 color=self.assigned_color_maps['rik'],
                 marker=self.marker_map_models['rik'],
                 label=self.names_map['rik'])
        plt.plot(self.num_samples_grid, self.limit_d[1, :],
                 color=self.assigned_color_maps['rik'],
                 dashes=self.dash_map_models['rik'],
                 label=self.names_map['lim_rik'])

        plt.plot(self.num_samples_grid, self.ers[0, :],
                 color=self.assigned_color_maps['rsij'],
                 marker=self.marker_map_models['rsij'],
                 label=self.names_map['rsij'])
        plt.plot(self.num_samples_grid, self.limit_ds[0, :],
                 color=self.assigned_color_maps['rsij'],
                 dashes=self.dash_map_models['rsij'],
                 label=self.names_map['lim_rsij'])

        plt.plot(self.num_samples_grid, self.ers[1, :],
                 color=self.assigned_color_maps['rsik'],
                 marker=self.marker_map_models['rsik'],
                 label=self.names_map['rsik'])
        plt.plot(self.num_samples_grid, self.limit_ds[1, :],
                 color=self.assigned_color_maps['rsik'],
                 dashes=self.dash_map_models['rsik'],
                 label=self.names_map['lim_rsik'])

        #plt.legend(bbox_to_anchor=(0.6, 0.5), ncol=2) # 3d scaling
        plt.legend(bbox_to_anchor=(0.65, 0.65), ncol=2) # 3d no_scaling
        plt.yscale('log')
        plt.xlabel('Number of samples')
        plt.ylabel('Effective resistance')
        plt.tight_layout()

        filename = 'halfmoon_effres'
        plt.savefig(os.path.join(folder_name, filename + f'_factor{self.factor}'+ '.pdf'), format='pdf')
        plt.savefig(os.path.join(folder_name, filename + f'_factor{self.factor}'+ '.eps'), format='eps')


    def plot_ratios(self):

        folder_name = 'Figures'
        Path(folder_name).mkdir(parents=True, exist_ok=True)

        # Standard er
        plt.figure()
        plt.plot(self.num_samples_grid, self.ratio_er[0, :],
                 color=self.assigned_color_maps['rij'],
                 marker=self.marker_map_models['rij'],
                 label=self.names_map['ratio_r_ij_ip'])
        #plt.plot(self.num_samples_grid, self.ratio_lim_d[0, :],
        #         color=self.assigned_color_maps['rij'],
        #         dashes=self.dash_map_models['rij'],
        #         label=self.names_map['ratio_r_lim_ij_ip'])

        plt.plot(self.num_samples_grid, self.ratio_er[1, :],
                 color=self.assigned_color_maps['rik'],
                 marker=self.marker_map_models['rik'],
                 label=self.names_map['ratio_r_ik_ip'])
        #plt.plot(self.num_samples_grid, self.ratio_lim_d[1, :],
        #         color=self.assigned_color_maps['rik'],
        #         dashes=self.dash_map_models['rik'],
        #         label=self.names_map['ratio_r_lim_ik_ip'])

        plt.plot([self.num_samples_grid[0], self.num_samples_grid[-1]], [0.5, 0.5],
                 dashes=self.dash_map_models['refline1'],
                 color=self.assigned_color_maps['refline1'],
                 label=r'$d(x_i, x_j)/d(x_i, x_p)$')
        plt.plot([self.num_samples_grid[0], self.num_samples_grid[-1]], [0.25, 0.25],
                 dashes=self.dash_map_models['refline2'],
                 color=self.assigned_color_maps['refline2'],
                 label=r'$d(x_i, x_k)/d(x_i, x_p)$')
        plt.legend(bbox_to_anchor=(0.8, 0.5))
        plt.xlabel('Number of samples')
        plt.ylabel('Effective resistance ratio')
        plt.tight_layout()

        filename = 'ratio_er'
        plt.savefig(os.path.join(folder_name, filename + f'_factor{self.factor}'+ '.pdf'), format='pdf')
        plt.savefig(os.path.join(folder_name, filename + f'_factor{self.factor}'+ '.eps'), format='eps')


        # Between sets
        plt.figure()
        plt.plot(self.num_samples_grid, self.ratio_ers[0, :],
                 color=self.assigned_color_maps['rsij'],
                 marker=self.marker_map_models['rsij'],
                 label=self.names_map['ratio_rs_ij_ip'])
        #plt.plot(self.num_samples_grid, self.ratio_lim_ds[0, :],
        #         color=self.assigned_color_maps['rsij'],
        #         dashes=self.dash_map_models['rsij'],
        #         label=self.names_map['ratio_rs_lim_ij_ip'])

        plt.plot(self.num_samples_grid, self.ratio_ers[1, :],
                 color=self.assigned_color_maps['rsik'],
                 marker=self.marker_map_models['rsik'],
                 label=self.names_map['ratio_rs_ik_ip'])
        #plt.plot(self.num_samples_grid, self.ratio_lim_ds[1, :],
        #         color=self.assigned_color_maps['rsik'],
        #         dashes=self.dash_map_models['rsik'],
        #         label=self.names_map['ratio_rs_lim_ik_ip'])

        plt.plot([self.num_samples_grid[0], self.num_samples_grid[-1]], [0.5, 0.5],
                 dashes=self.dash_map_models['refline1'],
                 color=self.assigned_color_maps['refline1'],
                 label=r'$d(x_i, x_j)/d(x_i, x_p)$')
        plt.plot([self.num_samples_grid[0], self.num_samples_grid[-1]], [0.25, 0.25],
                 dashes=self.dash_map_models['refline2'],
                 color=self.assigned_color_maps['refline2'],
                 label=r'$d(x_i, x_k)/d(x_i, x_p)$')
        ##plt.legend(bbox_to_anchor=(0.8, 0.5))
        plt.legend(bbox_to_anchor=(0.65, 0.5))
        plt.xlabel('Number of samples')
        plt.ylabel('Relative distance')
        plt.tight_layout()

        filename = 'ratio_ers'
        plt.savefig(os.path.join(folder_name, filename + f'_factor{self.factor}'+ '.pdf'), format='pdf')
        plt.savefig(os.path.join(folder_name, filename + f'_factor{self.factor}'+ '.eps'), format='eps')


    def plot_rel_dev(self):
        folder_name = 'Figures'
        Path(folder_name).mkdir(parents=True, exist_ok=True)

        plt.figure()
        plt.plot(self.num_samples_grid, self.rel_dev_er[0, :],
                 label=self.names_map['rel_dev_rij'],
                 color=self.assigned_color_maps['rij'],
                 marker=self.marker_map_models['rij'],
                 dashes=self.dash_map_models['rij'])
        plt.plot(self.num_samples_grid, self.rel_dev_er[1, :],
                 label=self.names_map['rel_dev_rik'],
                 color=self.assigned_color_maps['rik'],
                 marker=self.marker_map_models['rik'],
                 dashes=self.dash_map_models['rik'])
        plt.plot(self.num_samples_grid, self.rel_dev_er[2, :],
                 label=self.names_map['rel_dev_rip'],
                 color=self.assigned_color_maps['rip'],
                 marker=self.marker_map_models['rip'],
                 dashes=self.dash_map_models['rip'])

        plt.plot(self.num_samples_grid, self.rel_dev_ers[0, :],
                 label=self.names_map['rel_dev_rsij'],
                 color=self.assigned_color_maps['rsij'],
                 marker=self.marker_map_models['rsij'],
                 dashes=self.dash_map_models['rsij'])
        plt.plot(self.num_samples_grid, self.rel_dev_ers[1, :],
                 label=self.names_map['rel_dev_rsik'],
                 color=self.assigned_color_maps['rsik'],
                 marker=self.marker_map_models['rsik'],
                 dashes=self.dash_map_models['rsik'])
        plt.plot(self.num_samples_grid, self.rel_dev_ers[2, :],
                 label=self.names_map['rel_dev_rsip'],
                 color=self.assigned_color_maps['rsip'],
                 marker=self.marker_map_models['rsip'],
                 dashes=self.dash_map_models['rsip'])
        plt.yscale('log')
        plt.xlabel('Number of samples')
        plt.ylabel('Relative deviation')
        plt.legend(bbox_to_anchor=(0.7, 0.4))
        plt.tight_layout()

        filename = 'rel_dev'
        plt.savefig(os.path.join(folder_name, filename + f'_factor{self.factor}'+ '.pdf'), format='pdf')
        plt.savefig(os.path.join(folder_name, filename + f'_factor{self.factor}'+ '.eps'), format='eps')


if __name__ == '__main__':
    factor = 2

    visualizeHalfMoonExp = VisualizeHalfMoonExp()
    visualizeHalfMoonExp.load_data(factor)
    visualizeHalfMoonExp.calc_quantities()
    visualizeHalfMoonExp.plot_effres()
    visualizeHalfMoonExp.plot_ratios()
    visualizeHalfMoonExp.plot_rel_dev()
    plt.show()