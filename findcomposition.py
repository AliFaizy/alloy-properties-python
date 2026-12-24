import selectpoints as sp
import bisection as bs
import newtonraphson as nr
import propertyeqn as pe
import propertyslope as ps

def findcomposition(x, y, target, estop, interp, root):
    n = len(y) - 1
    if target < y[0] or target > y[n]:
        print('The requested value is outside the achievable range', y[0], 'to', y[n])
        return None, None, 0
    for k in range(n + 1):
        if y[k] == target:
            return x[k], 0, 0
    for k in range(n):
        if y[k] < target and target < y[k + 1]:
            xl = x[k]
            xu = x[k + 1]
            break
    mid = (xl + xu) / 2
    xs, ys = sp.selectpoints(x, y, mid, interp + 1)
    p = [xs, ys, target, interp]
    if root == 1:
        xr, ea, iterations = bs.bisection(pe.propertyeqn, p, xl, xu, estop)
    else:
        xr, ea, iterations = nr.newtonraphson(pe.propertyeqn, ps.propertyslope, p, mid, estop, 50)
    return xr, ea, iterations
