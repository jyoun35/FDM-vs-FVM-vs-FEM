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


# ---------- INPUTS ---------- #
X_DOMAIN = [0, 1]
Y_DOMAIN = [-1, 1]
DISCRETIZATION = 20 # number of discrete points to split the domain
X_EVAL = np.linspace(X_DOMAIN[0], X_DOMAIN[1], DISCRETIZATION)


# ---------- MAIN ---------- #
def main():

    # draw the solution and get the points
    points = draw_solution(X_DOMAIN, Y_DOMAIN, X_EVAL)

    # finite difference method solution
    fdm_representation(X_DOMAIN, Y_DOMAIN, X_EVAL, points) 

    # finite volume method solution
    fvm_representation(X_DOMAIN, Y_DOMAIN, X_EVAL, points)

    # finite element method solution
    fem_representation(X_DOMAIN, Y_DOMAIN, X_EVAL, points)


if __name__ == "__main__":
    main()