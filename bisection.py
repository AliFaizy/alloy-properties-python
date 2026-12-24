import numpy as np

def bisection(eqn, p, xl, xu, estop):
    xr = None
    ea = None
    iterations = 0
    if eqn(xl, p) == 0:
        xr = xl
        ea = 0
    elif eqn(xu, p) == 0:
        xr = xu
        ea = 0
    elif eqn(xl, p) * eqn(xu, p) > 0:
        print('WARNING No sign change')
        print('choose different xl, xu')
    else:
        xrold = xu
        while True:
            xr = (xl + xu) / 2.0
            iterations = iterations + 1
            ea = np.abs(((xr - xrold) / xr) * 100)
            xrold = xr
            if ea < estop:
                break
            if eqn(xl, p) * eqn(xr, p) < 0:
                xu = xr
            elif eqn(xl, p) * eqn(xr, p) > 0:
                xl = xr
            else:
                break
    return xr, ea, iterations
