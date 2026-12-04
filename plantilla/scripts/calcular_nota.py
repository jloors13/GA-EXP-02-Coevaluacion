"""Calcula la nota; no asigna niveles ni redacta observaciones."""
import argparse
p = argparse.ArgumentParser()
p.add_argument('niveles', nargs=6, type=int, choices=range(5), metavar='D')
a = p.parse_args()
pesos = (10, 20, 15, 20, 25, 10)
suma = sum(p*n for p,n in zip(pesos,a.niveles))
cuenta = ' + '.join(f'{p}*{n}' for p,n in zip(pesos,a.niveles))
print(f'({cuenta}) / 4 * 0.1 = {suma}/4*0.1 = {suma/40:.3f}')
print(f'A una cifra decimal: {suma/40:.1f}')
