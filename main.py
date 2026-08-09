'''
Code prompts the user to draw a solution, then shows how that solution would be 
represented using FDM, FVM, and FEM.

Warnings:
- This code is only a visualization of how each method represents a solution; it
  does not actually solve a PDE.
- The drawn function must be continuous and must be a valid function, i.e., each
  x-value can have only one y-value.
- The FEM implementation uses a 2-point Gauss-Legendre quadrature to compute the
  integrals for the mass matrix and load vector. Therefore, the load vector is
  only strictly exact if the drawn curve behaves as a polynomial of degree 2 or
  less within each FEM element
  
TLDR; the code is not bulletproof, but it is intended as a useful reference for 
learning!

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
DISCRETIZATION = 6 # number of discrete points to split the domain
X_EVAL = np.linspace(X_DOMAIN[0], X_DOMAIN[1], DISCRETIZATION)


# ---------- MAIN ---------- #
def main():

    # draw the solution and get the points
    points = draw_solution(X_DOMAIN, Y_DOMAIN, X_EVAL)

    # initialize plot for solution representations
    fig = plt.figure(figsize=(14.4, 8.1), dpi=100)
    plt.get_current_fig_manager().window.geometry("+100+30")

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