def trapm(h, n, f):
    mysum = f[0]
    for i in range(1, n):
        mysum = mysum + 2 * f[i]
    mysum = mysum + f[n]
    I = h * mysum / 2
    return I
