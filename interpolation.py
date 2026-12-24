def newton(x, y, n, xi):
    b = [y[0]]
    if n >= 1:
        f10 = (y[1] - y[0]) / (x[1] - x[0])
        b.append(f10)
    if n >= 2:
        f21 = (y[2] - y[1]) / (x[2] - x[1])
        f210 = (f21 - f10) / (x[2] - x[0])
        b.append(f210)
    if n >= 3:
        f32 = (y[3] - y[2]) / (x[3] - x[2])
        f321 = (f32 - f21) / (x[3] - x[1])
        f3210 = (f321 - f210) / (x[3] - x[0])
        b.append(f3210)
    yint = b[0]
    if n >= 1:
        yint = yint + b[1] * (xi - x[0])
    if n >= 2:
        yint = yint + b[2] * (xi - x[0]) * (xi - x[1])
    if n >= 3:
        yint = yint + b[3] * (xi - x[0]) * (xi - x[1]) * (xi - x[2])
    return yint, b
