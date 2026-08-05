---
layout: default
title: "البيانات والأكواد"
parent: "الرئيسية (عربي)"
nav_order: 4
permalink: /ar/datasets/
---

# مجموعات البيانات والأكواد البرمجية

## نظرة عامة

لضمان الشفافية العلمية وقابلية إعادة إنتاج الدراسة، فإن نماذج التعلم الآلي الموضحة في كتاب *"تطبيقات التعلم الآلي في جودة مياه خزان المركب النهائي في بسكرة، الجزائر"* مبنية باستخدام مكتبات قياسية ومفتوحة المصدر في لغتي Python (مثل Scikit-Learn و Pandas و NumPy) و R (مثل ggplot2 و caret).

فيما يلي ملخص لكود النمذجة متبوعًا بروابط تحميل قوالب البيانات الكيميائية الخام.

---

## كود نمذجة Python (انحدار الغابات العشوائية)

يوضح قالب كود Python التالي كيفية معايرة نموذج **انحدار الغابات العشوائية (Random Forest Regression)** باستخدام معايير الإدخال الهيدروكيميائية للتنبؤ بمؤشر جودة المياه الجوفية (GWQI).

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

# تحميل مجموعة البيانات الهيدروكيميائية
data = pd.read_csv("data/biskra_water_quality_template.csv")

# اختيار الميزات البيئية
features = ['pH', 'EC', 'Ca', 'Mg', 'Na', 'Cl', 'SO4', 'HCO3']
target = 'GWQI'

X = data[features]
y = data[target]

# تقسيم البيانات (80% تدريب، 20% اختبار)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# إنشاء وتدريب النموذج
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

# توقع جودة المياه
y_pred = rf_model.predict(X_test)

# حساب معايير الدقة
r2 = r2_score(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print(f"Random Forest Model Performance:")
print(f"R² Score: {r2:.4f}")
print(f"RMSE: {rmse:.4f}")
```

---

## قوالب مجموعات البيانات ومصادرها

يمكن تصفح وتحميل قوالب البيانات المستخدمة في الكتاب مباشرة من المجلد `/data` المحلي:

* **[biskra_water_quality_template.csv]({{ "/data/biskra_water_quality_template.csv" | relative_url }})**
  قالب يمثل القياسات الهيدروكيميائية لآبار مياه بسكرة.
* **[modeling_coordinates.csv]({{ "/data/modeling_coordinates.csv" | relative_url }})**
  الإحداثيات المكانية للآبار الـ 85 التي تم فحصها كيميائياً في خزان المركب النهائي.
