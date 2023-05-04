import os
import numpy as np
from definitions import ROOT_DIR
from pathlib import Path

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from definitions import CONFIG_MATPLOTSTYLE_PATH
plt.style.use(CONFIG_MATPLOTSTYLE_PATH)

from utilities.plotstyle_maps import get_color_maps_numbered, get_dash_map_numbered, get_names_map_numbered, get_marker_map_numbered

class VisualizeSwissRollExp():
    def __init__(self, dim, tag):
        self.dim = dim
        self.tag = tag
        self.folder_name = os.path.join('Figures', f'dim{dim}')
        Path(self.folder_name).mkdir(parents=True, exist_ok=True)

        self.er = None
        self.ers = None
        self.num_samples_grid = None

        self.assigned_color_maps = get_color_maps_numbered()
        self.dash_map_models = get_dash_map_numbered()
        self.marker_map_models = get_marker_map_numbered()
        self.names_map = get_names_map_numbered()

    def load_data(self):
        folder = os.path.join(ROOT_DIR, 'swissroll_experiment', 'Results', f'dim{self.dim}')

        self.er = np.loadtxt(os.path.join(folder, f'er_{self.tag}.txt'), delimiter=',')
        self.ers = np.loadtxt(os.path.join(folder, f'ers_{self.tag}.txt'), delimiter=',')

        self.num_samples_grid = np.loadtxt(os.path.join(folder, f'num_samples_grid_{self.tag}.txt'), delimiter=',')

        self.d = np.loadtxt(os.path.join(folder, f'node_degrees_{self.tag}.txt'), delimiter=',')
        self.ds = np.loadtxt(os.path.join(folder, f'node_degrees_set_{self.tag}.txt'), delimiter=',')

    def plot_effres(self):
        plt.figure()

        for i in range(0, len(self.ers)):
            plt.plot(self.num_samples_grid, self.ers[i, :]/10**5,
                    color=self.assigned_color_maps[f'rs{1}{i+2}'],
                    marker=self.marker_map_models[f'rs{1}{i+2}'],
                    dashes=self.dash_map_models[f'rs{1}{i+2}'],
                    label=self.names_map[f'rs{1}{i+2}'])

        #plt.legend(bbox_to_anchor=(0.6, 0.5), ncol=2) # 3d scaling
        plt.legend(bbox_to_anchor=(0.9, 0.35), ncol=1) # 3d no_scaling
        #plt.yscale('log')
        plt.xlabel('Number of samples')
        plt.ylabel('Effective resistance')
        plt.tight_layout()

        filename = 'effres'
        plt.savefig(os.path.join(self.folder_name, filename + f'_{self.tag}' + '.pdf'), format='pdf')
        plt.savefig(os.path.join(self.folder_name, filename + f'_{self.tag}' + '.eps'), format='eps')

        # Standard effective resistance
        plt.figure()
        for i in range(0, len(self.er)):
            plt.plot(self.num_samples_grid, self.er[i, :],
                    color=self.assigned_color_maps[f'rs{1}{i+2}'],
                    marker=self.marker_map_models[f'rs{1}{i+2}'],
                    dashes=self.dash_map_models[f'rs{1}{i+2}'],
                    label=self.names_map[f'r{1}{i+2}'])

        #plt.legend(bbox_to_anchor=(0.6, 0.5), ncol=2) # 3d scaling
        plt.legend(bbox_to_anchor=(0.9, 0.35), ncol=1) # 3d no_scaling
        plt.yscale('log')
        plt.xlabel('Number of samples')
        plt.ylabel('Effective resistance')
        plt.tight_layout()

        filename = 'effres_standard'
        plt.savefig(os.path.join(self.folder_name, filename + f'_{self.tag}' + '.pdf'), format='pdf')
        plt.savefig(os.path.join(self.folder_name, filename + f'_{self.tag}' + '.eps'), format='eps')



if __name__ == '__main__':
    #tag = 'no_scaling'
    tag = 'scaling'
    dim = 3

    visualizeSwissRollExp = VisualizeSwissRollExp(dim, tag)
    visualizeSwissRollExp.load_data()
    visualizeSwissRollExp.plot_effres()
    plt.show()