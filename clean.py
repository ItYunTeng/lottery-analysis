import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import warnings
import numpy as np
from scipy.stats import chisquare
warnings.filterwarnings('ignore')

# 加载数据（假设已整理为CSV）
df = pd.read_csv('ssq_full_history.csv', parse_dates=['date'])
print(f"共加载 {len(df)} 期数据，时间跨度：{df['date'].min()} 至 {df['date'].max()}")

# 对红球排序（官方顺序无意义，按数值排）
red_cols = [f'red{i}' for i in range(1,7)]
df[red_cols] = np.sort(df[red_cols].values, axis=1)

# 合并红球为列表
df['red_set'] = df[red_cols].apply(lambda row: set(row), axis=1)
df['red_list'] = df[red_cols].apply(lambda row: list(row), axis=1)

# 统计所有红球出现次数
all_reds = df[red_cols].values.flatten()
red_counter = Counter(all_reds)
red_freq = [red_counter[i] for i in range(1,34)]

# 蓝球同理
blue_counter = Counter(df['blue'])
blue_freq = [blue_counter[i] for i in range(1,17)]

# 可视化

print(f"红球频次：均值={np.mean(red_freq):.1f}，标准差={np.std(red_freq):.1f}")
print(f"蓝球频次：均值={np.mean(blue_freq):.1f}，标准差={np.std(blue_freq):.1f}")



# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# 创建子图
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))

# ====== 红球频次 ======
x_red = list(range(1, 34))
y_red = red_freq

bars1 = ax1.bar(x_red, y_red, color='lightcoral', edgecolor='black')

# 找出最大值和最小值的位置
max_red_val = max(y_red)
min_red_val = min(y_red)
max_red_idx = y_red.index(max_red_val)
min_red_idx = y_red.index(min_red_val)

# 在柱子顶部标注数字（号码 + 频次）
for i, (bar, freq) in enumerate(zip(bars1, y_red)):
    if i == max_red_idx or i == min_red_idx:
        height = bar.get_height()
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            height + max(y_red) * 0.01,  # 略高于柱子
            f'#{x_red[i]}\n{freq}',
            ha='center', va='bottom', fontsize=9, fontweight='bold',
            color='darkred' if i == max_red_idx else 'navy'
        )

ax1.set_title('红球（1-33）出现频次', fontsize=14)
ax1.set_xlabel('红球号码')
ax1.set_ylabel('出现次数')
ax1.set_xticks(x_red)
ax1.grid(axis='y', linestyle='--', alpha=0.6)

# ====== 蓝球频次 ======
x_blue = list(range(1, 17))
y_blue = blue_freq

bars2 = ax2.bar(x_blue, y_blue, color='skyblue', edgecolor='black')

max_blue_val = max(y_blue)
min_blue_val = min(y_blue)
max_blue_idx = y_blue.index(max_blue_val)
min_blue_idx = y_blue.index(min_blue_val)

for i, (bar, freq) in enumerate(zip(bars2, y_blue)):
    if i == max_blue_idx or i == min_blue_idx:
        height = bar.get_height()
        ax2.text(
            bar.get_x() + bar.get_width() / 2,
            height + max(y_blue) * 0.01,
            f'#{x_blue[i]}\n{freq}',
            ha='center', va='bottom', fontsize=9, fontweight='bold',
            color='darkblue' if i == max_blue_idx else 'brown'
        )

ax2.set_title('蓝球（1-16）出现频次', fontsize=14)
ax2.set_xlabel('蓝球号码')
ax2.set_ylabel('出现次数')
ax2.set_xticks(x_blue)
ax2.grid(axis='y', linestyle='--', alpha=0.6)

plt.tight_layout()
plt.show()


# 红球卡方检验
red_obs = np.array(red_freq)
total_red = red_obs.sum()
expected_red = np.full(33, total_red / 33)  # 浮点，不取整！

chi2_red, p_red = chisquare(red_obs, f_exp=expected_red)

# 蓝球卡方检验
blue_obs = np.array(blue_freq)
total_blue = blue_obs.sum()
expected_blue = np.full(16, total_blue / 16)

chi2_blue, p_blue = chisquare(blue_obs, f_exp=expected_blue)

print(f"红球卡方检验: χ²={chi2_red:.2f}, p={p_red:.4f}")
print(f"蓝球卡方检验: χ²={chi2_blue:.2f}, p={p_blue:.4f}")


def get_skip_counts(df, ball_num, color='red'):
    skips = []
    current_skip = 0
    for idx, row in df.iterrows():
        if color == 'red':
            appeared = ball_num in row['red_list']
        else:
            appeared = (row['blue'] == ball_num)

        if appeared:
            if current_skip > 0:
                skips.append(current_skip)
            current_skip = 0
        else:
            current_skip += 1
    return skips


# 以红球01为例
skips_01 = get_skip_counts(df, 1, 'red')
print(f"红球01最长连续未出现：{max(skips_01)}期")
print(f"平均跳过期数：{np.mean(skips_01):.1f}期")