# -*- coding: utf-8 -*-
"""Code THAM KHAO cua Bài 23 — dung chung cho build_hinh.py va build_notebook.py."""

URL = "https://vuongndlst.github.io/ml-level1/du-lieu/water_potability.csv"

DOC = '''import pandas as pd
import matplotlib.pyplot as plt
URL = "%s"
df = pd.read_csv(URL)
df.head()''' % URL

LAM_SACH = '''print(df.shape)
print("Dong trung:", df.duplicated().sum())
print("O trong moi cot:"); print(df.isnull().sum()[df.isnull().sum() > 0])
print(df["Potability"].value_counts())
print(df[["ph", "Solids", "Sulfate"]].describe().round(1))
from sklearn.model_selection import train_test_split
X, y = df.drop(columns="Potability"), df["Potability"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
# Dien o trong bang TRUNG VI cua tap huan luyen (khong nhin tap kiem tra - Bai 7, 12)
trung_vi = X_train.median()
X_train, X_test = X_train.fillna(trung_vi), X_test.fillna(trung_vi)
print("Con o trong:", X_train.isnull().sum().sum(), X_test.isnull().sum().sum())'''

EDA = '''fig, ax = plt.subplots(1, 2, figsize=(11, 4))
df.boxplot(column="ph", by="Potability", ax=ax[0])
df.boxplot(column="Sulfate", by="Potability", ax=ax[1])
plt.show()
print(df.groupby("Potability")[["ph", "Sulfate", "Solids", "Hardness"]].median().round(1))
he_so = df.drop(columns="Potability").corrwith(df["Potability"]).round(3)
print(he_so)
uong = df[df["Potability"] == 1]
ngoai = ((uong["ph"] < 6.5) | (uong["ph"] > 8.5)).mean() * 100
print("Mau ghi uong duoc co pH ngoai 6,5 - 8,5 (chuan WHO): %.1f%%" % ngoai)'''

MODEL = '''from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
moc = (y_test == 0).mean() * 100
print("Moc luon doan khong uong duoc: %.1f%%" % moc)
cay = DecisionTreeClassifier(max_depth=5, random_state=42).fit(X_train, y_train)
print("Cay sau 5: %.1f%%" % (cay.score(X_test, y_test) * 100))
rung = RandomForestClassifier(n_estimators=200, random_state=42).fit(X_train, y_train)
print("Rung 200 cay: train %.1f%% | test %.1f%%" % (rung.score(X_train, y_train) * 100, rung.score(X_test, y_test) * 100))'''

DANH_GIA = '''du_doan = rung.predict(X_test)
cm = confusion_matrix(y_test, du_doan, labels=[1, 0])
print(cm)
print("Hang: that uong duoc / khong · Cot: doan uong duoc / khong")
print("Nuoc KHONG uong duoc bi doan la uong duoc:", cm[1, 0])
print(pd.Series(rung.feature_importances_, index=X.columns).sort_values(ascending=False).round(3))'''

MO_RONG = '''# Cach khac: bo han cac dong co o trong
d2 = df.dropna()
Xa, Xb, ya, yb = train_test_split(d2.drop(columns="Potability"), d2["Potability"], test_size=0.3,
                                  random_state=42, stratify=d2["Potability"])
r2 = RandomForestClassifier(n_estimators=200, random_state=42).fit(Xa, ya)
print("Bo dong thieu:", len(df), "->", len(d2), "dong | test %.1f%% | moc %.1f%%"
      % (r2.score(Xb, yb) * 100, (yb == 0).mean() * 100))'''
