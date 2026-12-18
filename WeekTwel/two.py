import numpy as np
import matplotlib.pyplot as plt

h_min = [1, -0.5]
h_max = [-0.5, 1]

w = np.linspace(0, 2*np.pi, 500)
z = np.exp(-1j*w)

H_min = h_min[0] + h_min[1]*z
H_max = h_max[0] + h_max[1]*z

theta = np.linspace(0, 2*np.pi, 300)
plt.figure(figsize=(12, 4))

# нули на плоскости
plt.subplot(1, 2, 1)
plt.plot(np.cos(theta), np.sin(theta), '--', color='gray')
plt.plot([0.5], [0], 'o', ms=14, mfc='none', mew=2, color='blue', label='нуль h_min (z=0.5)')
plt.plot([2.0], [0], 'x', ms=14, mew=2, color='red', label='нуль h_max (z=2)')
plt.axhline(0, color='k', lw=0.5); plt.axvline(0, color='k', lw=0.5)
plt.xlim(-1, 3); plt.ylim(-1.5, 1.5)
plt.title('где нуль'); plt.legend(fontsize=7); plt.grid(True)

# АЧХ — одинаковая
plt.subplot(1, 2, 2)
plt.plot(w, np.abs(H_min), lw=3, color='blue', label='h_min')
plt.plot(w, np.abs(H_max), '--', lw=2, color='red', label='h_max')
plt.title('АЧХ: совпадает')
plt.xlabel('ω'); plt.legend(); plt.grid(True)
plt.tight_layout()
plt.show()
