import matplotlib.pyplot as plt

x = [2021,2022,2023,2024,2025]
y = [20,40,60,80,110]

bars = plt.bar(x, y, color='#005B7E')

# Add data labels on top of bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2.0, height, f'$ {height}', ha='center', va='bottom', color='black')
    
# plt.xticks([])  # Hide X ticks / axis
# plt.yticks([])  # Hide Y ticks / axis
    
plt.title("Sale Amount by Year")
plt.xlabel("Year", )
plt.ylabel("Sale_Amount")
# plt.gca().get_xaxis().set_visible(False)
plt.gca().get_yaxis().set_visible(False)
plt.show()
