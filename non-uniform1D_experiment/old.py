import numpy as np

import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from definitions import CONFIG_MATPLOTSTYLE_PATH
plt.style.use(CONFIG_MATPLOTSTYLE_PATH)

from sympy.stats import ContinuousRV, P
from sympy import Symbol, Interval
from scipy.integrate import simps
from scipy.stats import rv_continuous

def data_distribution(n):
    f = np.concatenate((np.random.normal(loc=0.05, scale=0.1, size=int(n/3)),
                           np.random.normal(loc=0.5, scale=0.3, size= int(n/3)),
                           np.random.normal(loc=0.95, scale=0.05, size=int(n/3))))
    return f[f > 0]

def distribution_shape(x):
    mu1 = 0.05
    mu2 = 0.3
    mu3 = 0.95
    sigma1 = 0.1
    sigma2 = 0.4
    sigma3 = 0.1

    return np.exp(-(x - mu1)**2 / (2*sigma1**2)) / np.sqrt(2.0 * np.pi**sigma1**2)\
           + np.exp(-(x - mu2) ** 2 / (2 * sigma2 ** 2)) / np.sqrt(2.0 * np.pi ** sigma2 ** 2)\
           + np.exp(-(x-mu3)**2 / (2*sigma3**2)) / np.sqrt(2.0 * np.pi**sigma3**2)


def p(x):
    mu1 = 0.05
    mu2 = 0.3
    mu3 = 0.95
    sigma1 = 0.1
    sigma2 = 0.4
    sigma3 = 0.1

    return (x ** 3) / (np.exp(2.0 * x) - 0.1)

    #return np.exp(-(x - mu1)**2 / (2*sigma1**2)) / np.sqrt(2.0 * np.pi**sigma1**2)\
    #       + np.exp(-(x - mu2) ** 2 / (2 * sigma2 ** 2)) / np.sqrt(2.0 * np.pi ** sigma2 ** 2)\
    #       + np.exp(-(x-mu3)**2 / (2*sigma3**2)) / np.sqrt(2.0 * np.pi**sigma3**2)

# Define function to normalise the PDF
def normalisation(x):
	return simps(p(x), x)

# Define the distribution using rv_continuous
class CustomPDF(rv_continuous):
    def _pdf(self, x, const):
        return (1.0/const) * p(x)

if __name__ == '__main__':
    n = 1000
    x = np.linspace(0.0, 10, n)

    nonuniform_pdf = CustomPDF(name="non-uniform-pdf", a=0)

    # Find the normalisation constant first
    norm_constant = normalisation(x)

    # create pdf, cdf, random samples
    pdf = nonuniform_pdf.pdf(x=x, const=norm_constant)
    samples = nonuniform_pdf.rvs(const=norm_constant, size=n)

    #n = 3000
    #x = data_distribution(n)
    #wtf = np.linspace(0, 1, n)
    #wf2= distribution_shape(np.linspace(0, 1, n))

    weights = np.ones(len(samples)) / len(samples)
    summ = np.sum(samples)/len(samples)
    print("Summ: ", summ)
    plt.figure()
    plt.hist(samples, weights=weights, bins=2)
    plt.plot(np.linspace(0, 10, n), p(np.linspace(0, 10, n)))
    plt.show()

