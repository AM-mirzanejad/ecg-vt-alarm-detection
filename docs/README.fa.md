<div align="center">

<img src="../assets/readme/hero-ecg-banner.svg" alt="تشخیص آلارم واقعی و کاذب تاکی‌کاردی بطنی روی VTaC v1.1" width="100%"/>

<br/>

<p align="center">
  <a href="../README.md"><img src="https://img.shields.io/badge/Language-English-38bdf8?style=for-the-badge&labelColor=0a1120" alt="English README"/></a>
  <img src="../assets/readme/badge-lang-fa-active.png" alt="زبان فارسی (فعال)" height="28"/>
  <a href="https://am-mirzanejad.github.io/ecg-vt-alarm-detection/"><img src="https://img.shields.io/badge/Live_Lab-Interactive_Demo-22d3ee?style=for-the-badge&labelColor=0a1120" alt="آزمایشگاه تعاملی زنده"/></a>
  <img src="https://img.shields.io/badge/Test_AUC-0.899-10f5a0?style=for-the-badge&labelColor=0a1120" alt="Test AUC 0.899"/>
  <img src="https://img.shields.io/badge/Clinical_Sens-92.0%25-ff4d6d?style=for-the-badge&labelColor=0a1120" alt="Clinical Sensitivity 92.0%"/>
  <img src="https://img.shields.io/badge/Leakage-ZERO-fbbf24?style=for-the-badge&labelColor=0a1120" alt="Zero Data Leakage"/>
</p>

<!-- RTL Quick Jump Navigation -->
<p align="center" dir="rtl">
  <a href="https://am-mirzanejad.github.io/ecg-vt-alarm-detection/"><b>🖥️ آزمایشگاه زنده</b></a> &nbsp;·&nbsp;
  <a href="https://am-mirzanejad.github.io/ecg-vt-alarm-detection/presentation.html"><b>🎤 ارائه تعاملی</b></a> &nbsp;·&nbsp;
  <a href="#-نتایج-نهایی-روی-داده-test-قفل‌شده-۴۸۲-رویداد-۲۲۶-بیمار"><b>📊 نتایج نهایی</b></a> &nbsp;·&nbsp;
  <a href="#-جریان-اجرای-پروژه-و-دیتاست"><b>⚡ معماری و دیتاست</b></a> &nbsp;·&nbsp;
  <a href="#-درخت-تصمیم-آنتروپی-۱۰۰۰-باره-با-هرس-ccp"><b>🌳 درخت ۱٬۰۰۰ باره</b></a> &nbsp;·&nbsp;
  <a href="#-نمودارهای-نهایی"><b>📈 نمودارها</b></a> &nbsp;·&nbsp;
  <a href="#-فهرست-داکیومنت‌های-فارسی-قدم‌به‌قدم"><b>📚 داکیومنت‌ها</b></a>
</p>

</div>

<div dir="rtl">

<h2 dir="rtl">معرفی کوتاه پروژه</h2>

<p dir="rtl">در بخش مراقبت‌های ویژه (<span dir="ltr"><code>ICU</code></span>)، حدود <b>۷۱.۴٪</b> (۳٬۵۹۶ از ۵٬۰۳۷) از آلارم‌های «تاکی‌کاردی بطنی» (<span dir="ltr"><code>VT</code></span>) <b>کاذب</b> هستند و باعث خستگی کادر درمان از آلارم می‌شوند. در این پروژه با استفاده از سیگنال‌های <b>فقط قبل از لحظه آلارم (<span dir="ltr"><code>t ≤ 300 s</code></span>)</b> از دیتاست رسمی <span dir="ltr"><code>VTaC v1.1</code></span> (شامل ۴ کانال <span dir="ltr"><code>II</code></span>، <span dir="ltr"><code>V</code></span>، <span dir="ltr"><code>PLETH</code></span> و <span dir="ltr"><code>ABP</code></span>)، آلارم واقعی (<span dir="ltr"><code>1</code></span>) از آلارم کاذب (<span dir="ltr"><code>0</code></span>) تفکیک می‌شود؛ با <b>صفر بیمار مشترک</b> بین <span dir="ltr"><code>train</code></span>، <span dir="ltr"><code>val</code></span> و <span dir="ltr"><code>test</code></span>.</p>

<img src="../assets/readme/animated-divider.svg" alt="" width="100%"/>

<h2 dir="rtl">📊 نتایج نهایی روی داده <code>test</code> قفل‌شده (۴۸۲ رویداد، ۲۲۶ بیمار)</h2>

<p align="center">
  <img src="../assets/readme/metrics-showcase.svg" alt="داشبورد متحرک نتایج نهایی روی داده test" width="100%"/>
</p>

<p dir="rtl">همه پیش‌پردازش‌ها (<span dir="ltr"><code>Imputer</code></span>، <span dir="ltr"><code>Scaler</code></span> و <span dir="ltr"><code>SMOTE</code></span>) فقط روی <span dir="ltr"><code>train</code></span> (۴٬۰۶۰ رویداد) فیت شدند. آستانه‌های حساسیت بالا و <span dir="ltr"><code>ccp_alpha</code></span> (برابر <span dir="ltr"><code>0.003341</code></span>، عمق ۱۰، ۳۳ برگ) فقط روی <span dir="ltr"><code>val</code></span> (۴۹۵ رویداد) انتخاب شدند و داده رسمی <span dir="ltr"><code>test</code></span> (۱۳۷ واقعی و ۳۴۵ کاذب) فقط <b>یک بار</b> ارزیابی شد.</p>

<h3 dir="rtl">الف) آستانه پیش‌فرض (<span dir="ltr"><code>0.50</code></span>)</h3>

<table dir="rtl" width="100%">
  <thead>
    <tr>
      <th align="right" width="22%">مدل</th>
      <th align="center" width="10%">AUC</th>
      <th align="center" width="13%">دقت کل</th>
      <th align="center" width="13%">حساسیت</th>
      <th align="center" width="13%">ویژگی</th>
      <th align="center" width="12%">F1 / Prec</th>
      <th align="center" width="17%">ماتریس ۲×۲</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="right"><span dir="ltr"><b>RF + SMOTE ★</b></span></td>
      <td align="center"><span dir="ltr"><b>0.8992</b></span></td>
      <td align="center"><span dir="ltr"><b>84.9%</b></span><br/><sub><span dir="ltr">409/482</span></sub></td>
      <td align="center"><span dir="ltr">68.6%</span><br/><sub><span dir="ltr">94/137</span></sub></td>
      <td align="center"><span dir="ltr">91.3%</span><br/><sub><span dir="ltr">315/345</span></sub></td>
      <td align="center"><span dir="ltr"><b>0.720</b></span><br/><sub><span dir="ltr">P: 75.8%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 94 · TN 315<br/>FP 30 · FN 43</span></sub></td>
    </tr>
    <tr>
      <td align="right"><span dir="ltr"><code>RF</code></span></td>
      <td align="center"><span dir="ltr">0.8920</span></td>
      <td align="center"><span dir="ltr">82.4%</span><br/><sub><span dir="ltr">397/482</span></sub></td>
      <td align="center"><span dir="ltr">48.9%</span><br/><sub><span dir="ltr">67/137</span></sub></td>
      <td align="center"><span dir="ltr"><b>95.7%</b></span><br/><sub><span dir="ltr">330/345</span></sub></td>
      <td align="center"><span dir="ltr">0.612</span><br/><sub><span dir="ltr">P: 81.7%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 67 · TN 330<br/>FP 15 · FN 70</span></sub></td>
    </tr>
    <tr>
      <td align="right"><span dir="ltr"><code>LR</code></span></td>
      <td align="center"><span dir="ltr">0.8255</span></td>
      <td align="center"><span dir="ltr">77.4%</span><br/><sub><span dir="ltr">373/482</span></sub></td>
      <td align="center"><span dir="ltr">43.1%</span><br/><sub><span dir="ltr">59/137</span></sub></td>
      <td align="center"><span dir="ltr">91.0%</span><br/><sub><span dir="ltr">314/345</span></sub></td>
      <td align="center"><span dir="ltr">0.520</span><br/><sub><span dir="ltr">P: 65.6%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 59 · TN 314<br/>FP 31 · FN 78</span></sub></td>
    </tr>
    <tr>
      <td align="right"><span dir="ltr"><code>LR + SMOTE</code></span></td>
      <td align="center"><span dir="ltr">0.8175</span></td>
      <td align="center"><span dir="ltr">74.3%</span><br/><sub><span dir="ltr">358/482</span></sub></td>
      <td align="center"><span dir="ltr"><b>79.6%</b></span><br/><sub><span dir="ltr">109/137</span></sub></td>
      <td align="center"><span dir="ltr">72.2%</span><br/><sub><span dir="ltr">249/345</span></sub></td>
      <td align="center"><span dir="ltr">0.637</span><br/><sub><span dir="ltr">P: 53.2%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 109 · TN 249<br/>FP 96 · FN 28</span></sub></td>
    </tr>
    <tr>
      <td align="right"><span dir="ltr"><code>Entropy DT (CCP)</code></span></td>
      <td align="center"><span dir="ltr">0.7162</span></td>
      <td align="center"><span dir="ltr">73.9%</span><br/><sub><span dir="ltr">356/482</span></sub></td>
      <td align="center"><span dir="ltr">52.6%</span><br/><sub><span dir="ltr">72/137</span></sub></td>
      <td align="center"><span dir="ltr">82.3%</span><br/><sub><span dir="ltr">284/345</span></sub></td>
      <td align="center"><span dir="ltr">0.533</span><br/><sub><span dir="ltr">P: 54.1%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 72 · TN 284<br/>FP 61 · FN 65</span></sub></td>
    </tr>
  </tbody>
</table>

<h3 dir="rtl">ب) حالت ایمنی بالینی (آستانه انتخاب‌شده فقط روی <span dir="ltr"><code>val</code></span> برای حساسیت <span dir="ltr"><code>≥ 90%</code></span>)</h3>

<table dir="rtl" width="100%">
  <thead>
    <tr>
      <th align="right" width="22%">مدل (آستانه <span dir="ltr"><code>val</code></span>)</th>
      <th align="center" width="10%">AUC</th>
      <th align="center" width="13%">دقت کل</th>
      <th align="center" width="13%">حساسیت</th>
      <th align="center" width="13%">ویژگی</th>
      <th align="center" width="12%">F1 / Prec</th>
      <th align="center" width="17%">ماتریس ۲×۲</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="right"><span dir="ltr"><b>RF ★</b></span><br/><sub><span dir="ltr">thr = 0.25</span></sub></td>
      <td align="center"><span dir="ltr">0.8920</span></td>
      <td align="center"><span dir="ltr"><b>72.6%</b></span><br/><sub><span dir="ltr">350/482</span></sub></td>
      <td align="center"><span dir="ltr">92.0%</span><br/><sub><span dir="ltr">126/137</span></sub></td>
      <td align="center"><span dir="ltr"><b>64.9%</b></span><br/><sub><span dir="ltr">224/345</span></sub></td>
      <td align="center"><span dir="ltr"><b>0.656</b></span><br/><sub><span dir="ltr">P: 51.0%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 126 · TN 224<br/>FP 121 · FN 11</span></sub></td>
    </tr>
    <tr>
      <td align="right"><span dir="ltr"><code>RF + SMOTE</code></span><br/><sub><span dir="ltr">thr = 0.30</span></sub></td>
      <td align="center"><span dir="ltr"><b>0.8992</b></span></td>
      <td align="center"><span dir="ltr">71.6%</span><br/><sub><span dir="ltr">345/482</span></sub></td>
      <td align="center"><span dir="ltr">91.2%</span><br/><sub><span dir="ltr">125/137</span></sub></td>
      <td align="center"><span dir="ltr">63.8%</span><br/><sub><span dir="ltr">220/345</span></sub></td>
      <td align="center"><span dir="ltr">0.646</span><br/><sub><span dir="ltr">P: 50.0%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 125 · TN 220<br/>FP 125 · FN 12</span></sub></td>
    </tr>
    <tr>
      <td align="right"><span dir="ltr"><code>LR + SMOTE</code></span><br/><sub><span dir="ltr">thr = 0.30</span></sub></td>
      <td align="center"><span dir="ltr">0.8175</span></td>
      <td align="center"><span dir="ltr">60.4%</span><br/><sub><span dir="ltr">291/482</span></sub></td>
      <td align="center"><span dir="ltr">92.7%</span><br/><sub><span dir="ltr">127/137</span></sub></td>
      <td align="center"><span dir="ltr">47.5%</span><br/><sub><span dir="ltr">164/345</span></sub></td>
      <td align="center"><span dir="ltr">0.571</span><br/><sub><span dir="ltr">P: 41.2%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 127 · TN 164<br/>FP 181 · FN 10</span></sub></td>
    </tr>
    <tr>
      <td align="right"><span dir="ltr"><code>LR</code></span><br/><sub><span dir="ltr">thr = 0.15</span></sub></td>
      <td align="center"><span dir="ltr">0.8255</span></td>
      <td align="center"><span dir="ltr">58.9%</span><br/><sub><span dir="ltr">284/482</span></sub></td>
      <td align="center"><span dir="ltr"><b>96.4%</b></span><br/><sub><span dir="ltr">132/137</span></sub></td>
      <td align="center"><span dir="ltr">44.1%</span><br/><sub><span dir="ltr">152/345</span></sub></td>
      <td align="center"><span dir="ltr">0.571</span><br/><sub><span dir="ltr">P: 40.6%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 132 · TN 152<br/>FP 193 · FN 5</span></sub></td>
    </tr>
    <tr>
      <td align="right"><span dir="ltr"><code>Entropy DT (CCP)</code></span><br/><sub><span dir="ltr">thr = 0.10</span></sub></td>
      <td align="center"><span dir="ltr">0.7162</span></td>
      <td align="center"><span dir="ltr">51.5%</span><br/><sub><span dir="ltr">248/482</span></sub></td>
      <td align="center"><span dir="ltr">80.3%</span><br/><sub><span dir="ltr">110/137</span></sub></td>
      <td align="center"><span dir="ltr">40.0%</span><br/><sub><span dir="ltr">138/345</span></sub></td>
      <td align="center"><span dir="ltr">0.485</span><br/><sub><span dir="ltr">P: 34.7%</span></sub></td>
      <td align="center"><sub><span dir="ltr">TP 110 · TN 138<br/>FP 207 · FN 27</span></sub></td>
    </tr>
  </tbody>
</table>

<br/>
<img src="../assets/readme/animated-divider.svg" alt="" width="100%"/>

<h2 dir="rtl">⚡ جریان اجرای پروژه و دیتاست</h2>

<p align="center">
  <img src="../assets/readme/pipeline-flow.svg" alt="مراحل اجرای پروژه بدون نشت داده" width="100%"/>
</p>

<p align="center">
  <img src="../assets/readme/dataset-split-pulse.svg" alt="تقسیم بیماران و پوشش کانال‌ها در VTaC v1.1" width="100%"/>
</p>

<ul dir="rtl">
  <li><b>تفکیک زمانی دقیق:</b> فقط داده‌های قبل از ثانیه ۳۰۰ خوانده می‌شوند (بازه پایه ۰ تا ۲۴۰ و بازه آلارم ۲۷۰ تا ۳۰۰ ثانیه).</li>
  <li><b>ایزوله‌سازی بیماران:</b> هیچ بیماری به‌طور هم‌زمان در <span dir="ltr"><code>train</code></span> (۴٬۰۶۰)، <span dir="ltr"><code>val</code></span> (۴۹۵) و <span dir="ltr"><code>test</code></span> (۴۸۲) حضور ندارد.</li>
  <li><b>استخراج ویژگی:</b> فایل <span dir="ltr"><code>vtac_features.csv</code></span> با ۵٬۰۳۷ سطر و ۷۸ ستون در ۱۵.۲۸ ثانیه، با صفر خطا و صفر <span dir="ltr"><code>inf</code></span> ساخته شد.</li>
</ul>

<img src="../assets/readme/animated-divider.svg" alt="" width="100%"/>

<h2 dir="rtl">🌳 درخت تصمیم آنتروپی ۱٬۰۰۰ باره با هرس <code>CCP</code></h2>

<p align="center">
  <img src="../assets/readme/tree-features-pulse.svg" alt="ویژگی‌های برتر سطوح ۱ تا ۳ درخت تصمیم" width="100%"/>
</p>

<table dir="rtl" width="100%">
  <thead>
    <tr>
      <th align="right" width="34%">معیار</th>
      <th align="center" width="33%">بدون جایگذاری<br/><sub><span dir="ltr">mean ± 1.96×std</span></sub></th>
      <th align="center" width="33%">با جایگذاری (بوت‌استرپ)<br/><sub><span dir="ltr">mean ± 1.96×std</span></sub></th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="right"><b>AUC</b></td><td align="center"><span dir="ltr"><b>0.7331 ± 0.0805</b></span></td><td align="center"><span dir="ltr">0.6953 ± 0.1347</span></td></tr>
    <tr><td align="right"><b>دقت کل (<span dir="ltr">Accuracy</span>)</b></td><td align="center"><span dir="ltr"><b>0.7413 ± 0.0408</b></span></td><td align="center"><span dir="ltr">0.7302 ± 0.0325</span></td></tr>
    <tr><td align="right"><b>حساسیت (<span dir="ltr">Sensitivity</span>)</b></td><td align="center"><span dir="ltr"><b>0.4593 ± 0.1877</b></span></td><td align="center"><span dir="ltr">0.4015 ± 0.2979</span></td></tr>
    <tr><td align="right"><b>ویژگی (<span dir="ltr">Specificity</span>)</b></td><td align="center"><span dir="ltr">0.8549 ± 0.0765</span></td><td align="center"><span dir="ltr"><b>0.8630 ± 0.1147</b></span></td></tr>
    <tr><td align="right"><b>F1-score</b></td><td align="center"><span dir="ltr"><b>0.4968 ± 0.1584</b></span></td><td align="center"><span dir="ltr">0.4364 ± 0.2957</span></td></tr>
  </tbody>
</table>

<p dir="rtl"><i>(نکته: مقدار <span dir="ltr"><code>±</code></span> در جدول برابر <span dir="ltr"><code>1.96 × std</code></span> است، نه واریانس.)</i></p>

<img src="../assets/readme/animated-divider.svg" alt="" width="100%"/>

<h2 dir="rtl">📈 نمودارهای نهایی</h2>

<details open>
<summary dir="rtl"><b>🏆 منحنی ROC و مقایسه ۵ مدل روی داده رسمی <code>test</code> (۴۸۲ رویداد)</b></summary>
<br/>
<table dir="rtl" width="100%">
  <tr>
    <td align="center" width="50%">
      <img src="../assets/readme/charts/roc_comparison_test.png" width="100%" alt="منحنی‌های ROC روی داده test"/><br/>
      <sub><b>منحنی‌های ROC</b> — مقایسه هر ۵ مدل روی <span dir="ltr"><code>test</code></span></sub>
    </td>
    <td align="center" width="50%">
      <img src="../assets/readme/charts/model_comparison_bars.png" width="100%" alt="نمودار میله‌ای مقایسه ۵ مدل"/><br/>
      <sub><b>مقایسه معیارها</b> — پیش‌فرض و ایمنی بالینی</sub>
    </td>
  </tr>
</table>
</details>

<br/>
<img src="../assets/readme/animated-divider.svg" alt="" width="100%"/>

<h2 dir="rtl">📚 فهرست داکیومنت‌های فارسی قدم‌به‌قدم</h2>

<table dir="rtl" width="100%">
  <thead>
    <tr>
      <th align="right" width="22%">بخش</th>
      <th align="right" width="33%">فایل راهنما</th>
      <th align="right" width="45%">محتوا</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="right"><b>دیتاست</b></td><td align="right"><a href="DATASET_GUIDE_FA.md"><span dir="ltr"><code>DATASET_GUIDE_FA.md</code></span></a></td><td align="right">ساختار ساده <span dir="ltr"><code>VTaC v1.1</code></span> و تقسیم بیماران</td></tr>
    <tr><td align="right"><b>تبدیل سیگنال</b></td><td align="right"><a href="FEATURE_EXTRACTION_GUIDE_FA.md"><span dir="ltr"><code>FEATURE_EXTRACTION_GUIDE_FA.md</code></span></a></td><td align="right">معرفی هر ۷۸ ستون با ۳ مثال واقعی</td></tr>
    <tr><td align="right"><b>مدل‌های پایه و SMOTE</b></td><td align="right"><a href="BASELINES_AND_SMOTE_GUIDE_FA.md"><span dir="ltr"><code>BASELINES_AND_SMOTE_GUIDE_FA.md</code></span></a></td><td align="right"><span dir="ltr"><code>LR</code></span>، <span dir="ltr"><code>RF</code></span>، تغییر آستانه، <span dir="ltr"><code>SMOTE</code></span> و ۳ مثال از <span dir="ltr"><code>val</code></span></td></tr>
    <tr><td align="right"><b>درخت تصمیم ۱٬۰۰۰ باره</b></td><td align="right"><a href="CCP_TREE_1000_GUIDE_FA.md"><span dir="ltr"><code>CCP_TREE_1000_GUIDE_FA.md</code></span></a></td><td align="right">هرس <span dir="ltr"><code>CCP</code></span>، بدون/با جایگذاری و هیستوگرام سطوح ۱ تا ۳</td></tr>
    <tr><td align="right"><b>ارزیابی نهایی</b></td><td align="right"><a href="FINAL_TEST_COMPARISON_FA.md"><span dir="ltr"><code>FINAL_TEST_COMPARISON_FA.md</code></span></a></td><td align="right">مقایسه هر ۵ مدل روی <span dir="ltr"><code>test</code></span> قفل‌شده با ۳ مثال واقعی</td></tr>
    <tr><td align="right"><b>مقالات مرجع</b></td><td align="right"><a href="papers_fa/README.md"><span dir="ltr"><code>papers_fa/README.md</code></span></a></td><td align="right">ترجمه و خلاصه فارسی ۴ مقاله مرجع</td></tr>
  </tbody>
</table>

<p align="center">
  <a href="../README.md"><b>🇬🇧 بازگشت به نسخه انگلیسی README.md</b></a>
</p>

</div>

<p align="center">
  <img src="../assets/readme/footer-wave.svg" alt="فوتر موجی متحرک" width="100%"/>
</p>
