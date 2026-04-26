from pyscript import display, document, window
import numpy as np # np is just a common alias
import matplotlib
import matplotlib.pyplot as plt # plt is a common alias

matplotlib.rc('font', family='sans-serif')

def sample_numpy(event):
    # 1. TO CLEAR PREVIOUS TEXT
    document.getElementById('output').innerHTML = " "

    # 2. DATA SETUP
    flowers = np.array(['Sun', 'Mon', 'Tues', 'Wed', 'Thu', 'Fri', 'Sat'])
    sold_flowers = np.array([8, 4, 1, 2, 7, 5, 10])

    # 3. CREATE THE PLOT
    fig, ax = plt.subplots()
    ax.plot(flowers, sold_flowers, marker='H', linestyle="-", color='r')
    ax.set_xlabel("1-Week Flower Sales", fontsize=16, fontweight='bold')
    ax.set_ylabel("Number of Flowers Sold", fontsize=16, fontweight='bold')

    # 4. DISPLAY AND CLOSE TO THE DIV
    display(fig, target="output")
    plt.close(fig)

window.sample_numpy = sample_numpy