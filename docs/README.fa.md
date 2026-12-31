<div align="center">

<img src="../assets/readme/hero-ecg-banner.svg" alt="تشخیص آلارم واقعی و کاذب تاکی‌کاردی بطنی روی VTaC v1.1" width="100%"/>

<br/>

<p align="center">
  <a href="../README.md"><img src="https://img.shields.io/badge/Language-English-38bdf8?style=for-the-badge&labelColor=0a1120" alt="English README"/></a>
  <img src="https://img.shields.io/badge/زبان-فارسی_(فعال)-10f5a0?style=for-the-badge&labelColor=0a1120" alt="Persian Active"/>
  <img src="https://img.shields.io/badge/Test_AUC-0.899_(RF%2BSMOTE)-10f5a0?style=for-the-badge&labelColor=0a1120" alt="Test AUC 0.899"/>
  <img src="https://img.shields.io/badge/Data_Leakage-ZERO-fbbf24?style=for-the-badge&labelColor=0a1120" alt="Zero Data Leakage"/>
</p>

</div>

<div dir="rtl">

## معرفی کوتاه پروژه

در بخش مراقبت‌های ویژه (`ICU`)، حدود **۷۱.۴٪** (`3,596` از `5,037`) از آلارم‌های تاکی‌کاردی بطنی (`VT`) **کاذب** هستند و باعث خستگی کادر درمان از آلارم می‌شوند. در این پروژه با استفاده از سیگنال‌های **فقط قبل از لحظه آلارم (`t ≤ 300 s`)** از دیتاست رسمی **`VTaC v1.1`** (شامل ۴ کانال `II`، `V`، `PLETH` و `ABP`)، آلارم واقعی (`1`) را از آلارم کاذب (`0`) تفکیک می‌کنیم — با **صفر بیمار مشترک** بین `train`، `val` و `test`.

---

<img src="../assets/readme/animated-divider.svg" alt="" width="100%"/>

## 📊 نتایج نهایی روی داده `test` قفل‌شده (`482` رویداد، `226` بیمار)

<p align="center">
  <img src="../assets/readme/metrics-showcase.svg" alt="داشبورد متحرک نتایج نهایی روی داده test" width="100%"/>
</p>

همه پیش‌پردازش‌ها (`Imputer`, `Scaler`, `SMOTE`) فقط روی `train` (`4,060`) فیت شدند. آستانه‌های حساسیت بالا و `ccp_alpha` (`0.003341`، عمق `10`، `33` برگ) فقط روی `val` (`495`) انتخاب شدند و داده رسمی `test` (`137` واقعی و `345` کاذب) فقط **یک بار** ارزیابی شد.

### الف) آستانه پیش‌فرض (`0.50`)

<table>
  <thead>
    <tr>
      <th align="right">مدل</th>
      <th align="center">AUC</th>
      <th align="center">دقت کل</th>
      <th align="center">حساسیت</th>
      <th align="center">ویژگی</th>
      <th align="center">F1</th>
      <th align="center">ماتریس ۲×۲</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="right"><b>RF + SMOTE ★</b></td>
      <td align="center"><b>0.899</b></td>
      <td align="center"><b>84.9%</b><br/><sub>409/482</sub></td>
      <td align="center">68.6%<br/><sub>94/137</sub></td>
      <td align="center">91.3%<br/><sub>315/345</sub></td>
      <td align="center"><b>0.720</b><br/><sub>Prec 75.8%</sub></td>
      <td align="center"><sub>TP 94 · TN 315<br/>FP 30 · FN 43</sub></td>
    </tr>
    <tr>
      <td align="right"><code>RF</code></td>
      <td align="center">0.892</td>
      <td align="center">82.4%<br/><sub>397/482</sub></td>
      <td align="center">48.9%<br/><sub>67/137</sub></td>
      <td align="center"><b>95.7%</b><br/><sub>330/345</sub></td>
      <td align="center">0.612<br/><sub>Prec 81.7%</sub></td>
      <td align="center"><sub>TP 67 · TN 330<br/>FP 15 · FN 70</sub></td>
    </tr>
    <tr>
      <td align="right"><code>LR</code></td>
      <td align="center">0.825</td>
      <td align="center">77.4%<br/><sub>373/482</sub></td>
      <td align="center">43.1%<br/><sub>59/137</sub></td>
      <td align="center">91.0%<br/><sub>314/345</sub></td>
      <td align="center">0.520<br/><sub>Prec 65.6%</sub></td>
      <td align="center"><sub>TP 59 · TN 314<br/>FP 31 · FN 78</sub></td>
    </tr>
    <tr>
      <td align="right"><code>LR + SMOTE</code></td>
      <td align="center">0.817</td>
      <td align="center">74.3%<br/><sub>358/482</sub></td>
      <td align="center"><b>79.6%</b><br/><sub>109/137</sub></td>
      <td align="center">72.2%<br/><sub>249/345</sub></td>
      <td align="center">0.637<br/><sub>Prec 53.2%</sub></td>
      <td align="center"><sub>TP 109 · TN 249<br/>FP 96 · FN 28</sub></td>
    </tr>
    <tr>
      <td align="right"><code>Entropy DT (CCP)</code></td>
      <td align="center">0.716</td>
      <td align="center">73.9%<br/><sub>356/482</sub></td>
      <td align="center">52.6%<br/><sub>72/137</sub></td>
      <td align="center">82.3%<br/><sub>284/345</sub></td>
      <td align="center">0.533<br/><sub>Prec 54.1%</sub></td>
      <td align="center"><sub>TP 72 · TN 284<br/>FP 61 · FN 65</sub></td>
    </tr>
  </tbody>
</table>

### ب) حالت ایمنی بالینی (آستانه انتخاب‌شده فقط روی `val` برای حساسیت `≥ 90%`)

<table>
  <thead>
    <tr>
      <th align="right">مدل (آستانه <code>val</code>)</th>
      <th align="center">AUC</th>
      <th align="center">دقت کل</th>
      <th align="center">حساسیت</th>
      <th align="center">ویژگی</th>
      <th align="center">F1</th>
      <th align="center">ماتریس ۲×۲</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="right"><b>RF ★</b><br/><sub>thr = 0.25</sub></td>
      <td align="center">0.892</td>
      <td align="center"><b>72.6%</b><br/><sub>350/482</sub></td>
      <td align="center">92.0%<br/><sub>126/137</sub></td>
      <td align="center"><b>64.9%</b><br/><sub>224/345</sub></td>
      <td align="center"><b>0.656</b><br/><sub>Prec 51.0%</sub></td>
      <td align="center"><sub>TP 126 · TN 224<br/>FP 121 · FN 11</sub></td>
    </tr>
    <tr>
      <td align="right"><code>RF + SMOTE</code><br/><sub>thr = 0.30</sub></td>
      <td align="center"><b>0.899</b></td>
      <td align="center">71.6%<br/><sub>345/482</sub></td>
      <td align="center">91.2%<br/><sub>125/137</sub></td>
      <td align="center">63.8%<br/><sub>220/345</sub></td>
      <td align="center">0.646<br/><sub>Prec 50.0%</sub></td>
      <td align="center"><sub>TP 125 · TN 220<br/>FP 125 · FN 12</sub></td>
    </tr>
    <tr>
      <td align="right"><code>LR + SMOTE</code><br/><sub>thr = 0.30</sub></td>
      <td align="center">0.817</td>
      <td align="center">60.4%<br/><sub>291/482</sub></td>
      <td align="center">92.7%<br/><sub>127/137</sub></td>
      <td align="center">47.5%<br/><sub>164/345</sub></td>
      <td align="center">0.571<br/><sub>Prec 41.2%</sub></td>
      <td align="center"><sub>TP 127 · TN 164<br/>FP 181 · FN 10</sub></td>
    </tr>
    <tr>
      <td align="right"><code>LR</code><br/><sub>thr = 0.15</sub></td>
      <td align="center">0.825</td>
      <td align="center">58.9%<br/><sub>284/482</sub></td>
      <td align="center"><b>96.4%</b><br/><sub>132/137</sub></td>
      <td align="center">44.1%<br/><sub>152/345</sub></td>
      <td align="center">0.571<br/><sub>Prec 40.6%</sub></td>
      <td align="center"><sub>TP 132 · TN 152<br/>FP 193 · FN 5</sub></td>
    </tr>
    <tr>
      <td align="right"><code>Entropy DT (CCP)</code><br/><sub>thr = 0.10</sub></td>
      <td align="center">0.716</td>
      <td align="center">51.5%<br/><sub>248/482</sub></td>
      <td align="center">80.3%<br/><sub>110/137</sub></td>
      <td align="center">40.0%<br/><sub>138/345</sub></td>
      <td align="center">0.485<br/><sub>Prec 34.7%</sub></td>
      <td align="center"><sub>TP 110 · TN 138<br/>FP 207 · FN 27</sub></td>
    </tr>
  </tbody>
</table>

---

<img src="../assets/readme/animated-divider.svg" alt="" width="100%"/>

## ⚡ جریان اجرای پروژه و دیتاست

<p align="center">
  <img src="../assets/readme/pipeline-flow.svg" alt="مراحل اجرای پروژه بدون نشت داده" width="100%"/>
</p>

<p align="center">
  <img src="../assets/readme/dataset-split-pulse.svg" alt="تقسیم بیماران و پوشش کانال‌ها در VTaC v1.1" width="100%"/>
</p>

---

## 🌳 درخت تصمیم آنتروپی ۱٬۰۰۰ باره با هرس `CCP`

<p align="center">
  <img src="../assets/readme/tree-features-pulse.svg" alt="ویژگی‌های برتر سطوح ۱ تا ۳ درخت تصمیم" width="100%"/>
</p>

<table>
  <thead>
    <tr>
      <th align="right">معیار</th>
      <th align="center">بدون جایگذاری<br/><sub>mean ± 1.96×std</sub></th>
      <th align="center">با جایگذاری (بوت‌استرپ)<br/><sub>mean ± 1.96×std</sub></th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="right"><b>AUC</b></td><td align="center"><b>0.7331 ± 0.0805</b></td><td align="center">0.6953 ± 0.1347</td></tr>
    <tr><td align="right"><b>دقت کل (Accuracy)</b></td><td align="center"><b>0.7413 ± 0.0408</b></td><td align="center">0.7302 ± 0.0325</td></tr>
    <tr><td align="right"><b>حساسیت (Sensitivity)</b></td><td align="center"><b>0.4593 ± 0.1877</b></td><td align="center">0.4015 ± 0.2979</td></tr>
    <tr><td align="right"><b>ویژگی (Specificity)</b></td><td align="center">0.8549 ± 0.0765</td><td align="center"><b>0.8630 ± 0.1147</b></td></tr>
    <tr><td align="right"><b>F1-score</b></td><td align="center"><b>0.4968 ± 0.1584</b></td><td align="center">0.4364 ± 0.2957</td></tr>
  </tbody>
</table>

*(دقت: مقدار `±` در جدول برابر `1.96 × std` است، نه واریانس.)*

---

## 📚 فهرست داکیومنت‌های فارسی قدم‌به‌قدم

<table>
  <thead>
    <tr>
      <th align="right">بخش</th>
      <th align="right">راهنما</th>
      <th align="right">محتوا</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="right">دیتاست</td><td align="right"><a href="DATASET_GUIDE_FA.md">DATASET_GUIDE_FA.md</a></td><td align="right">ساختار ساده <code>VTaC v1.1</code> و تقسیم بیماران</td></tr>
    <tr><td align="right">تبدیل سیگنال</td><td align="right"><a href="FEATURE_EXTRACTION_GUIDE_FA.md">FEATURE_EXTRACTION_GUIDE_FA.md</a></td><td align="right">معرفی هر ۷۸ ستون با ۳ مثال واقعی</td></tr>
    <tr><td align="right">مدل‌های پایه و SMOTE</td><td align="right"><a href="BASELINES_AND_SMOTE_GUIDE_FA.md">BASELINES_AND_SMOTE_GUIDE_FA.md</a></td><td align="right"><code>LR</code>، <code>RF</code>، تغییر آستانه، <code>SMOTE</code> و ۳ مثال از <code>val</code></td></tr>
    <tr><td align="right">درخت تصمیم ۱٬۰۰۰ باره</td><td align="right"><a href="CCP_TREE_1000_GUIDE_FA.md">CCP_TREE_1000_GUIDE_FA.md</a></td><td align="right">هرس <code>CCP</code>، بدون/با جایگذاری و هیستوگرام سطوح ۱ تا ۳</td></tr>
    <tr><td align="right">ارزیابی نهایی</td><td align="right"><a href="FINAL_TEST_COMPARISON_FA.md">FINAL_TEST_COMPARISON_FA.md</a></td><td align="right">مقایسه هر ۵ مدل روی <code>test</code> قفل‌شده با ۳ مثال واقعی</td></tr>
    <tr><td align="right">مقالات مرجع</td><td align="right"><a href="papers_fa/README.md">papers_fa/README.md</a></td><td align="right">ترجمه و خلاصه فارسی ۴ مقاله مرجع</td></tr>
  </tbody>
</table>

<p align="center">
  <a href="../README.md"><b>🇬🇧 بازگشت به نسخه انگلیسی README.md</b></a>
</p>

</div>

<p align="center">
  <img src="../assets/readme/footer-wave.svg" alt="فوتر موجی متحرک" width="100%"/>
</p>
