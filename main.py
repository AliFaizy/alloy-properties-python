import loaddatabase as ld
import findcomposition as fc
import interpcurve as ic
import curveproperties as cp
import plotcurve as pc

x, strain, stresses = ld.loaddatabase('database')

print('Materials design package for Zn(1-x)Mg(x)O')
print('Which property do you want to specify?')
print('1 - Ultimate tensile strength')
print('2 - Young modulus')
print('3 - Toughness')
prop = int(input('Enter 1, 2 or 3: '))
while prop != 1 and prop != 2 and prop != 3:
    prop = int(input('Please enter 1, 2 or 3: '))

order = int(input('Young modulus derivative: enter 1 for O(h) or 2 for O(h^2): '))
while order != 1 and order != 2:
    order = int(input('Please enter 1 or 2: '))

method = int(input('Toughness integration: enter 1 for trapezoidal or 2 for Simpson 1/3: '))
while method != 1 and method != 2:
    method = int(input('Please enter 1 or 2: '))

interp = int(input('Newton interpolation order: enter 1, 2 or 3: '))
while interp != 1 and interp != 2 and interp != 3:
    interp = int(input('Please enter 1, 2 or 3: '))

root = int(input('Root finding: enter 1 for bisection or 2 for Newton-Raphson: '))
while root != 1 and root != 2:
    root = int(input('Please enter 1 or 2: '))

Elist = []
Tlist = []
UTSlist = []
for k in range(len(x)):
    E, T, UTS = cp.curveproperties(strain, stresses[k], order, method)
    Elist.append(E)
    Tlist.append(T)
    UTSlist.append(UTS)

if prop == 1:
    y = UTSlist
    name = 'ultimate tensile strength'
elif prop == 2:
    y = Elist
    name = 'Young modulus'
else:
    y = Tlist
    name = 'toughness'

n = len(y) - 1
print('The achievable', name, 'is from', y[0], 'to', y[n], 'GPa')
target = float(input('Enter the desired ' + name + ' in GPa: '))

estop = 1e-6
xr, ea, iterations = fc.findcomposition(x, y, target, estop, interp, root)

if xr == None:
    print('No composition of Zn(1-x)Mg(x)O can give this value. Please run again.')
else:
    stress = ic.interpcurve(x, stresses, xr, interp)
    E, T, UTS = cp.curveproperties(strain, stress, order, method)
    print()
    print('Optimal composition: x =', round(xr, 6))
    print('Alloy: Zn' + str(round(1 - xr, 4)) + 'Mg' + str(round(xr, 4)) + 'O')
    print('Young modulus             =', round(E, 4), 'GPa')
    print('Toughness                 =', round(T, 6), 'GPa (GJ/m^3)')
    print('Ultimate tensile strength =', round(UTS, 6), 'GPa')
    print()
    print('Numerical methods used:')
    if order == 1:
        print('- Young modulus: forward difference O(h) at zero strain, h = 0.5 %')
    else:
        print('- Young modulus: centered difference O(h^2) at 0.5 % strain, h = 0.5 %')
    if method == 1:
        print('- Toughness: trapezoidal rule, 80 segments')
    else:
        print('- Toughness: Simpson 1/3 rule, 80 segments')
    print('- Ultimate tensile strength: systematic comparison of all stresses')
    print('- Property vs composition: Newton interpolating polynomial of order', interp)
    if iterations == 0:
        print('- Composition: requested value is a database value, no root finding needed')
    elif root == 1:
        print('- Composition: bisection,', iterations, 'iterations, ea =', ea, '%')
    else:
        print('- Composition: Newton-Raphson,', iterations, 'iterations, ea =', ea, '%')
    print('- Stress-strain curve: Newton interpolation of order', interp, 'at each of the 81 strains')
    pc.plotcurve(strain, stress, stresses, xr)
