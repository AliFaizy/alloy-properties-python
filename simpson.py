def simp13m(h, n, f):
    if n / 2 != int(n / 2):
        print('WARNING: Simpson 1/3 rule needs an even number of segments')
        I = None
    else:
        mysum = f[0]
        for i in range(1, n - 1, 2):
            mysum = mysum + 4 * f[i] + 2 * f[i + 1]
        mysum = mysum + 4 * f[n - 1] + f[n]
        I = h * mysum / 3
    return I
