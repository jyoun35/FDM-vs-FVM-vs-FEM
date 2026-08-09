import matplotlib.pyplot as plt

def draw_solution(X_DOMAIN, Y_DOMAIN, X_EVAL):

    # initialize variables
    points = []
    drawing = False

    # ---------- FUNCTIONS FOR MOUSE EVENTS ---------- #
    # on_press: draw when left mouse button is pressed
    def on_press(event):
        nonlocal drawing
        if event.inaxes == ax and event.button == 1:
            drawing = True

    # on_release: stop drawing and close plot when left mouse button is released
    def on_release(event):
        nonlocal drawing
        if event.button == 1:
            drawing = False
            plt.close(fig)

    # on_move: draw when mouse is moving and left mouse button is pressed
    def on_move(event):
        if drawing and event.inaxes == ax:
            if event.xdata is not None and event.ydata is not None:

                points.append((event.xdata, event.ydata))

                x = [p[0] for p in points]
                y = [p[1] for p in points]

                line.set_data(x, y)
                fig.canvas.draw_idle()
    # ------------------------------------------------ #

    # initialize the figure
    fig, ax = plt.subplots(figsize=(12, 8), dpi=100)
    manager = plt.get_current_fig_manager()
    manager.window.geometry("+300+50")
    
    ax.set_xlim(X_DOMAIN[0], X_DOMAIN[1])
    ax.set_ylim(Y_DOMAIN[0], Y_DOMAIN[1])

    # plot vertical lines at evaluation points
    for x in X_EVAL:
            ax.axvline(
                x=x,
                color='b',
                linestyle='--',
                alpha=0.4
            )

    # initialize line for drawing
    line, = ax.plot([], [], 'k-')

    # connect the even handlers to the figure
    fig.canvas.mpl_connect('button_press_event', on_press)
    fig.canvas.mpl_connect('button_release_event', on_release)
    fig.canvas.mpl_connect('motion_notify_event', on_move)

    # show plot
    plt.show()

    # return points drawn by the user
    return points