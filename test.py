import numpy as np

if __name__ == '__main__':
    indices = np.arange(0, 10)
    d = np.array([1, 2, 3, 3, 5, 5])

    densities = np.array([np.count_nonzero(d == idx) for idx in indices])
    idx_zeros = np.where(densities==0)
    densities[idx_zeros] = 1
    tt = 3