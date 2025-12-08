#Name:Rokhaya Diagne
#Date:12/7/2025
#The purpose of the provided Python program is to generate and display a perfect circle using the Sine and Cosine

import matplotlib.pyplot as plt
import math
   
ind_var = [math.cos(math.radians(angle)) for angle in range(360)] # X = Cosine
dep_var = [math.sin(math.radians(angle)) for angle in range(360)] # Y = Sine

figure, graph = plt.subplots()
graph.plot(ind_var, dep_var)
graph.set_xlabel("Cosine", fontsize=14)
graph.set_ylabel("Sine", fontsize=14)
graph.set_title("Circumference of Circle", fontsize=24)
graph.grid()

plt.show()