import interpolation as ip

def propertyeqn(x, p):
    xs = p[0]
    ys = p[1]
    target = p[2]
    n = p[3]
    yint, b = ip.newton(xs, ys, n, x)
    f = yint - target
    return f
