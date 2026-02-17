import numpy as np
from scipy.integrate import odeint
from scipy.optimize import minimize
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('TkAgg') # Ensures the window pops up

# 1. Setup True Parameters (What we want the computer to discover)
N = 1000
I0, R0 = 1, 0
S0 = N - I0 - R0
true_beta, true_gamma = 0.3, 0.1
t = np.linspace(0, 160, 160)

# 2. The Core Mathematical Model
def sir_model(y, t, beta, gamma):
    S, I, R = y
    dSdt = -beta * S * I / N
    dIdt = (beta * S * I / N) - (gamma * I)
    dRdt = gamma * I
    return dSdt, dIdt, dRdt

# Generate the "perfect" data
solution = odeint(sir_model, (S0, I0, R0), t, args=(true_beta, true_gamma))
true_I = solution[:, 1] # Extract just the Infected column

# 3. Create "Real World" Messy Data (Adding random noise)
np.random.seed(42)
noisy_I = true_I + np.random.normal(0, 10, len(t))
noisy_I = np.maximum(noisy_I, 0) # Real patient counts can't be negative

# 4. The Optimization Engine (Cost Function)
def cost_function(params):
    beta_guess, gamma_guess = params
    # Run simulation with the current guesses
    simulated = odeint(sir_model, (S0, I0, R0), t, args=(beta_guess, gamma_guess))
    simulated_I = simulated[:, 1]
    # Calculate how far off the guess is from the messy data (Sum of Squared Errors)
    error = np.sum((noisy_I - simulated_I)**2)
    return error

# 5. Let Scipy find the best parameters
initial_guess = [0.1, 0.05] # We start with a completely wrong guess
# Bounds prevent rates from being negative or over 1.0
result = minimize(cost_function, initial_guess, bounds=[(0.001, 1), (0.001, 1)])
est_beta, est_gamma = result.x

# Print the results to the terminal
print(f"Target beta: {true_beta} | Target gamma: {true_gamma}")
print(f"Engine Found -> beta: {est_beta:.4f} | gamma: {est_gamma:.4f}")

# 6. Plot the noisy data vs the engine's best fit
fitted_solution = odeint(sir_model, (S0, I0, R0), t, args=(est_beta, est_gamma))
fitted_I = fitted_solution[:, 1]

plt.figure(figsize=(10, 6))
plt.scatter(t, noisy_I, color='red', s=10, label='Messy Hospital Data')
plt.plot(t, fitted_I, 'black', lw=2, label='Engine Fitted Curve')
plt.title('SIR Parameter Estimation (Optimization Engine)')
plt.xlabel('Days')
plt.ylabel('Infected Population')
plt.legend()
plt.grid(True)
plt.savefig('optimization_result.png')