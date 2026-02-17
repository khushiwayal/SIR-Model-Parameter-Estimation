import matplotlib
matplotlib.use('TkAgg') # This line forces the popup window

import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

# 1. Set up the initial parameters
N = 1000             # Total population
I0 = 1               # Initial infected people
R0 = 0               # Initial recovered people
S0 = N - I0 - R0     # Everyone else is susceptible

# 2. Define the rates
beta = 0.3           # Infection rate (how fast it spreads)
gamma = 0.1          # Recovery rate (1 / number of days to recover)

# 3. Create a timeline (0 to 160 days, with 160 data points)
t = np.linspace(0, 160, 160)

# 4. Define the differential equations
def sir_model(y, t, N, beta, gamma):
    S, I, R = y
    dSdt = -beta * S * I / N
    dIdt = (beta * S * I / N) - (gamma * I)
    dRdt = gamma * I
    return dSdt, dIdt, dRdt

# 5. Run the math engine
y0 = S0, I0, R0
# odeint does the heavy lifting to solve the equations over time
solution = odeint(sir_model, y0, t, args=(N, beta, gamma))
S, I, R = solution.T

# 6. Plot the results
plt.figure(figsize=(10, 6))
plt.plot(t, S, 'b', lw=2, label='Susceptible')
plt.plot(t, I, 'r', lw=2, label='Infected')
plt.plot(t, R, 'g', lw=2, label='Recovered')

plt.title('Basic SIR Model Simulation')
plt.xlabel('Time (Days)')
plt.ylabel('Population')
plt.grid(True)
plt.legend()
plt.show()
