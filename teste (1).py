import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(-5, 5, 100)
vi1 = 10 * np.sin(1000 * t)
vi2 = 1 * np.sin(1000 * t)
vo1 = np.tanh(vi1)
vo2 = np.tanh(vi2)
fig, axs = plt.subplots(3, 2, figsize=(10, 8))

# Entrada 1
axs[0, 0].plot(t, vi1)
axs[0, 0].set_title("Entrada 1")
axs[0, 0].set_xlabel("tempo [s]")
axs[0, 0].set_ylabel("amplitude")

# Entrada 2
axs[0, 1].plot(t, vi2)
axs[0, 1].set_title("Entrada 2")
axs[0, 1].set_xlabel("tempo [s]")
axs[0, 1].set_ylabel("amplitude")

# Saída 1
axs[1, 0].plot(t, vo1)
axs[1, 0].set_title("Resposta sinal 1")
axs[1, 0].set_xlabel("tempo [s]")
axs[1, 0].set_ylabel("amplitude")

# Saída 2
axs[1, 1].plot(t, vo2)
axs[1, 1].set_title("Resposta sinal 2")
axs[1, 1].set_xlabel("tempo [s]")
axs[1, 1].set_ylabel("amplitude")


# Curva de transferência
vi = np.linspace(-5, 5, 1000)
vo = np.tanh(vi)
axs[2, 0].plot(vi, vo)
axs[2, 0].set_title("Curva de transferência do amplificador")
axs[2, 0].set_xlabel("entrada [V]")
axs[2, 0].set_ylabel("saída [V]")

fig.delaxes(axs[2, 1])

plt.tight_layout()
plt.show()
