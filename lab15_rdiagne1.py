#Name:Rokhaya Diagne
#Date:12/7/2025
#The purpose of the program is to generate and display a circle using the Sine and Cosine

import matplotlib.pyplot as plt
import math

class Circle():

    def __init__(self, radius=1.0):
        self.radius = radius
        self.ind_var = []
        self.dep_var = []

    def _calculate_coordinates(self):
       
        """ Calculates the X  and Y  coordinates for the circle"""
        for angle in range(360):
            theta_radians = math.radians(angle)
            x = self.radius * math.cos(theta_radians)
            y = self.radius * math.sin(theta_radians)
            
            self.ind_var.append(x)
            self.dep_var.append(y)

    def plot_circle(self):
        
        """ Creates, and displays the graph"""

        self._calculate_coordinates()
        figure, graph = plt.subplots() 
        graph.plot(self.ind_var, self.dep_var)
        
        
        graph.set_xlabel("Cosine", fontsize=14)
        graph.set_ylabel("Sine", fontsize=14)
        graph.set_title("Circumference of Circle", fontsize=24)
       
        graph.set_aspect('equal', adjustable='box')
        graph.grid(True)
        
        plt.show()


if __name__ == "__main__":

    plotter =Circle(radius=1.0)
    plotter.plot_circle()
