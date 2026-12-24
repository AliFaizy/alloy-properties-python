import numpy as np

def selectpoints(x, y, xi, m):
    xs = []
    ys = []
    used = []
    for i in range(len(x)):
        used.append(False)
    for k in range(m):
        best = -1
        for i in range(len(x)):
            if used[i] == False:
                if best == -1 or np.abs(x[i] - xi) < np.abs(x[best] - xi):
                    best = i
        used[best] = True
        xs.append(x[best])
        ys.append(y[best])
    return xs, ys
