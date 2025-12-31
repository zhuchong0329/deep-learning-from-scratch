# coding: utf-8
import numpy as np
import matplotlib.pyplot as plt


def sigmoid(x):
    return 1 / (1 + np.exp(-x))


def ReLU(x):
    return np.maximum(0, x)


def tanh(x):
    return np.tanh(x)
    
input_data = np.random.randn(1000, 100)  # 1000个数据
node_num = 100  # 各隐藏层的节点（神经元）数
hidden_layer_size = 5  # 隐藏层有5层
activations = {}  # 激活值的结果保存在这里
weights = {}  # 权重参数的结果保存在这里

x = input_data

for i in range(hidden_layer_size):
    if i != 0:
        x = activations[i-1]

    # 改变初始值进行实验！
    w = np.random.randn(node_num, node_num) * 1
    # w = np.random.randn(node_num, node_num) * 0.01
    # w = np.random.randn(node_num, node_num) * np.sqrt(1.0 / node_num)
    # w = np.random.randn(node_num, node_num) * np.sqrt(2.0 / node_num)

    weights[i] = w  # 保存权重参数
    a = np.dot(x, w)

    # 将激活函数的种类也改变，来进行实验！
    z = sigmoid(a)
    # z = ReLU(a)
    # z = tanh(a)

    activations[i] = z

# 绘制激活值直方图
plt.figure(figsize=(12, 4))
for i, a in activations.items():
    plt.subplot(1, len(activations), i+1)
    plt.title('Activation Layer ' + str(i+1))
    if i != 0: plt.yticks([], [])
    plt.hist(a.flatten(), 30, range=(0,1))
plt.tight_layout()
plt.show()

# 绘制权重参数直方图
plt.figure(figsize=(12, 4))
for i, w in weights.items():
    plt.subplot(1, len(weights), i+1)
    plt.title('Weight Init Layer ' + str(i+1) + ' (std=1)')
    if i != 0: plt.yticks([], [])
    plt.hist(w.flatten(), 30)
plt.tight_layout()
plt.show()