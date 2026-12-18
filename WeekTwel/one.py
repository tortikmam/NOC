import numpy as np
import matplotlib.pyplot as plt

def zt(h, n_vals, z):
    return sum(h[i] * (z ** -n_vals[i]) for i in range(len(h)))

def sv(x, h):
    return np.convolve(x, h, mode="full").tolist()

def U(n):
    return 1 if n >= 0 else 0

def svH_padded(x, hz, total_len):
    res = [v * hz for v in x]
    return res + [0.0] * (total_len - len(res))

N = 500
a = 0.8

n_right = list(range(0, N))
n_left  = list(range(-N, 0))

hkaz = [(a**n) * U(n) for n in n_right]        # каузальная h
hant = [-(a**n) * U(-n - 1) for n in n_left]   # антикаузальная h

x = [(i**0.7) for i in range(1, 100, 1)]

# --- вычисления ---
L = len(x) + len(hkaz) - 1   

Hz_kaz = zt(hkaz, n_right, 2)      
Hz_ant = zt(hant, n_left, 0.5)     

svertkK = sv(x, hkaz)
svertkA = sv(x, hant)
svertkHzK = svH_padded(x, Hz_kaz, L)
svertkHzA = svH_padded(x, Hz_ant, L)

formula = lambda z: 1 / (1 - a * z**-1)

print("каз.,  z=2  :", Hz_kaz, " ожидание:", formula(2))
print("каз.,  z=0.5:", zt(hkaz, n_right, 0.5), " ожидание: расходится")
print("ант.,  z=0.5:", Hz_ant, " ожидание:", formula(0.5))
print("ант.,  z=2  :", zt(hant, n_left, 2), " ожидание: расходится")


n_axis = np.arange(L)
end_x = len(x) - 1  
plt.figure(figsize=(13, 8))

# 1) свёртка с каузальной h
plt.subplot(2, 2, 1)
plt.plot(n_axis, svertkK, lw=1.2)
plt.axvline(end_x, color="gray", ls="--", lw=1)
plt.title("Свёртка  x * h_каузальная")
plt.xlabel("n"); plt.ylabel("y[n]"); plt.grid(True)

# 2) свёртка с антикаузальной h
plt.subplot(2, 2, 2)
plt.plot(n_axis, svertkA, lw=1.2, color="tab:orange")
plt.axvline(end_x, color="gray", ls="--", lw=1)
plt.title("Свёртка  x * h_антикаузальная")
plt.xlabel("n"); plt.ylabel("y[n]"); plt.grid(True)

# 3) умножение x[n] на H(2)
plt.subplot(2, 2, 3)
plt.plot(n_axis, svertkHzK, lw=1.2, color="tab:green")
plt.axvline(end_x, color="gray", ls="--", lw=1)
plt.title(f"Умножение: H(2) · x[n]   (H(2)={Hz_kaz:.3f})")
plt.xlabel("n"); plt.ylabel("y[n]"); plt.grid(True)

# 4) умножение x[n] на H(0.5)
plt.subplot(2, 2, 4)
plt.plot(n_axis, svertkHzA, lw=1.2, color="tab:red")
plt.axvline(end_x, color="gray", ls="--", lw=1)
plt.title(f"Умножение: H(0.5) · x[n]   (H(0.5)={Hz_ant:.3f})")
plt.xlabel("n"); plt.ylabel("y[n]"); plt.grid(True)

plt.tight_layout()
plt.show()
