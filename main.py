'''



Warnings:
- code is just a representation, not actually solving a PDE
- draw the solution slowly bc sampling rate is slow
- drawn function must be continuous and an actual function i.e. for each x only one y


'''

from draw_solution import draw_solution
from fdm_representation import fdm_representation
from fvm_representation import fvm_representation
from fem_representation import fem_representation

import numpy as np
import matplotlib.pyplot as plt


# ---------- INPUTS ---------- #
X_DOMAIN = [0, 1]
Y_DOMAIN = [-1, 1]
DISCRETIZATION = 8 # number of discrete points to split the domain
X_EVAL = np.linspace(X_DOMAIN[0], X_DOMAIN[1], DISCRETIZATION)


# ---------- MAIN ---------- #
def main():

    # draw the solution and get the points
    points = draw_solution(X_DOMAIN, Y_DOMAIN, X_EVAL)

    # initialize plot for solution representations
    fig = plt.figure(figsize=(12, 8), dpi=100)
    manager = plt.get_current_fig_manager()
    manager.window.geometry("+300+50")

    ax_fdm = fig.add_axes([0.06, 0.52, 0.38, 0.40])
    ax_fvm = fig.add_axes([0.56, 0.52, 0.38, 0.40])
    ax_fem = fig.add_axes([0.31, 0.05, 0.38, 0.40])

    # finite difference method representation
    fdm_representation(X_DOMAIN, Y_DOMAIN, X_EVAL, points, ax=ax_fdm) 

    # finite volume method representation
    fvm_representation(X_DOMAIN, Y_DOMAIN, X_EVAL, points, ax=ax_fvm)

    # finite element method representation
    fem_representation(X_DOMAIN, Y_DOMAIN, X_EVAL, points, ax=ax_fem)


if __name__ == "__main__":
    main()