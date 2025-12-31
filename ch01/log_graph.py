# coding: utf-8
import numpy as np
import matplotlib.pyplot as plt

# 生成数据（log函数在x>0时才有定义）
x = np.arange(0.001, 10, 0.01)  # 从0.001开始，避免log(0)
y = -np.log(x)

# 绘制图形
plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('log(x)')
plt.title('Graph of y = log(x)')
plt.grid(True)
plt.show()