import numpy as np

def generate_1d_line(n):
    return np.linspace(0, 1, n).reshape(-1, 1)

def unit_square_domain(n, eps):
    return np.random.uniform(low=0, high=1, size=(n, 2))

def swiss_roll_domain(x, omega):
    """Returns swiss roll and x coordinate"""
    swissRoll = np.array([x[:, 0]*np.cos(omega*x[:, 0]), x[:, 1], x[:, 0]*np.sin(omega*x[:, 0])]).transpose()
    xcoord = x[:, 0]
    return swissRoll, xcoord


