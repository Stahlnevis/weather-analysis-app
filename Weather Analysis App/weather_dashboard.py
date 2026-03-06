import matplotlib.pyplot as plt
import numpy as np

# Months
months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

# Regions
regions = ["Nakuru","Eldoret","Garissa","Machakos"]

# Temperature data (°C)
temperature = {
    "Nakuru":[22,23,24,23,22,21,20,21,23,24,23,22],
    "Eldoret":[21,22,23,22,21,20,19,20,21,22,22,21],
    "Garissa":[30,32,34,35,36,37,38,37,36,35,33,31],
    "Machakos":[25,26,27,26,25,24,23,24,26,27,26,25]
}

# Rainfall data (mm)
rainfall = {
    "Nakuru":[20,30,120,180,150,40,20,25,60,140,110,50],
    "Eldoret":[25,40,140,200,160,60,30,35,70,160,130,60],
    "Garissa":[5,10,20,30,15,5,2,3,8,15,20,10],
    "Machakos":[10,20,80,120,100,20,10,15,40,90,70,25]
}

# ==================================
# Create Dashboard Layout
# ==================================

fig, axs = plt.subplots(2,2, figsize=(14,10))

fig.suptitle("Kenyan Agricultural Weather Analysis Dashboard (2026)", fontsize=16)

# ==================================
# 1. Temperature Trends (Line Plot)
# ==================================

axs[0,0].plot(months, temperature["Nakuru"], marker='o', color='green', label="Nakuru")
axs[0,0].plot(months, temperature["Eldoret"], marker='s', color='darkgreen', label="Eldoret")
axs[0,0].plot(months, temperature["Garissa"], marker='^', color='orange', label="Garissa")
axs[0,0].plot(months, temperature["Machakos"], marker='d', color='gold', label="Machakos")

axs[0,0].set_title("Temperature Trends")
axs[0,0].set_ylabel("Temperature (°C)")
axs[0,0].grid(True, linestyle="--", alpha=0.3)
axs[0,0].legend()

# Planting seasons
axs[0,0].annotate("Long Rains", xy=("Apr",24), xytext=("Feb",30),
                  arrowprops=dict(facecolor='black'))

axs[0,0].annotate("Short Rains", xy=("Oct",24), xytext=("Aug",30),
                  arrowprops=dict(facecolor='black'))

# ==================================
# 2. Average Annual Rainfall (Bar)
# ==================================

avg_rainfall = [np.mean(rainfall[r]) for r in regions]

axs[0,1].bar(regions, avg_rainfall)

axs[0,1].set_title("Average Annual Rainfall by Region")
axs[0,1].set_ylabel("Rainfall (mm)")
axs[0,1].grid(axis='y', linestyle='--', alpha=0.3)


# ==================================
# 3. Temperature vs Rainfall Scatter
# ==================================

for region in regions:
    axs[1,0].scatter(temperature[region], rainfall[region], label=region)

axs[1,0].set_title("Temperature vs Rainfall Relationship")
axs[1,0].set_xlabel("Temperature (°C)")
axs[1,0].set_ylabel("Rainfall (mm)")
axs[1,0].legend()

# Trend line example
x = np.array(temperature["Nakuru"])
y = np.array(rainfall["Nakuru"])

z = np.polyfit(x,y,1)
p = np.poly1d(z)

axs[1,0].plot(x, p(x), "r--")


# ==================================
# 4. Maize Farming Suitability
# ==================================

maize_months = []

for r in regions:
    count = sum(18 <= t <= 30 for t in temperature[r])
    maize_months.append(count)

axs[1,1].barh(regions, maize_months)

axs[1,1].set_title("Months Suitable for Maize Farming (18-30°C)")
axs[1,1].set_xlabel("Number of Suitable Months")

plt.tight_layout()
plt.show()