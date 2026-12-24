import interpolation as ip
import newtonslope as ns

def propertyslope(x, p):
    xs = p[0]
    ys = p[1]
    n = p[3]
    yint, b = ip.newton(xs, ys, n, x)
    slope = ns.newtonslope(xs, b, n, x)
    return slope
