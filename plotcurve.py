import matplotlib.pyplot as plt

def plotcurve(strain, stress, stresses, xr):
    n = len(stresses) - 1
    plt.figure(figsize=(8, 5.5))
    plt.plot(strain, stresses[0], '--b', linewidth=1.5, label='ZnO, x = 0 (database)')
    plt.plot(strain, stresses[n], ':r', linewidth=2, label='MgO, x = 1 (database)')
    plt.plot(strain, stress, '-k', linewidth=2.5, label='Interpolated, x = ' + str(round(xr, 4)))
    plt.xlabel('Strain (%)')
    plt.ylabel('Stress (GPa)')
    plt.title('Stress-strain curve of Zn' + str(round(1 - xr, 4)) + 'Mg' + str(round(xr, 4)) + 'O')
    plt.xlim(0, 40)
    plt.ylim(0, 20)
    plt.grid(True)
    plt.legend()
    plt.show()
