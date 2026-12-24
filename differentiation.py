def derivative(f, h, i, order):
    if order == 1:
        dfdx = (f[i + 1] - f[i]) / h
    elif order == 2:
        dfdx = (f[i + 1] - f[i - 1]) / (2 * h)
    else:
        print('WARNING: order must be 1 for O(h) or 2 for O(h^2)')
        dfdx = None
    return dfdx
