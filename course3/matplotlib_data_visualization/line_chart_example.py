import matplotlib.pyplot as plt

with open("data.txt") as file:
    data = [float(item.strip()) for item in file.readlines()]

plt.figure(figsize=(10, 6))
plt.plot(data, marker='o', linestyle='-', color='b')
plt.title('data from text file')
plt.xlabel('index')
plt.ylabel('value')
plt.grid(True)
plt.tight_layout()
plt.show()
