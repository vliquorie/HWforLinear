from fitting_functions import *
import matplotlib.pyplot as plot
import numpy as np
import scipy
from scipy.stats import norm
data= np.loadtxt("tips.csv", delimiter=",", dtype=str)


x = data[1:, 0].astype(np.float32)
y = data[1:, 1].astype(np.float32)

slope, intercept = np.polyfit (x,y,1)

plot.figure()
plot.scatter(x, y, label="Data")
plot.plot(x, linear(x, slope_units, intercept), label='Linear Fit')
plot.legend(loc="best")
plot.xlabel("Bill")
plot.ylabel("Tips")
plot.show()

params, params_cov = scipy.optimize.curve_fit(linear, t, y)

slope, intercept = params[0], params[1]

print("x = {:.3f} t + {:.3f}\n".format(slope, intercept))

print("t = {}\ny = {}\n".format(t, y))

ploting(t, y, slope, intercept)

def linear(X, m, b): # mx + b
    return m*X + b

def quadratic(x, a, b, c): # ax^2 + bx + c
    return x*x*a + x*b + c

def print_equation (m,b,x_units, y_units):
    m_units = slope_units (x_units, y_units)
    updatedy_unit =y_units.rstrip('s')
    print("The equation of the line is: y = " + str(m) + " "+ m_units + " X +" + str(b) + updatedy_unit)


x= data[1:, 0].astype(np.float32)
y = data[1:, 6].astype(np.float32)

plot.figure()
plot.scatter(x, y, label="Data")
plot.plot(x, linear(x, slope_units, intercept), label='Linear Fit')
plot.legend(loc="best")
plot.xlabel("Bill")
plot.ylabel("PctTip")
plot.show()
params, params_cov = scipy.optimize.curve_fit(linear, t, y)

slope, intercept = params[0], params[1]

print("x = {:.3f} t + {:.3f}\n".format(slope, intercept))

print("t = {}\ny = {}\n".format(t, y))

ploting(t, y, slope, intercept)

def print_equation (m,b,x_units, y_units):
    m_units = slope_units (x_units, y_units)
    updatedy_unit =y_units.rstrip('s')
    print("The equation of the line is: y = " + str(m) + " "+ m_units + " X +" + str(b) + updatedy_unit)

