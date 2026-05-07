'''
# 2026 Hormuz Strait Crisis: Strategic Impact Analysis

### 🌍 Project Overview
This is a simulation of a global supply chain crisis.
**Scenario:** In February 2026, the Strait of Hormuz is closed.
**My Role:** Strategic Planning Director at a major Petrochemical Company.

### 🚩 The Challenge
- **Raw Material (Naphtha):** 80% of supply is blocked.
- **Energy Costs:** Oil prices jumped to $190/barrel.
- **Goal:** Prevent "Cold Shutdown" and manage limited stock (12 days).

### 🧠 Strategic Decisions
1. **Operational:** Declared *Force Majeure*. Reduced production to "Survival Mode" to save the factory.
2. **Logistics:** Performed *Inventory Swap*. Collected local stocks from smaller producers.
3. **Financial:** Applied *High-Price Auctioning*. Sold products to the highest bidders to protect cash flow.

### 📊 Results
By changing the strategy, I extended the operational life from **12 days to 50 days**.
'''
import matplotlib.pyplot as plt

# Data for the simulation
days = list(range(1, 51))
normal_stock = [max(0, 1000 - (80 * d)) for d in days]  # 12 days limit
strategic_stock = [max(0, 1000 - (20 * d)) for d in days] # 50 days limit (Your decision)

# Plotting the impact
plt.figure(figsize=(10, 5))
plt.plot(days, normal_stock, label='Risk: Normal Mode (12 Days)', color='red', linestyle='--')
plt.plot(days, strategic_stock, label='Strategy: Survival Mode (50 Days)', color='green', linewidth=2)

plt.title('Stock Depletion Analysis: Crisis Management 2026')
plt.xlabel('Days After Crisis')
plt.ylabel('Raw Material Stock (Tons)')
plt.legend()
plt.grid(True)
plt.savefig('impact_analysis.png')
plt.show()

