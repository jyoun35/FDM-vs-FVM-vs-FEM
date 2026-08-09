import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad  # fallback, but we'll use Gauss quadrature

def fem_representation(X_DOMAIN, Y_DOMAIN, X_EVAL, points, ax):
    """
    Compute and plot the L2 projection of the user-drawn function onto 
    the space of continuous piecewise-linear functions defined on x_eval.
    """

    # ---------- PREPROCESS ---------- #
    # collect and sort points from drawing
    pts = np.array(points)
    pts = pts[pts[:, 0].argsort()] # sort by x
    x_pts = pts[:, 0]
    y_pts = pts[:, 1]

    # linear interpolation of the drawn curve
    def u_exact(x):
        return np.interp(x, x_pts, y_pts, left=y_pts[0], right=y_pts[-1])
    
    # determine nodes and elements
    nodes = np.array(X_EVAL)
    N = len(nodes)
    elements = [(i, i+1) for i in range(N-1)]
    
    # Gaussian quadrature points and weights
    gauss_points = np.array([-1/np.sqrt(3), 1/np.sqrt(3)])
    gauss_weights = np.array([1.0, 1.0])

    # ---------- COMPUTE L2 PROJECTION ---------- #
    # initialize variables
    M = np.zeros((N, N)) # mass matrix [N x N]
    f = np.zeros(N) # load vector [N]

    # loop through each element
    for (i, j) in elements:
        # determine nodes and spacing
        x_left = nodes[i]
        x_right = nodes[j]
        h = x_right - x_left
        
        # map Gauss points from [-1,1] to [x_left, x_right]
        x_gauss = 0.5*(x_left + x_right) + 0.5*h*gauss_points
        
        # evaluate basis function at gauss points
        for gp, w in zip(x_gauss, gauss_weights):
            # shape functions evaluated at Gauss point (values between 0 and 1)
            phi_i = (x_right - gp) / h
            phi_j = (gp - x_left) / h
            
            # u value at Gauss point
            u_val = u_exact(gp)
            
            # mass matrix contributions (symmetric)
            M[i, i] += w * phi_i * phi_i * (h/2)
            M[i, j] += w * phi_i * phi_j * (h/2)
            M[j, i] += w * phi_j * phi_i * (h/2)
            M[j, j] += w * phi_j * phi_j * (h/2)
            
            # load vector contributions
            f[i] += w * u_val * phi_i * (h/2)
            f[j] += w * u_val * phi_j * (h/2)
    
    # solve the linear system
    u_h = np.linalg.solve(M, f)

    
    # ---------- PLOT THE FEM REPRESENTATION ---------- #
    # initialize the plot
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

    # plot the FEM representation 
    ax.plot(
        nodes, 
        u_h, 
        'r-', 
        linewidth=2, 
        markersize=6, 
        label='FEM Representation')
    
    ax.set_xlabel('x')
    ax.set_ylabel('u')
    ax.set_title('Finite Element Method Representation')
    ax.legend()

    plt.show()

