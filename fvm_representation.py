import numpy as np
import matplotlib.pyplot as plt

def fvm_representation(X_DOMAIN, Y_DOMAIN, X_EVAL, points):

    # ---------- COLLECT FVM VALUES ---------- #
    # initialize variable to store FVM values
    fvm_values = []

    # loop through each finite volume
    for i in range(len(X_EVAL)-1):

        # collect points from drawn solution within the finite volume
        x_left = X_EVAL[i]
        x_right = X_EVAL[i+1]
        cell_points = [p for p in points if x_left <= p[0] <= x_right]

        # average the values within the cells
        if cell_points:
            avg_y = np.mean([p[1] for p in cell_points])
            fvm_values.append((x_left, avg_y))


    # ---------- PLOT THE FVM REPRESENTATION ---------- #
    # initialize the plot
    fig, ax = plt.subplots()
    ax.set_xlim(X_DOMAIN[0], X_DOMAIN[1])
    ax.set_ylim(Y_DOMAIN[0], Y_DOMAIN[1])

    # plot exact solution (drawn)
    ax.plot(
        [p[0] for p in points],
        [p[1] for p in points],
        'k-',
        linewidth=2,
        alpha=0.5,
        label='Exact (Drawn) Solution'
    )

    # plot vertical lines at evaluation points
    for x in X_EVAL:
        ax.axvline(
            x=x,
            color='b',
            linestyle='--',
            alpha=0.4
        )

    # plot the FVM representation
    for i in range(len(fvm_values)):
        x_left = X_EVAL[i]
        x_right = X_EVAL[i+1]
        u_avg = fvm_values[i][1]

        ax.hlines(
            y=u_avg,
            xmin=x_left,
            xmax=x_right,
            colors='r',
            linewidth=2,
            label='FVM Representation' if i == 0 else ""
        )

    ax.set_xlabel('X')
    ax.set_ylabel('u')
    ax.set_title('Finite Difference Method Representation')
    ax.legend()
