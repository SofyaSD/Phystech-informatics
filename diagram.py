import matplotlib.pyplot as plt

x = ['H2O2', 'Hg(NO3)2', 'AgNO3', 'NaClO']
y = [100, 85, 90, 10]
plt.bar(x, y, label='Доля стерильныx семян')
plt.xlabel('Агент')
plt.ylabel('Доля стерильных семян')
plt.title('Эффективность стерилизующих агентов')
plt.legend()
plt.show()
