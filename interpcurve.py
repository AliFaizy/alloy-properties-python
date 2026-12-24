import selectpoints as sp
import interpolation as ip

def interpcurve(x, stresses, xr, interp):
    stress = []
    for j in range(len(stresses[0])):
        y = []
        for k in range(len(x)):
            y.append(stresses[k][j])
        xs, ys = sp.selectpoints(x, y, xr, interp + 1)
        yint, b = ip.newton(xs, ys, interp, xr)
        stress.append(yint)
    return stress
