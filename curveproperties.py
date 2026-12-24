import differentiation as dif
import trapezoidal as trap
import simpson as simp
import ultimatestrength as us

def curveproperties(strain, stress, order, method):
    h = strain[1] - strain[0]
    n = len(strain) - 1
    if order == 1:
        slope = dif.derivative(stress, h, 0, order)
    else:
        slope = dif.derivative(stress, h, 1, order)
    E = slope * 100
    if method == 1:
        area = trap.trapm(h, n, stress)
    elif method == 2:
        area = simp.simp13m(h, n, stress)
    else:
        print('WARNING: method must be 1 for trapezoidal or 2 for Simpson')
        area = None
    T = area / 100
    UTS = us.ultimatestrength(stress)
    return E, T, UTS
