import numpy as np

def loaddatabase(folder):
    names = ['strain_stress0', 'strain_stress12_5', 'strain_stress25', 'strain_stress37_5', 'strain_stress50', 'strain_stress62_5', 'strain_stress75', 'strain_stress87_5', 'strain_stress100']
    x = [0.0, 0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875, 1.0]
    stresses = []
    for i in range(len(names)):
        data = np.loadtxt(folder + '/' + names[i])
        stresses.append(data[:, 1])
    strain = data[:, 0]
    return x, strain, stresses
