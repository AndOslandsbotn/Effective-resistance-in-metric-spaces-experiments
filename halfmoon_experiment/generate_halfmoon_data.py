import numpy as np
import os
import scipy
from scipy import io as sci_io
from pathlib import Path

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from definitions import CONFIG_MATPLOTSTYLE_PATH
plt.style.use(CONFIG_MATPLOTSTYLE_PATH)

from utilities.plotstyle_maps import get_assigned_color_maps, get_dash_map_models, get_marker_map_models, get_color_map_selection

def generate_reference_curve(angle, radius):
    n = 1000
    angle = (np.pi/180)*angle
    angle = np.linspace(0, angle, n)
    curve = np.zeros((n, 2))
    curve[:, 0] = (radius * np.cos(angle)) + 0.5
    curve[:, 1] = (radius * np.sin(angle)) + 0.5
    return curve

def generate_halfmoon_density(n, radius, factor):
    theta = (np.pi/180)*20
    angle = np.random.uniform(-theta, np.pi+theta, size=n)
    if factor == 1:
        factor = 1.5
    sigma = 10**(-factor)

    halfmoon = np.zeros((n, 2))
    halfmoon[:, 0] = (radius * np.cos(angle)) + 0.5
    halfmoon[:, 1] = (radius * np.sin(angle)) + 0.5

    noise = np.random.normal(0, sigma, size=halfmoon.shape)
    halfmoon += noise
    return halfmoon

def generate_background_density(n):
    return np.random.uniform(low=0, high=1, size=(n, 2))

def save_to_file(x_i, x_j, x_k, x_p, halfmoon, background, factor, filename):
    results = {}
    results['x_i'] = list(x_i)
    results['x_j'] = list(x_j)
    results['x_k'] = list(x_k)
    results['x_p'] = list(x_p)
    results['halfmoon'] = list(halfmoon)
    results['background'] = list(background)
    path = os.path.join('Data', filename+ f'_factor{factor}' + '.mat')
    Path(os.path.join('Data')).mkdir(parents=True, exist_ok=True)

    sci_io.savemat(path, results)

def plot_dataset(halfmoon, refcurve, x_i, x_j, x_k, x_p, factor, filename):
    dash_map_models = get_dash_map_models()
    assigned_color_maps = get_assigned_color_maps()
    marker_map_models = get_marker_map_models()
    color_map_selection = get_color_map_selection()

    n = 2000
    fig, ax = plt.subplots()
    ax.scatter(background[:n, 0], background[:n, 1],
                marker='.',
                s=20, color = assigned_color_maps['refline2'])
    ax.scatter(halfmoon[:n, 0], halfmoon[:n, 1],
                marker='.',
                s=20, color = color_map_selection['color_pink'])

    ax.plot(refcurve[:, 0], refcurve[:, 1],
             color=assigned_color_maps['refline1'],
             dashes=dash_map_models['refline1'])

    ax.scatter(x_i[:, 0], x_i[:, 1], marker='x', s=100, color = color_map_selection['color_darkblue'])
    ax.scatter(x_j[:, 0], x_j[:, 1], marker='x', s=100, color = color_map_selection['color_darkblue'])
    ax.scatter(x_k[:, 0], x_k[:, 1], marker='x', s=100, color = color_map_selection['color_darkblue'])
    ax.scatter(x_p[:, 0], x_p[:, 1], marker='x', s=100, color = color_map_selection['color_darkblue'])
    ax.annotate('(i)', (x_i[:, 0]-0.1, x_i[:, 1]), color = color_map_selection['color_darkblue'], weight='bold', size=16)
    ax.annotate('(j)', (x_j[:, 0]-0.05, x_j[:, 1]+0.05), color = color_map_selection['color_darkblue'], weight='bold', size=16)
    ax.annotate('(k)', (x_k[:, 0], x_k[:, 1]+0.05), color = color_map_selection['color_darkblue'], weight='bold', size=16)
    ax.annotate('(p)', (x_p[:, 0]+0.05, x_p[:, 1]), color = color_map_selection['color_darkblue'], weight='bold', size=16)

    plt.xlabel('x-axis')
    plt.ylabel('y-axis')

    folder_name = 'Figures'
    Path(folder_name).mkdir(parents=True, exist_ok=True)

    plt.savefig(os.path.join(folder_name, filename + f'_factor{factor}' + '.pdf'), format='pdf')
    plt.savefig(os.path.join(folder_name, filename + f'_factor{factor}' + '.eps'), format='eps')

if __name__ == '__main__':
    filename = 'halfmoon_data'

    n_halfmoon = 30000
    n_background = 20000
    radius = 0.3
    factor = 2

    x_i = np.array([[0.5-radius, 0.5]])

    angle = (np.pi/180)*135
    x = (radius * np.cos(angle)) + 0.5
    y = (radius * np.sin(angle)) + 0.5
    x_j = np.array([[x, y]])

    x_k = np.array([[0.5, 0.5+radius]])
    x_p = np.array([[0.5+radius, 0.5]])

    dist_ij = np.linalg.norm(x_i-x_j)
    dist_ik = np.linalg.norm(x_i-x_k)
    dist_ip = np.linalg.norm(x_i-x_p)

    print("Ratio ij/ip", dist_ij/dist_ip)
    print("Ratio ik/ip", dist_ik/dist_ip)

    halfmoon = generate_halfmoon_density(n_halfmoon, radius, factor)
    background = generate_background_density(n_background)
    #save_to_file(x_i, x_j, x_k, x_p, halfmoon, background, factor, filename)

    # plot data
    refcurve = generate_reference_curve(angle=180, radius=0.3)
    plot_dataset(halfmoon, refcurve, x_i, x_j, x_k, x_p, factor, filename=filename)
    plt.show()