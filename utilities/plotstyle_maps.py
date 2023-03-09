from matplotlib import colors

def get_color_map_selection():
    """Specify colors to use for visualizing mnist"""
    cmap = {}
    cmap['color_black'] = '#5A5A5A'
    cmap['color_red'] = '#CD3333'
    cmap['color_yel'] = '#E3CF57'
    cmap['color_cyan'] = '#42c9c9ff'
    cmap['color_lightblue'] = '#3380f2'
    cmap['color_darkgray'] = '#838B8B'
    cmap['color_green'] = '#40826d' #'#aaffdd' # #003700
    cmap['color_lime'] = '#ddffbb'
    cmap['color_pink'] = '#FFAEB9'
    cmap['color_lightgreen'] = '#c0ff0c'
    cmap['color_orange'] = '#f5a565'
    cmap['color_darkgreen'] = '#40826d'
    cmap['color_darkblue'] = '#00008B'
    cmap['white'] = '#FFFFFF'
    cmap['transparent'] = '#FFFFFF00'
    return cmap

def get_assigned_color_maps():
    colors = get_color_map_selection()
    cmap = {}
    cmap['refline1'] = colors['color_black']
    cmap['refline2'] = colors['color_darkgray']

    # Points
    cmap['rij'] = colors['color_red'] #colors['color_darkblue']
    cmap['rik'] = colors['color_cyan']
    cmap['rip'] = colors['color_darkblue']
    cmap['rsij'] = colors['color_pink']
    cmap['rsik'] = colors['color_darkgreen']
    cmap['rsip'] = colors['color_orange']
    return cmap

def get_dash_map_models():
    # dashes=(dash_len, spacing)
    dash_map = {}
    #dash_map['refline1'] = (10, 0)
    #dash_map['refline2'] = (20, 0)

    dash_map['refline1'] = (10, 2, 2, 2, 2, 2)
    dash_map['refline2'] = (5, 1, 3, 1)

    # limits
    dash_map['rij'] = (2, 2)
    dash_map['rik'] = (4, 2)
    dash_map['rip'] = (6, 2)
    dash_map['rsij']  = (4, 2, 1, 2, 1, 2)
    dash_map['rsik'] = (3, 1, 1, 1, 1, 1)
    dash_map['rsip'] = (3, 1, 1, 1, 1, 1)

    #dash_map['']  = (3, 2, 1, 2, 1, 2)
    #dash_map[''] = (3, 1, 1, 1, 1, 1)
    #dash_map[''] = (10, 2, 2, 2, 2, 2)
    #dash_map[''] = (5, 1, 3, 1)
    #dash_map[''] = (10, 1)
    #dash_map[''] = (20, 2)
    return dash_map

def get_marker_map_models():
    marker_map = {}
    marker_map['refline1'] = None
    marker_map['refline2'] = None
    marker_map['rij'] = 'o'
    marker_map['rik'] = 's'
    marker_map['rip'] = 'd'
    marker_map['rsij']  = 'v'
    marker_map['rsik'] = 'p'
    marker_map['rsip'] = 'x'

    #marker_map[''] = 'd'
    #marker_map[''] = 'h'
    #marker_map[''] = 'D'
    #marker_map[''] = 'P'
    return marker_map

def get_names_map():
    algo_name_map = {}
    algo_name_map['rij'] = r'$R_{ij}$'
    algo_name_map['rik'] = r'$R_{ik}$'
    algo_name_map['rip'] = r'$R_{ip}$'
    algo_name_map['rsij'] = r'$R^s_{ij}$'
    algo_name_map['rsik'] = r'$R^s_{ik}$'
    algo_name_map['rsip'] = r'$R^s_{ip}$'

    algo_name_map['ratio_r_ij_ik'] = r'$R_{ij}/R_{ik}$'
    algo_name_map['ratio_r_ij_ip'] = r'$R_{ij}/R_{ip}$'
    algo_name_map['ratio_r_ik_ip'] = r'$R_{ik}/R_{ip}$'

    algo_name_map['ratio_rs_ij_ik'] = r'$R^s_{ij}/R^s_{ik}$'
    algo_name_map['ratio_rs_ij_ip'] = r'$R^s_{ij}/R^s_{ip}$'
    algo_name_map['ratio_rs_ik_ip'] = r'$R^s_{ik}/R^s_{ip}$'

    algo_name_map['lim_rij'] = r'$\gamma_{ij}$'
    algo_name_map['lim_rik'] = r'$\gamma_{ik}$'
    algo_name_map['lim_rip'] = r'$\gamma_{ip}$'

    algo_name_map['lim_rsij'] = r'$\gamma^s_{ij}$'
    algo_name_map['lim_rsik'] = r'$\gamma^s_{ik}$'
    algo_name_map['lim_rsip'] = r'$\gamma^s_{ip}$'

    algo_name_map['ratio_r_lim_ij_ik'] = r'$\gamma_{ij}/\gamma_{ik}$'
    algo_name_map['ratio_r_lim_ij_ip'] = r'$\gamma_{ij}/\gamma_{ip}$'
    algo_name_map['ratio_r_lim_ik_ip'] = r'$\gamma_{ik}/\gamma_{ip}$'

    algo_name_map['ratio_rs_lim_ij_ik'] = r'$\gamma^s_{ij}/\gamma^s_{ik}$'
    algo_name_map['ratio_rs_lim_ij_ip'] = r'$\gamma^s_{ij}/\gamma^s_{ip}$'
    algo_name_map['ratio_rs_lim_ik_ip'] = r'$\gamma^s_{ik}/\gamma^s_{ip}$'

    algo_name_map['rel_dev_rij'] = r'$|R_{ij}-\gamma_{ij}|/R_{ij}$'
    algo_name_map['rel_dev_rik'] = r'$|R_{ik}-\gamma_{ik}|/R_{ik}$'
    algo_name_map['rel_dev_rip'] = r'$|R_{ip}-\gamma_{ip}|/R_{ip}$'

    algo_name_map['rel_dev_rsij'] = r'$|R^s_{ij}-\gamma^s_{ij}|/R^s_{ij}$'
    algo_name_map['rel_dev_rsik'] = r'$|R^s_{ik}-\gamma^s_{ik}|/R^s_{ik}$'
    algo_name_map['rel_dev_rsip'] = r'$|R^s_{ip}-\gamma^s_{ip}|/R^s_{ip}$'

    return algo_name_map