import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 加载数据（假设已整理为CSV）
df = pd.read_csv('ssq_full_history_500star.csv', parse_dates=['date'])
print(f"共加载 {len(df)} 期数据，时间跨度：{df['date'].min()} 至 {df['date'].max()}")

# 对红球排序（官方顺序无意义，按数值排）
red_cols = [f'red{i}' for i in range(1,7)]
df[red_cols] = np.sort(df[red_cols].values, axis=1)

# 合并红球为列表
df['red_set'] = df[red_cols].apply(lambda row: set(row), axis=1)
df['red_list'] = df[red_cols].apply(lambda row: list(row), axis=1)

# 生成4102期完全随机双色球
np.random.seed(2025)
sim_df = pd.DataFrame()
sim_reds = [np.sort(np.random.choice(range(1,34), 6, replace=False)) for _ in range(4102)]
sim_df[red_cols] = sim_reds
sim_df['blue'] = np.random.choice(range(1,17), size=4102)

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False
# 画最近100期走势图对比
fig, axes = plt.subplots(2, 1, figsize=(16, 8))

# 真实
recent_real = df.tail(100)
real_matrix = np.zeros((100, 33))
for i, (_, row) in enumerate(recent_real.iterrows()):
    for ball in row['red_list']:
        real_matrix[i, ball-1] = 1

# 随机
recent_sim = sim_df.tail(100)
sim_matrix = np.zeros((100, 33))
for i, (_, row) in enumerate(recent_sim.iterrows()):
    for ball in row:
        sim_matrix[i, ball-1] = 1

axes[0].imshow(real_matrix.T, cmap='Reds', aspect='auto')
axes[0].set_title('真实双色球红球走势图（最近100期）', fontsize=14)
axes[0].set_ylabel('号码')

axes[1].imshow(sim_matrix.T, cmap='Reds', aspect='auto')
axes[1].set_title('完全随机生成的“走势图”（最近100期）', fontsize=14)
axes[1].set_ylabel('号码')

plt.tight_layout()
plt.show()