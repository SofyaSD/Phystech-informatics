import matplotlib.pyplot as plt

label = ['woman', 'man', 'children']
value = [40, 35, 25]

plt.pie(value, labels=label, autopct='%1.1f%%')
plt.title('People of the city')
plt.show()
