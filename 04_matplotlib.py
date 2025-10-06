import matplotlib.pyplot as plt

x = [2021,2022,2023,2024,2025]
y = [20,40,60,80,110]

plt.plot(x, y, marker='o', color='#005B7E', linestyle='-', markersize=5, label='Sale_Amt')
plt.gca().get_yaxis().set_visible(False)
plt.title("Sale Amount by Year")
plt.xlabel("Year")
plt.ylabel("Sale_Amount")
plt.grid(visible=False)
plt.legend()
plt.show()
