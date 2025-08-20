import matplotlib.pyplot as plt
from time_series_visualizer import draw_line_plot, draw_bar_plot, draw_box_plot

# Call each function one by one and display the plots
if __name__ == "__main__":
    # Line plot
    fig1 = draw_line_plot()
    fig1.savefig('line_plot.png')
    plt.show()

    # Bar plot
    fig2 = draw_bar_plot()
    fig2.savefig('bar_plot.png')
    plt.show()

    # Box plots
    fig3 = draw_box_plot()
    fig3.savefig('box_plot.png')
    plt.show()
