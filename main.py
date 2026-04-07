from pyscript import display
import numpy as np
import matplotlib.pyplot as plt

def sample_numpy(e):
    days = ['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun']
    sold = [4, 1, 5, 3, 6, 1, 7]

    plt.figure()  
    plt.plot(days, sold, marker='o', color='blue')
    plt.title("EGG Sold Per Day")
    plt.xlabel("Day")
    plt.ylabel("EGG Sold")

    display(plt.gcf(), target="output")  
