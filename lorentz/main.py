import lorentz_module as lm

from ipywidgets import interactive
from matplotlib import pyplot as plt

def main():
    w=interactive(lm.solve_lorenz,sigma=(0.0,50.0),rho=(0.0,50.0))
    t, x_t = w.result
    xyz_avg = x_t.mean(axis=1)
    xyz_avg.shape
    plt.hist(xyz_avg[:,0])
    plt.title('Average $x(t)$')
    plt.show()
    plt.hist(xyz_avg[:,1])
    plt.title('Average $y(t)$')
    plt.show()

if __name__ == "__main__":
    main()
    lm.name()
    
    