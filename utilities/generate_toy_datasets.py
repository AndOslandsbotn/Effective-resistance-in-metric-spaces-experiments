import numpy as np

def embedding(data, new_dim):
    n, d = data.shape
    new_data = np.zeros((n, new_dim))
    new_data[0:n, 0:d] = data
    return new_data

def generate_plane(n, d):
    return np.random.uniform(0, 1, (n, d))

def sample_data_uniform_sphere(n, d):
    # Sample detachment coefficients from ||k||_2 < noise_level * sqrt(D - 1)
    X = np.random.normal(size = (d, n))
    X = X/np.linalg.norm(X, axis = 0)
    X = X.T
    return X

def sample_data_uniform_ball(n, d):
    # Sample detachment coefficients from ||k||_2 < noise_level * sqrt(D - 1)
    rand_sphere = np.random.normal(size = (d, n))
    rand_sphere = rand_sphere/np.linalg.norm(rand_sphere, axis = 0)
    radii = np.random.uniform(0, 1, size = n)
    radii = np.power(radii, 1.0/(d))
    X = rand_sphere * radii

    X = X.T
    return X

def generate_1d_line(n):
    return np.linspace(0, 1, n).reshape(-1, 1)

def unit_square_domain(n, eps):
    return np.random.uniform(low=0, high=1, size=(n, 2))

def swiss_roll_domain(x, omega):
    """Returns swiss roll and x coordinate"""
    swissRoll = np.array([x[:, 0]*np.cos(omega*x[:, 0]), x[:, 1], x[:, 0]*np.sin(omega*x[:, 0])]).transpose()
    xcoord = x[:, 0]
    return swissRoll, xcoord


