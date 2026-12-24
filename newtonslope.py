def newtonslope(x, b, n, xi):
    xterm = 1
    dxterm = 0
    slope = 0
    for order in range(1, n + 1):
        dxterm = dxterm * (xi - x[order - 1]) + xterm
        xterm = xterm * (xi - x[order - 1])
        slope = slope + b[order] * dxterm
    return slope
