from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 加载数据（假设已整理为CSV）
df = pd.read_csv('ssq_full_history_500star.csv', parse_dates=['date'])
print(f"共加载 {len(df)} 期数据，时间跨度：{df['date'].min()} 至 {df['date'].max()}")

# 对红球排序（官方顺序无意义，按数值排）
red_cols = [f'red{i}' for i in range(1, 7)]
df[red_cols] = np.sort(df[red_cols].values, axis=1)

# 合并红球为列表
df['red_set'] = df[red_cols].apply(lambda row: set(row), axis=1)
df['red_list'] = df[red_cols].apply(lambda row: list(row), axis=1)


def build_features(df, target_ball=1, lookback=10):
    X, y = [], []
    for i in range(lookback, len(df)):
        feature = [int(target_ball in df.iloc[i - j]['red_list']) for j in range(1, lookback + 1)]
        X.append(feature)
        y.append(int(target_ball in df.iloc[i]['red_list']))
    return np.array(X), np.array(y)


X, y = build_features(df, target_ball=1, lookback=10)
split = -600  # 最后600期测试
X_train, X_test = X[:split], X[split:]
y_train, y_test = y[:split], y[split:]

model = XGBClassifier(random_state=42)
model.fit(X_train, y_train)

acc = accuracy_score(y_test, model.predict(X_test))
baseline = 1 - y_test.mean()

print(f"XGBoost准确率：{acc:.4f}")
print(f"瞎猜（总猜不出现）准确率：{baseline:.4f}")
