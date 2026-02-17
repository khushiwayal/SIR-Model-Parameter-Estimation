# SIR Model Parameter Estimation & Simulation 🦠

**Author:** Khushi Wayal (1st Year ECE Student)  
**Project:** GSoC 2026 Preparation - HumanAI Foundation

## 🔬 Project Overview
This repository contains a Python-based implementation of the **SIR (Susceptible-Infected-Recovered)** epidemiological model. It demonstrates two core capabilities required for scientific modeling:
1.  **Forward Simulation:** Solving the system of Ordinary Differential Equations (ODEs) to predict disease spread.
2.  **Inverse Parameter Estimation:** Using mathematical optimization (`scipy.optimize`) to reverse-engineer hidden infection rates ($\beta$) and recovery rates ($\gamma$) from noisy, real-world data.

## 📐 Mathematical Framework
The model is governed by the following system of differential equations:
$$\frac{dS}{dt} = -\frac{\beta S I}{N}$$
$$\frac{dI}{dt} = \frac{\beta S I}{N} - \gamma I$$
$$\frac{dR}{dt} = \gamma I$$

Where:
* $\beta$ (Beta): Infection transmission rate
* $\gamma$ (Gamma): Recovery rate

## 🛠️ Components

### 1. Basic Simulation (`sir_simulation.py`)
Solves the ODEs over a 160-day period using `scipy.integrate.odeint`.
* **Input:** $\beta=0.3$, $\gamma=0.1$
* **Output:** Generates standard epidemic curves.

### 2. Parameter Estimation Engine (`sir_optimization.py`)
Simulates a real-world scenario where data is imperfect.
* **Step 1:** Generates synthetic "Infected" data with random Gaussian noise to mimic hospital reporting errors.
* **Step 2:** Defines a **Sum of Squared Errors (SSE)** cost function.
* **Step 3:** Uses the **L-BFGS-B** (or similar) algorithm to minimize error and find the optimal parameters.

## 📊 Results
The optimization engine successfully recovered the hidden parameters from the noisy dataset with **>99% accuracy**.

| Parameter | True Value | Estimated Value |
| :--- | :--- | :--- |
| **Beta ($\beta$)** | 0.3000 | **0.2998** |
| **Gamma ($\gamma$)** | 0.1000 | **0.1007** |

![Optimization Result](optimization_result.png)
*Figure 1: The black line shows the engine's mathematical fit tracking perfectly through the noisy red data points.*

## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone [https://github.com/khushiwayal/SIR-Model-Parameter-Estimation.git](https://github.com/khushiwayal/SIR-Model-Parameter-Estimation.git)
