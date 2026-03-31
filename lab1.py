from scipy.integrate import odeint
import numpy as np
import matplotlib.pyplot as plt

def model(x, t):
    y, dy, d2y = x
    u = np.exp(-3*t)
    # Równanie: d3y = u(t) - 6*d2y - 11*dy - 6*y
    d3y = u - 6*d2y - 11*dy - 6*y
    return [dy, d2y, d3y]

# Warunki początkowe: y(0)=0, y'(0)=0, y''(0)=0
x0 = [0, 0, 0]
t = np.linspace(0, 10, 500)

# Symulacja
wynik = odeint(model, x0, t)
y_sim = wynik[:, 0]

# Rozwiązanie analityczne
y_analityczne = 0.25*np.exp(-t) - np.exp(-2*t) + 0.75*np.exp(-3*t) + 0.5*t*np.exp(-3*t)

plt.figure(figsize=(10, 6))
plt.plot(t, y_sim, label='Symulacja (odeint)', color='blue', linewidth=2)
plt.plot(t, y_analityczne, '--r', label='Rozwiązanie analityczne', linewidth=2.5)
plt.title('Odpowiedź systemu na wymuszenie u(t) = exp(-3t)')
plt.legend()
plt.grid(True)
plt.show()



# --- ODPOWIEDŹ SKOKOWA ---
def model_step(x, t):
    y, dy, d2y = x
    u = 1.0 # Skok jednostkowy
    d3y = u - 6*d2y - 11*dy - 6*y
    return [dy, d2y, d3y]

t = np.linspace(0, 10, 500)
wynik_step = odeint(model_step, [0, 0, 0], t)
y_step_analityczne = 1/6 - 0.5*np.exp(-t) + 0.5*np.exp(-2*t) - 1/6*np.exp(-3*t)

# --- ODPOWIEDŹ IMPULSOWA ---
def model_impulse(x, t):
    y, dy, d2y = x
    u = 0 # Wymuszenie 0, bo impuls realizujemy warunkiem początkowym
    d3y = u - 6*d2y - 11*dy - 6*y
    return [dy, d2y, d3y]

# Impuls dla y''' to y''(0) = 1
wynik_impulse = odeint(model_impulse, [0, 0, 1], t)
y_imp_analityczne = 0.5*np.exp(-t) - np.exp(-2*t) + 0.5*np.exp(-3*t)

# Wykresy
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 10))
ax1.plot(t, wynik_step[:, 0], label='Skokowa (sym)', color='blue')
ax1.plot(t, y_step_analityczne, '--r', label='Skokowa (analit)')
ax1.set_title('Odpowiedź skokowa')
ax1.legend(); ax1.grid(True)

ax2.plot(t, wynik_impulse[:, 0], label='Impulsowa (sym)', color='green')
ax2.plot(t, y_imp_analityczne, '--r', label='Impulsowa (analit)')
ax2.set_title('Odpowiedź impulsowa')
ax2.legend(); ax2.grid(True)
plt.show()




def model_step(x, t):
    y, dy, d2y = x
    u = 1.0
    return [dy, d2y, u - 6*d2y - 11*dy - 6*y]

t = np.linspace(0, 7, 500)

# Różne warunki początkowe [y(0), y'(0), y''(0)]
warunki = {
    'Zerowe': [0, 0, 0],
    'y(0) = 0.5': [0.5, 0, 0],
    'y\'(0) = 2.0': [0, 2.0, 0],
    'y\'\'(0) = 5.0': [0, 0, 5.0]
}

plt.figure(figsize=(10, 6))

for label, x0 in warunki.items():
    wynik = odeint(model_step, x0, t)
    plt.plot(t, wynik[:, 0], label=label, linewidth=2)

plt.title('Wpływ warunków początkowych na odpowiedź skokową')
plt.xlabel('Czas [t]')
plt.ylabel('y(t)')
plt.legend()
plt.grid(True)
plt.show()