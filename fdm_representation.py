import matplotlib.pyplot as plt

def fdm_representation(X_DOMAIN, Y_DOMAIN, X_EVAL, points):

    # ---------- COLLECT FDM VALUES ---------- #
    # initialize variable to store FDM values
    fdm_values = []

    # loop through each discrete point
    for x in X_EVAL:

        # determine closest point to evaluation point and append to values
        closest_point = min(points, key=lambda p: abs(p[0] - x))
        fdm_values.append(closest_point)


    # ---------- PLOT THE FDM REPRESENTATION ---------- #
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

    # plot the FDM representation
    ax.plot(
        [x for x in X_EVAL],
        [p[1] for p in fdm_values],
        'ro',
        markersize=7,
        label='FDM Representation'
    )

    ax.set_xlabel('X')
    ax.set_ylabel('u')
    ax.set_title('Finite Difference Method Representation')
    ax.legend()
