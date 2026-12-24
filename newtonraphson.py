import numpy as np

def newtonraphson(eqn, deqn, p, x0, estop, maxit):
    xr = x0
    ea = 100
    iterations = 0
    while True:
        xrold = xr
        slope = deqn(xrold, p)
        if slope == 0:
            print('WARNING zero slope, Newton-Raphson stopped')
            break
        xr = xrold - eqn(xrold, p) / slope
        iterations = iterations + 1
        if xr != 0:
            ea = np.abs((xr - xrold) / xr * 100)
        if ea < estop:
            break
        if iterations >= maxit:
            print('WARNING maximum number of iterations reached')
            break
    return xr, ea, iterations
