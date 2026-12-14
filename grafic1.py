import numpy as np
import matplotlib.pyplot as plt

x = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])  
y1 = 2*x + 1
y2 = 3 * x ** 0.5 + 2
y3 = 1.5 * np.sin(x) + 3
y4 = 2 * np.sin(x) + 1.5
plt.figure(figsize=(10, 6))

plt.subplot(2, 2, 1)
plt.plot(x, y1, color = 'red', marker='^')
plt.xlabel('х')
plt.ylabel("y1")
plt.grid()
plt.legend(["y = 2x + 1"], loc="center right")

plt.subplot(2, 2, 2)
plt.plot(x, y2, color = 'green', marker='o')
plt.xlabel('х')
plt.ylabel("y2") 
plt.grid() 
plt.legend(["y = 3x^0.5 + 2 "], loc = "center right")

plt.subplot(2, 2, 3)
plt.plot(x, y3, color = 'blue', marker='+')
plt.xlabel('х') 
plt.ylabel("y3") 
plt.grid() 
plt.legend(["y = 1.5*sin(x) + 3"], loc = "center right")

plt.subplot(2, 2, 4)
plt.plot(x, y4, color = 'blue', marker='*')
plt.xlabel('х') 
plt.ylabel("y4") 
plt.grid() 
plt.legend(["y = 2*sin(x) + 1.5"], loc = "center right")

plt.show()
