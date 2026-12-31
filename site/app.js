/* VTaC VT Alarm Decision Lab — Zero-backend client-side workbench.
 * Strictly anonymized outputs; no external network calls; safe DOM updates.
 */

const SVG_NS = "http://www.w3.org/2000/svg";
const STORAGE_LANG = "vtac_lab_lang";

const state = {
  lang: "en",
  data: null,
  split: "test",
  modelKey: "rf_smote",
  threshold: 0.5,
  samplingMode: "without_replacement",
  treeLevel: "level1",
  customSplit: null,
  customName: "",
  shiftAlarms: 100,
  shiftPrev: 28.4,
  shiftCost: 5,
  noteKey: "",
  noteArgs: null,
  sort: { colIdx: null, dir: null },
};

const I18N = {
  en: {
    page_title: "VTaC VT Alarm Decision Lab: Zero-Leakage ICU Telemetry Workbench",
    skip: "Skip to workbench",
    nav_lab: "Simulator",
    nav_opt: "Shift Optimizer",
    nav_trees: "CCP Trees",
    nav_bench: "Benchmarks",
    pause_motion: "Pause waveform animation",
    resume_motion: "Play waveform animation",
    hero_title: "Separate real VT alarms from bedside noise",
    hero_sub:
      "Interactive evaluation workbench built strictly from pre-alarm PhysioNet VTaC v1.1 predictions, with zero patient overlap and all metrics computed live in your browser.",
    stat_events: "Events (2,260 patients)",
    stat_auc: "Best test AUC (RF+SMOTE)",
    stat_sens: "Safety sensitivity (RF @ 0.25)",
    lab_title: "Threshold and ROC simulator",
    lab_sub:
      "Move the decision threshold or switch splits to inspect the live trade-off between missed true alarms and false-alarm fatigue.",
    split_test: "Official Test (482)",
    split_val: "Validation (495)",
    split_custom: "Custom CSV",
    thr_label: "Decision threshold",
    preset_default: "Default 0.50",
    preset_val90: "Val-locked ≥90% Sens",
    preset_bestf1: "Best F1 on split",
    lock_val: "Lock Val ≥90% → Apply on Test",
    m_sens: "Sensitivity (Recall)",
    m_spec: "Specificity",
    m_prec: "Precision",
    m_f1: "F1 score",
    m_auc: "ROC AUC",
    m_silenced: "False alarms silenced",
    roc_title: "ROC curve across all models",
    roc_hint: "Click any curve legend to switch model",
    cm_title: "Confusion matrix at active threshold",
    cm_tp: "True VT caught",
    cm_fn: "True VT missed (risk)",
    cm_fp: "False alarm still rings",
    cm_tn: "False alarm silenced",
    grid_title: "Simulated impact per 100 ICU alarms",
    leg_tp: "Caught VT",
    leg_fn: "Missed VT",
    leg_fp: "Kept false",
    leg_tn: "Silenced false",
    hist_title: "Predicted probability separation",
    hist_sub:
      "Amber line tracks your active threshold. Greater separation means cleaner alarm filtering.",
    hist_true: "True VT (label = 1)",
    hist_false: "False VT (label = 0)",
    hist_cut: "Active threshold cutoff",
    opt_title: "Clinical shift cost optimizer",
    opt_sub:
      "Translate official test TPR and FPR into expected alarms per 12-hour ICU shift and find the threshold minimizing total clinical cost.",
    opt_alarms: "VT alarms per 12h shift",
    opt_prev: "True VT prevalence (%)",
    opt_cost: "Miss-to-false-alarm cost ratio",
    opt_compare: "Best model threshold comparison per shift",
    opt_baseline: "vs. no ML filter",
    opt_leg_sil: "False alarms silenced",
    opt_leg_kept: "False alarms still ringing",
    roc_aria: "ROC curve comparing models",
    hist_aria: "Predicted probability distribution histogram for True VT and False VT",
    ci_aria: "Mean and 95 percent confidence intervals comparing sampling without and with replacement",
    csv_title: "Test your own model predictions locally",
    csv_sub:
      "Load a CSV file with label (0 or 1) and prob (0 to 1) columns. Processing happens entirely inside your browser; no data leaves your device.",
    csv_pick: "Load CSV file",
    csv_clear: "Remove custom CSV",
    tree_title: "1,000-iteration CCP decision tree explorer",
    tree_sub:
      "Inspect which physiological waveform features dominate top splits across 1,000 random train/val evaluations (test stayed strictly locked).",
    mode_no: "Without replacement",
    mode_with: "With replacement",
    lvl1: "Level 1 (Root)",
    lvl2: "Level 2",
    lvl3: "Level 3",
    ci_title: "Mean and 95% CI sampling stability",
    ci_sub: "1,000 pruned entropy trees",
    bench_title: "Official locked test benchmarks",
    bench_sub:
      "Evaluated once on 482 untouched events from 226 patients. Click any column header to sort, or load a row straight into the simulator.",
    col_model: "Model",
    col_mode: "Mode",
    col_thr: "Threshold",
    col_auc: "AUC",
    col_acc: "Accuracy",
    col_sens: "Sensitivity",
    col_spec: "Specificity",
    col_f1: "F1",
    col_fp: "FP",
    col_fn: "FN",
    col_action: "Action",
    mode_default: "Default 0.50",
    mode_high_sens: "Val ≥90% Sens",
    btn_load_row: "Simulate",
    footer_note:
      "Educational clinical ML research workbench. Not a cleared medical device. Data source: PhysioNet VTaC v1.1 (CC BY-SA 4.0). Code: MIT License.",
    link_repo: "Repository",
    link_fa: "Persian Guide",
    link_rel: "Release v1.0.0",
    acc_prefix: "Acc",
    missed_prefix: "Missed VT",
    val_unavailable: "Entropy DT (CCP) val probabilities were not exported; showing Official Test.",
    note_locked: (m, t, vs) =>
      `Locked on validation for ≥90% sensitivity (${vs}% val Sens → threshold ${t}) and applied unchanged to ${m} on Official Test.`,
    note_bestf1: (t, f1, s) => `Best F1 on ${s}: threshold ${t} (F1 ${f1}).`,
    note_val90: (t) => `Applied pre-selected validation threshold (${t}) for ≥90% clinical sensitivity.`,
    note_custom: (n, name) => `Loaded ${n} custom predictions from ${name} locally in browser.`,
    opt_rec: (m, thr, fn, silenced, kept, cost, baseCost) =>
      `Recommended on Official Test: <strong>${m}</strong> at threshold <strong>${thr}</strong>. Per shift: <strong>${silenced}</strong> false alarms silenced, <strong>${kept}</strong> false alarms kept, and ~<strong>${fn}</strong> missed True VT events. Relative cost drops from ${baseCost} (no filter) to <strong>${cost}</strong>.`,
    opt_row_sub: (thr, sil, fn) => `thr ${thr} · ${sil} silenced · ~${fn} missed VT`,
    ci_takeaway:
      "Sampling without replacement yields higher mean AUC (0.733 vs 0.695) and narrower 95% intervals (±0.081 vs ±0.135) across 1,000 trees.",
    csv_ok: (name, n, pos) => `Loaded ${name}: ${n} rows (${pos} positive). Switched simulator to Custom CSV.`,
    csv_err_empty: "CSV appears empty or missing header row.",
    csv_err_cols: "Expected columns named 'label' (0/1) and 'prob' (0 to 1).",
    csv_err_rows: "Need valid binary rows containing both class 0 and class 1.",
    csv_err_size: "File exceeds 5 MB client-side safety limit.",
    total_splits: (n) => `${n.toLocaleString("en-US")} total splits recorded`,
    sort_msg: (col, dir, n) => `Sorted by ${col}, ${dir}, ${n} rows.`,
  },
  fa: {
    page_title: "آزمایشگاه تصمیم‌گیری آلارم تاکی‌کاردی بطنی (VTaC)",
    skip: "رفتن به میز کار",
    nav_lab: "شبیه‌ساز",
    nav_opt: "بهینه‌ساز شیفت",
    nav_trees: "درخت‌های CCP",
    nav_bench: "بنچمارک‌ها",
    pause_motion: "توقف انیمیشن موج قلب",
    resume_motion: "پخش انیمیشن موج قلب",
    hero_title: "تشخیص آلارم واقعی تاکی‌کاردی بطنی از نویز مانیتور",
    hero_sub:
      "میز کار تعاملی ارزیابی مدل‌ها بر پایه خروجی‌های قبل از آلارم دیتاست VTaC v1.1، بدون هم‌پوشانی بیمار و با محاسبه لحظه‌ای تمام معیارها داخل مرورگر شما.",
    stat_events: "رویداد (۲٬۲۶۰ بیمار)",
    stat_auc: "بهترین AUC تست (\u2066RF+SMOTE\u2069)",
    stat_sens: "حساسیت ایمن (\u2066RF @ 0.25\u2069)",
    lab_title: "شبیه‌ساز آستانه تصمیم و منحنی ROC",
    lab_sub:
      "آستانه را جابه‌جا کنید یا بخش داده را عوض کنید تا تعادل بین از دست رفتن آلارم واقعی و خستگی از آلارم کاذب را زنده ببینید.",
    split_test: "تست رسمی (482)",
    split_val: "اعتبارسنجی (495)",
    split_custom: "CSV سفارشی",
    thr_label: "آستانه تصمیم",
    preset_default: "پیش‌فرض 0.50",
    preset_val90: "قفل‌شده روی Val ≥90%",
    preset_bestf1: "بهترین F1 روی این بخش",
    lock_val: "قفل روی Val ≥90% ← اعمال روی Test",
    m_sens: "حساسیت (Recall)",
    m_spec: "ویژگی (Specificity)",
    m_prec: "دقت مثبت (Precision)",
    m_f1: "امتیاز F1",
    m_auc: "سطح زیر منحنی ROC",
    m_silenced: "آلارم کاذب خاموش‌شده",
    roc_title: "منحنی ROC مقایسه همه مدل‌ها",
    roc_hint: "برای تغییر مدل روی نام آن در راهنما کلیک کنید",
    cm_title: "ماتریس درهم‌ریختگی در آستانه فعال",
    cm_tp: "آلارم واقعی شکارشده",
    cm_fn: "آلارم واقعی جاافتاده (پرخطر)",
    cm_fp: "آلارم کاذب هنوز فعال",
    cm_tn: "آلارم کاذب خاموش‌شده",
    grid_title: "شبیه‌سازی اثر روی ۱۰۰ آلارم بخش ICU",
    leg_tp: "واقعی شکارشده",
    leg_fn: "واقعی جاافتاده",
    leg_fp: "کاذب فعال",
    leg_tn: "کاذب خاموش‌شده",
    hist_title: "توزیع احتمال پیش‌بینی‌شده دو کلاس",
    hist_sub:
      "خط کهربایی موقعیت آستانه فعلی را نشان می‌دهد. هرچه دو توزیع جدا‌تر باشند فیلتر آلارم دقیق‌تر است.",
    hist_true: "آلارم واقعی (\u2066label = 1\u2069)",
    hist_false: "آلارم کاذب (\u2066label = 0\u2069)",
    hist_cut: "مرز آستانه فعال",
    opt_title: "بهینه‌ساز هزینه کلینیکی هر شیفت",
    opt_sub:
      "نرخ‌های واقعی TPR و FPR تست رسمی را به تعداد آلارم در یک شیفت ۱۲ ساعته ICU تبدیل می‌کند و آستانه کم‌هزینه را پیشنهاد می‌دهد.",
    opt_alarms: "تعداد آلارم VT در شیفت ۱۲ ساعته",
    opt_prev: "درصد آلارم‌های واقعی (%)",
    opt_cost: "نسبت هزینه جاانداختن واقعی به کاذب",
    opt_compare: "مقایسه بهترین آستانه مدل‌ها در هر شیفت",
    opt_baseline: "نسبت به حالت بدون فیلتر",
    opt_leg_sil: "آلارم کاذب خاموش‌شده",
    opt_leg_kept: "آلارم کاذب هنوز فعال",
    roc_aria: "منحنی ROC مقایسه عملکرد مدل‌ها",
    hist_aria: "هیستوگرام توزیع احتمال پیش‌بینی‌شده برای آلارم واقعی و کاذب",
    ci_aria: "مقایسه میانگین و بازه اطمینان ۹۵ درصد نمونه‌گیری بدون و با جایگذاری",
    csv_title: "آزمایش خروجی مدل خودتان در مرورگر",
    csv_sub:
      "یک فایل CSV با ستون‌های label (صفر یا یک) و prob (بین ۰ تا ۱) انتخاب کنید. کل پردازش داخل مرورگر انجام می‌شود و هیچ داده‌ای آپلود نمی‌شود.",
    csv_pick: "بارگذاری فایل CSV",
    csv_clear: "حذف فایل سفارشی",
    tree_title: "کاوشگر درخت تصمیم CCP با ۱٬۰۰۰ تکرار",
    tree_sub:
      "ببینید کدام ویژگی‌های سیگنال در گره‌های بالایی ۱٬۰۰۰ اجرای تصادفی train/val بیشترین نقش را داشته‌اند (داده test کاملاً قفل ماند).",
    mode_no: "بدون جایگذاری",
    mode_with: "با جایگذاری",
    lvl1: "سطح ۱ (ریشه)",
    lvl2: "سطح ۲",
    lvl3: "سطح ۳",
    ci_title: "میانگین و بازه اطمینان ۹۵٪ پایداری نمونه‌گیری",
    ci_sub: "۱٬۰۰۰ درخت آنتروپی هرس‌شده",
    bench_title: "بنچمارک‌های رسمی داده test قفل‌شده",
    bench_sub:
      "یک بار روی ۴۸۲ رویداد دست‌نخورده از ۲۲۶ بیمار ارزیابی شده است. برای مرتب‌سازی روی سرستون کلیک کنید یا هر ردیف را در شبیه‌ساز بارگذاری کنید.",
    col_model: "مدل",
    col_mode: "حالت",
    col_thr: "آستانه",
    col_auc: "AUC",
    col_acc: "دقت کل",
    col_sens: "حساسیت",
    col_spec: "ویژگی",
    col_f1: "F1",
    col_fp: "FP",
    col_fn: "FN",
    col_action: "اجرا",
    mode_default: "پیش‌فرض 0.50",
    mode_high_sens: "Val ≥90%",
    btn_load_row: "شبیه‌سازی",
    footer_note:
      "میز کار آموزشی و پژوهشی یادگیری ماشین بالینی (تجهیزات پزشکی تایید‌شده نیست). منبع داده: PhysioNet VTaC v1.1 (CC BY-SA 4.0). مجوز کد: MIT.",
    link_repo: "مخزن گیت‌هاب",
    link_fa: "راهنمای فارسی",
    link_rel: "نسخه v1.0.0",
    acc_prefix: "دقت کل",
    missed_prefix: "جاافتاده",
    val_unavailable: "احتمالات اعتبارسنجی برای درخت آنتروپی CCP ذخیره نشده است؛ داده تست رسمی نمایش داده می‌شود.",
    note_locked: (m, t, vs) =>
      `آستانه \u2066${t}\u2069 فقط روی داده اعتبارسنجی (حساسیت \u2066${vs}%\u2069) انتخاب شد و بدون تغییر روی \u2066${m}\u2069 در تست رسمی اعمال گردید.`,
    note_bestf1: (t, f1, s) => `بهترین F1 در بخش ${s}: آستانه \u2066${t}\u2069 (امتیاز \u2066${f1}\u2069).`,
    note_val90: (t) => `آستانه از پیش قفل‌شده روی اعتبارسنجی (\u2066${t}\u2069) برای حساسیت حداقل ۹۰٪ اعمال شد.`,
    note_custom: (n, name) => `${n} پیش‌بینی از فایل \u2066${name}\u2069 به شکل کاملاً محلی در مرورگر بارگذاری شد.`,
    opt_rec: (m, thr, fn, silenced, kept, cost, baseCost) =>
      `پیشنهاد روی تست رسمی: مدل <strong dir="ltr">${m}</strong> با آستانه <strong dir="ltr">${thr}</strong>. در هر شیفت: <strong dir="ltr">${silenced}</strong> آلارم کاذب خاموش، <strong dir="ltr">${kept}</strong> کاذب باقی‌مانده و حدود <strong dir="ltr">${fn}</strong> آلارم واقعی جاافتاده. هزینه نسبی از \u2066${baseCost}\u2069 به <strong dir="ltr">${cost}</strong> کاهش می‌یابد.`,
    opt_row_sub: (thr, sil, fn) => `آستانه \u2066${thr}\u2069 · \u2066${sil}\u2069 خاموش · \u2066~${fn}\u2069 جاافتاده`,
    ci_takeaway:
      "نمونه‌گیری بدون جایگذاری میانگین AUC بالاتر (\u20660.733\u2069 در برابر \u20660.695\u2069) و بازه اطمینان ۹۵٪ باریک‌تر (\u2066±0.081\u2069 در برابر \u2066±0.135\u2069) می‌دهد.",
    csv_ok: (name, n, pos) => `فایل ${name} بارگذاری شد: ${n} ردیف (${pos} مثبت). شبیه‌ساز روی CSV سفارشی رفت.`,
    csv_err_empty: "فایل CSV خالی است یا سرستون ندارد.",
    csv_err_cols: "ستون‌های label (۰ یا ۱) و prob (۰ تا ۱) پیدا نشد.",
    csv_err_rows: "باید هر دو کلاس ۰ و ۱ با مقادیر معتبر وجود داشته باشند.",
    csv_err_size: "حجم فایل از سقف ایمنی ۵ مگابایت بیشتر است.",
    total_splits: (n) => `مجموع ${n.toLocaleString("en-US")} انشعاب ثبت‌شده`,
    sort_msg: (col, dir, n) => `مرتب‌سازی بر اساس ${col} (${dir}) برای ${n} ردیف.`,
  },
};

function t(key) {
  return I18N[state.lang][key] ?? I18N.en[key] ?? key;
}

function describeFeature(name) {
  const isFa = state.lang === "fa";
  const exact = {
    has_ii: isFa ? "حضور کانال ECG لید II" : "Availability of ECG Lead II waveform",
    has_pleth: isFa ? "حضور سیگنال پالس اکسی‌متری (PLETH)" : "Availability of PLETH pulse waveform",
  };
  if (exact[name]) return exact[name];

  if (name.startsWith("corr_")) {
    const parts = name.split("_");
    const a = parts[1];
    const b = parts[2];
    return isFa
      ? `حداکثر هم‌بستگی زمانی بین ${a} و ${b} (هماهنگی ضربان الکتریکی و موج نبض)`
      : `Max lagged cross-correlation between ${a} and ${b} (electrical-to-pulse coupling)`;
  }

  const chMap = {
    II: isFa ? "لید II" : "Lead II ECG",
    V: isFa ? "لید V" : "Lead V ECG",
    PLETH: isFa ? "موج PLETH" : "PLETH pulse",
    ABP: isFa ? "فشار خون ABP" : "ABP arterial wave",
  };
  const parts = name.split("_");
  const ch = chMap[parts[0]] || parts[0];
  const metric = parts.slice(1).join("_");
  const mMap = {
    alarm_dom_freq: isFa ? "فرکانس غالب پنجره آلارم (تشخیص ریتم سریع و منظم VT از نویز)" : "Dominant frequency in alarm window (separates organized VT rate from noise)",
    alarm_zcr: isFa ? "نرخ عبور از صفر در پنجره آلارم (شاخص زبری و نویز فرکانس بالا)" : "Zero-crossing rate in alarm window (high-frequency artifact indicator)",
    alarm_kurt: isFa ? "کشیدگی (Kurtosis) شکل موج در آلارم (حساس به تیزشدگی و اسپایک)" : "Kurtosis of alarm window (sensitive to sharp spikes and bursts)",
    alarm_skew: isFa ? "چولگی (Skewness) توزیع دامنه در پنجره آلارم" : "Amplitude skewness during the alarm window",
    alarm_band_2_5_ratio: isFa ? "نسبت توان باند ۲ تا ۵ هرتز (باند اصلی ضربان VT)" : "Power ratio in 2 to 5 Hz band (core ventricular tachycardia rate band)",
    alarm_band_5_15_ratio: isFa ? "نسبت توان باند ۵ تا ۱۵ هرتز (انرژی QRS و نویز عضلانی)" : "Power ratio in 5 to 15 Hz band (QRS sharpness and EMG noise)",
    alarm_spec_entropy: isFa ? "آنتروپی طیفی (پراکندگی انرژی؛ نویز نامنظم آنتروپی بیشتری دارد)" : "Spectral entropy (irregular noise spreads energy across frequencies)",
    alarm_std: isFa ? "انحراف معیار دامنه در پنجره آلارم" : "Amplitude standard deviation in alarm window",
    alarm_rms: isFa ? "انرژی RMS در پنجره آلارم" : "Root-mean-square signal energy in alarm window",
    alarm_p95p5: isFa ? "دامنه موثر صدک ۹۵ تا ۵ در آلارم" : "Robust 95th-to-5th percentile amplitude swing",
    flatline_frac: isFa ? "نسبت زمان صاف‌شدگی سیگنال (قطعی سنسور یا حرکت لید)" : "Flatline sample fraction (lead-off or sensor dropout)",
    invalid_frac: isFa ? "نسبت نمونه‌های نامعتبر یا NaN" : "Fraction of invalid or missing samples",
    clip_frac: isFa ? "نسبت اشباع یا برش دامنه (حرکت شدید بیمار)" : "Signal clipping fraction (saturation or motion artifact)",
    rms_ratio: isFa ? "نسبت انرژی RMS آلارم به وضعیت پایه" : "Alarm-to-baseline RMS energy ratio",
    std_ratio: isFa ? "نسبت انحراف معیار آلارم به پایه" : "Alarm-to-baseline amplitude variability ratio",
    p95p5_ratio: isFa ? "نسبت دامنه موثر آلارم به پایه" : "Alarm-to-baseline percentile amplitude ratio",
    dom_freq_diff: isFa ? "تغییر فرکانس غالب نسبت به وضعیت پایه قبل آلارم" : "Shift in dominant frequency vs. pre-alarm baseline",
  };
  const desc = mMap[metric] || metric.replace(/_/g, " ");
  return isFa ? `${ch}: ${desc}` : `${ch}: ${desc}`;
}

function el(tag, attrs = {}, children = []) {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "text") node.textContent = v;
    else if (k === "class") node.className = v;
    else if (v !== null && v !== undefined && v !== false) node.setAttribute(k, String(v));
  }
  for (const ch of children) {
    if (ch !== null && ch !== undefined && ch !== false) node.append(ch);
  }
  return node;
}

function svgEl(tag, attrs = {}, children = []) {
  const node = document.createElementNS(SVG_NS, tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "text") node.textContent = v;
    else if (v !== null && v !== undefined) node.setAttribute(k, String(v));
  }
  for (const ch of children) {
    if (ch) node.append(ch);
  }
  return node;
}

function syncSliderVars(input) {
  input.style.setProperty("--attr-min", input.min || "0");
  input.style.setProperty("--attr-max", input.max || "100");
  input.style.setProperty("--control-value", input.value);
}

/* Exact ML evaluation math (matches scikit-learn roc_auc_score with tie averaging) */
function computeAUC(y, p) {
  const n = y.length;
  const pairs = new Array(n);
  let pos = 0;
  for (let i = 0; i < n; i++) {
    pairs[i] = [p[i], y[i]];
    if (y[i] === 1) pos++;
  }
  const neg = n - pos;
  if (pos === 0 || neg === 0) return 0.5;
  pairs.sort((a, b) => a[0] - b[0]);

  let rankSum = 0;
  let i = 0;
  while (i < n) {
    let j = i;
    while (j + 1 < n && pairs[j + 1][0] === pairs[i][0]) j++;
    const avgRank = (i + j) / 2 + 1;
    for (let k = i; k <= j; k++) {
      if (pairs[k][1] === 1) rankSum += avgRank;
    }
    i = j + 1;
  }
  return (rankSum - (pos * (pos + 1)) / 2) / (pos * neg);
}

function computeROCPoints(y, p) {
  const n = y.length;
  const pairs = new Array(n);
  let pos = 0;
  for (let i = 0; i < n; i++) {
    pairs[i] = [p[i], y[i]];
    if (y[i] === 1) pos++;
  }
  const neg = n - pos;
  if (pos === 0 || neg === 0) return [[0, 0], [1, 1]];
  pairs.sort((a, b) => b[0] - a[0]);

  const pts = [[0, 0]];
  let tp = 0;
  let fp = 0;
  for (let i = 0; i < n; i++) {
    if (pairs[i][1] === 1) tp++;
    else fp++;
    if (i === n - 1 || pairs[i + 1][0] !== pairs[i][0]) {
      pts.push([fp / neg, tp / pos]);
    }
  }
  return pts;
}

function evalAtThreshold(y, p, thr) {
  let tp = 0, tn = 0, fp = 0, fn = 0;
  for (let i = 0; i < y.length; i++) {
    const pred = p[i] >= thr ? 1 : 0;
    if (pred === 1 && y[i] === 1) tp++;
    else if (pred === 0 && y[i] === 0) tn++;
    else if (pred === 1 && y[i] === 0) fp++;
    else fn++;
  }
  const pos = tp + fn;
  const neg = tn + fp;
  const sens = pos ? tp / pos : 0;
  const spec = neg ? tn / neg : 0;
  const prec = tp + fp ? tp / (tp + fp) : 0;
  const f1 = prec + sens ? (2 * prec * sens) / (prec + sens) : 0;
  const acc = y.length ? (tp + tn) / y.length : 0;
  const fpr = 1 - spec;
  return { tp, tn, fp, fn, pos, neg, n: y.length, sens, spec, prec, f1, acc, fpr };
}

function findBestF1(y, p) {
  let bestThr = 0.5;
  let bestF1 = -1;
  for (let tStep = 5; tStep <= 95; tStep++) {
    const thr = tStep / 100;
    const m = evalAtThreshold(y, p, thr);
    if (m.f1 > bestF1) {
      bestF1 = m.f1;
      bestThr = thr;
    }
  }
  return { thr: bestThr, f1: bestF1 };
}

function findHighSensThreshold(y, p, target = 0.9) {
  let chosen = 0.05;
  let chosenSens = evalAtThreshold(y, p, 0.05).sens;
  for (let tStep = 95; tStep >= 5; tStep -= 5) {
    const thr = tStep / 100;
    const m = evalAtThreshold(y, p, thr);
    if (m.sens >= target) {
      chosen = thr;
      chosenSens = m.sens;
      break;
    }
  }
  return { thr: chosen, sens: chosenSens };
}

function getActiveSplitData() {
  if (state.split === "custom" && state.customSplit) {
    return {
      key: "custom",
      label: state.customName || "Custom CSV",
      y: state.customSplit.y,
      models: [{ key: "custom", name: state.customName || "Custom Model", color: "#10f5a0", probs: state.customSplit.p, has_val: true }],
    };
  }
  const splitObj = state.data.splits[state.split];
  const models = state.data.models
    .filter((m) => splitObj.probs[m.key])
    .map((m) => ({ ...m, probs: splitObj.probs[m.key] }));
  return {
    key: state.split,
    label: state.split === "test" ? (state.lang === "fa" ? "تست رسمی" : "Official Test") : (state.lang === "fa" ? "اعتبارسنجی" : "Validation"),
    y: splitObj.y,
    models,
  };
}

function getActiveModel(splitData) {
  return splitData.models.find((m) => m.key === state.modelKey) || splitData.models[0];
}

function fmtPct(v, d = 1) {
  return `${(v * 100).toFixed(d)}%`;
}

function applyLanguage() {
  const isFa = state.lang === "fa";
  document.documentElement.lang = isFa ? "fa" : "en";
  document.documentElement.dir = isFa ? "rtl" : "ltr";
  document.title = t("page_title");

  for (const btn of document.querySelectorAll(".lang-btn")) {
    btn.setAttribute("aria-pressed", String(btn.dataset.lang === state.lang));
  }
  for (const node of document.querySelectorAll("[data-i18n]")) {
    const key = node.dataset.i18n;
    if (key === "csv_sub") {
      node.textContent = "";
      if (isFa) {
        node.append("یک فایل CSV با ستون‌های ", el("code", { text: "label" }), " (۰ یا ۱) و ", el("code", { text: "prob" }), " (بین ۰ تا ۱) انتخاب کنید. کل پردازش داخل مرورگر انجام می‌شود و هیچ داده‌ای آپلود نمی‌شود.");
      } else {
        node.append("Load a CSV file with ", el("code", { text: "label" }), " (0 or 1) and ", el("code", { text: "prob" }), " (0 to 1) columns. Processing happens entirely inside your browser; no data leaves your device.");
      }
      continue;
    }
    if (I18N[state.lang][key]) node.textContent = I18N[state.lang][key];
  }

  const paused = document.body.dataset.motion === "paused";
  const mt = document.getElementById("motion-toggle");
  mt.setAttribute("aria-label", paused ? t("resume_motion") : t("pause_motion"));
  mt.title = paused ? t("resume_motion") : t("pause_motion");

  if (state.data) {
    renderAll();
  }
}

/* Rendering: Model Tabs */
function renderModelTabs(splitData) {
  const wrap = document.getElementById("model-tabs");
  wrap.textContent = "";

  const list = state.split === "custom" ? splitData.models : state.data.models;
  for (const m of list) {
    const available = Boolean(splitData.models.find((x) => x.key === m.key));
    const btn = el(
      "button",
      {
        type: "button",
        role: "tab",
        class: "model-tab",
        "aria-selected": String(m.key === state.modelKey),
        disabled: !available ? "disabled" : null,
        title: !available ? t("val_unavailable") : m.name,
      },
      [
        el("span", { class: "model-swatch", "aria-hidden": "true" }),
        el("span", { text: m.winner ? `${m.name} ★` : m.name, dir: "ltr" }),
      ]
    );
    btn.style.setProperty("--model-color", m.color);
    if (available) {
      btn.addEventListener("click", () => {
        state.modelKey = m.key;
        state.noteKey = "";
        renderLab();
      });
    }
    wrap.append(btn);
  }
}

/* Rendering: ROC Curve SVG */
function renderROC(splitData, activeModel, metrics) {
  const container = document.getElementById("roc-chart");
  const legend = document.getElementById("roc-legend");
  container.textContent = "";
  legend.textContent = "";

  const W = 560, H = 340;
  const pad = { l: 52, r: 20, t: 18, b: 44 };
  const iw = W - pad.l - pad.r;
  const ih = H - pad.t - pad.b;
  const sx = (x) => pad.l + x * iw;
  const sy = (y) => pad.t + (1 - y) * ih;

  const svg = svgEl("svg", {
    viewBox: `0 0 ${W} ${H}`,
    role: "img",
    "aria-label": t("roc_aria"),
  });

  // Grid & axes
  for (let i = 0; i <= 5; i++) {
    const v = i * 0.2;
    svg.append(
      svgEl("line", { x1: sx(v), y1: sy(0), x2: sx(v), y2: sy(1), stroke: "rgba(148,163,184,0.14)", "stroke-width": 1 }),
      svgEl("line", { x1: sx(0), y1: sy(v), x2: sx(1), y2: sy(v), stroke: "rgba(148,163,184,0.14)", "stroke-width": 1 }),
      svgEl("text", { x: sx(v), y: sy(0) + 18, fill: "#94a3b8", "font-size": 11, "text-anchor": "middle", text: v.toFixed(1) }),
      svgEl("text", { x: sx(0) - 10, y: sy(v) + 4, fill: "#94a3b8", "font-size": 11, "text-anchor": "end", text: v.toFixed(1) })
    );
  }
  svg.append(
    svgEl("line", { x1: sx(0), y1: sy(0), x2: sx(1), y2: sy(1), stroke: "rgba(148,163,184,0.45)", "stroke-dasharray": "5 5", "stroke-width": 1.2 }),
    svgEl("text", { x: sx(0.5), y: H - 8, fill: "#cbd5e1", "font-size": 12, "text-anchor": "middle", text: "False Positive Rate (1 − Specificity)" }),
    svgEl("text", { x: 15, y: sy(0.5), fill: "#cbd5e1", "font-size": 12, "text-anchor": "middle", transform: `rotate(-90 15 ${sy(0.5)})`, text: "True Positive Rate (Sensitivity)" })
  );

  // Draw curves (inactive first, active on top)
  const ordered = [...splitData.models].sort((a, b) => (a.key === activeModel.key ? 1 : b.key === activeModel.key ? -1 : 0));
  for (const m of ordered) {
    const pts = computeROCPoints(splitData.y, m.probs);
    const d = pts.map((pt, idx) => `${idx === 0 ? "M" : "L"}${sx(pt[0]).toFixed(1)} ${sy(pt[1]).toFixed(1)}`).join(" ");
    const isActive = m.key === activeModel.key;
    svg.append(
      svgEl("path", {
        d,
        fill: "none",
        stroke: m.color,
        "stroke-width": isActive ? 3 : 1.7,
        "stroke-opacity": isActive ? 1 : 0.42,
        "stroke-linejoin": "round",
      })
    );
  }

  // Active operating point crosshairs & marker
  const ox = sx(metrics.fpr);
  const oy = sy(metrics.sens);
  svg.append(
    svgEl("line", { x1: ox, y1: sy(0), x2: ox, y2: oy, stroke: "#fbbf24", "stroke-dasharray": "3 3", "stroke-opacity": 0.75 }),
    svgEl("line", { x1: sx(0), y1: oy, x2: ox, y2: oy, stroke: "#fbbf24", "stroke-dasharray": "3 3", "stroke-opacity": 0.75 }),
    svgEl("circle", { cx: ox, cy: oy, r: 10, fill: activeModel.color, "fill-opacity": 0.22 }),
    svgEl("circle", { cx: ox, cy: oy, r: 5.5, fill: activeModel.color, stroke: "#050b14", "stroke-width": 2 })
  );

  const annText = `thr ${state.threshold.toFixed(2)} (${(metrics.sens * 100).toFixed(1)}% / ${(metrics.fpr * 100).toFixed(1)}%)`;
  const pillW = 166;
  const pillH = 22;
  const pillX = metrics.fpr > 0.62 ? Math.max(pad.l + 4, ox - pillW - 10) : Math.min(W - pad.r - pillW - 4, ox + 10);
  const pillY = Math.max(pad.t + 4, oy - 28);
  svg.append(
    svgEl("rect", {
      x: pillX,
      y: pillY,
      width: pillW,
      height: pillH,
      rx: 4,
      fill: "rgba(5, 11, 20, 0.92)",
      stroke: "rgba(251, 191, 36, 0.75)",
      "stroke-width": 1,
    }),
    svgEl("text", {
      x: pillX + pillW / 2,
      y: pillY + 14.5,
      fill: "#f8fafc",
      "font-size": 10.8,
      "font-weight": 700,
      "text-anchor": "middle",
      text: annText,
    })
  );

  container.append(svg);

  // Interactive Legend
  for (const m of splitData.models) {
    const auc = computeAUC(splitData.y, m.probs);
    const btn = el(
      "button",
      { type: "button", class: "legend-item", "aria-pressed": String(m.key === activeModel.key) },
      [
        el("span", { class: "model-swatch", style: `background:${m.color}`, "aria-hidden": "true" }),
        el("span", { text: `${m.name}: ${auc.toFixed(3)}`, dir: "ltr" }),
      ]
    );
    btn.addEventListener("click", () => {
      state.modelKey = m.key;
      state.noteKey = "";
      renderLab();
    });
    legend.append(btn);
  }
}

/* Rendering: 100-Alarm Dot Grid */
function renderAlarmGrid(metrics) {
  const grid = document.getElementById("alarm-dot-grid");
  grid.textContent = "";
  const total = metrics.n || 1;
  const raw = [
    ["tp", (metrics.tp / total) * 100],
    ["fn", (metrics.fn / total) * 100],
    ["fp", (metrics.fp / total) * 100],
    ["tn", (metrics.tn / total) * 100],
  ];
  const counts = raw.map(([cls, val]) => ({ cls, floor: Math.floor(val), rem: val - Math.floor(val) }));
  let left = 100 - counts.reduce((s, x) => s + x.floor, 0);
  const byRem = [...counts].sort((a, b) => b.rem - a.rem);
  for (let i = 0; i < left; i++) byRem[i].floor++;

  const map = {};
  for (const c of counts) map[c.cls] = c.floor;

  for (const cls of ["tp", "fn", "fp", "tn"]) {
    for (let i = 0; i < map[cls]; i++) {
      grid.append(el("span", { class: `alarm-dot ${cls}`, "aria-hidden": "true" }));
    }
  }
  grid.setAttribute(
    "aria-label",
    `Per 100 alarms: ${map.tp} true VT caught, ${map.fn} true VT missed, ${map.fp} false alarms kept, ${map.tn} false alarms silenced`
  );
  document.getElementById("grid-summary").textContent = `${map.tp} TP · ${map.fn} FN · ${map.fp} FP · ${map.tn} TN`;
}

/* Rendering: Probability Histogram SVG */
function renderHistogram(y, probs, thr) {
  const container = document.getElementById("prob-hist-chart");
  container.textContent = "";

  const bins = 20;
  const posBins = new Array(bins).fill(0);
  const negBins = new Array(bins).fill(0);
  for (let i = 0; i < y.length; i++) {
    const idx = Math.min(bins - 1, Math.max(0, Math.floor(probs[i] * bins)));
    if (y[i] === 1) posBins[idx]++;
    else negBins[idx]++;
  }
  const maxVal = Math.max(1, ...posBins, ...negBins);

  const W = 980, H = 220;
  const pad = { l: 46, r: 20, t: 18, b: 38 };
  const iw = W - pad.l - pad.r;
  const ih = H - pad.t - pad.b;
  const bw = iw / bins;

  const svg = svgEl("svg", {
    viewBox: `0 0 ${W} ${H}`,
    role: "img",
    "aria-label": t("hist_aria"),
  });

  // Grid lines
  for (let i = 0; i <= 4; i++) {
    const frac = i / 4;
    const yy = pad.t + (1 - frac) * ih;
    svg.append(
      svgEl("line", { x1: pad.l, y1: yy, x2: W - pad.r, y2: yy, stroke: "rgba(148,163,184,0.14)" }),
      svgEl("text", { x: pad.l - 8, y: yy + 4, fill: "#94a3b8", "font-size": 11, "text-anchor": "end", text: Math.round(maxVal * frac) })
    );
  }

  for (let b = 0; b < bins; b++) {
    const x = pad.l + b * bw;
    const hNeg = (negBins[b] / maxVal) * ih;
    const hPos = (posBins[b] / maxVal) * ih;
    svg.append(
      svgEl("rect", {
        x: x + 2,
        y: pad.t + ih - hNeg,
        width: bw / 2 - 2,
        height: hNeg,
        rx: 2,
        fill: "#22d3ee",
        "fill-opacity": 0.72,
      }),
      svgEl("rect", {
        x: x + bw / 2 + 1,
        y: pad.t + ih - hPos,
        width: bw / 2 - 2,
        height: hPos,
        rx: 2,
        fill: "#ff4d6d",
        "fill-opacity": 0.78,
      })
    );
  }

  for (let i = 0; i <= 5; i++) {
    const v = i * 0.2;
    svg.append(
      svgEl("text", {
        x: pad.l + v * iw,
        y: H - 14,
        fill: "#94a3b8",
        "font-size": 11,
        "text-anchor": "middle",
        text: v.toFixed(1),
      })
    );
  }

  // Cutoff line
  const cx = pad.l + thr * iw;
  svg.append(
    svgEl("line", { x1: cx, y1: pad.t - 4, x2: cx, y2: pad.t + ih, stroke: "#fbbf24", "stroke-width": 2.5, "stroke-dasharray": "5 3" }),
    svgEl("rect", { x: Math.min(W - pad.r - 68, Math.max(pad.l, cx - 34)), y: pad.t - 2, width: 68, height: 18, rx: 4, fill: "#fbbf24" }),
    svgEl("text", {
      x: Math.min(W - pad.r - 34, Math.max(pad.l + 34, cx)),
      y: pad.t + 11,
      fill: "#050b14",
      "font-size": 11,
      "font-weight": 700,
      "text-anchor": "middle",
      text: `thr ${thr.toFixed(2)}`,
    })
  );

  container.append(svg);
}

/* Rendering: Section 1 */
function renderLab() {
  const splitData = getActiveSplitData();
  const activeModel = getActiveModel(splitData);
  state.modelKey = activeModel.key;

  for (const btn of document.querySelectorAll("#split-group button")) {
    btn.setAttribute("aria-pressed", String(btn.dataset.split === state.split));
  }
  const lockBtn = document.getElementById("lock-val-btn");
  const val90Btn = document.getElementById("preset-val90");
  const isCustom = state.split === "custom";
  lockBtn.hidden = isCustom;
  val90Btn.hidden = isCustom;

  renderModelTabs(splitData);

  const slider = document.getElementById("threshold-slider");
  slider.value = state.threshold.toFixed(2);
  syncSliderVars(slider);
  slider.setAttribute("aria-valuetext", `Threshold ${state.threshold.toFixed(2)}`);
  document.getElementById("threshold-out").textContent = state.threshold.toFixed(2);

  const m = evalAtThreshold(splitData.y, activeModel.probs, state.threshold);
  const auc = computeAUC(splitData.y, activeModel.probs);

  document.getElementById("kpi-sens").textContent = fmtPct(m.sens);
  document.getElementById("kpi-sens-frac").textContent = `${m.tp}/${m.pos}`;
  document.getElementById("kpi-spec").textContent = fmtPct(m.spec);
  document.getElementById("kpi-spec-frac").textContent = `${m.tn}/${m.neg}`;
  document.getElementById("kpi-prec").textContent = fmtPct(m.prec);
  document.getElementById("kpi-prec-frac").textContent = `${m.tp}/${m.tp + m.fp}`;
  document.getElementById("kpi-f1").textContent = m.f1.toFixed(3);
  const accEl = document.getElementById("kpi-acc");
  accEl.textContent = "";
  accEl.append(`${t("acc_prefix")} `, el("span", { dir: "ltr", text: fmtPct(m.acc) }));
  document.getElementById("kpi-auc").textContent = auc.toFixed(4);
  document.getElementById("kpi-model-name").textContent = activeModel.name;
  document.getElementById("kpi-silenced").textContent = `${m.tn}/${m.neg}`;
  const missEl = document.getElementById("kpi-missed");
  missEl.textContent = "";
  missEl.append(`${t("missed_prefix")}: `, el("span", { dir: "ltr", text: String(m.fn) }));

  document.getElementById("cm-split-meta").textContent = `n = ${m.n} (${m.pos} / ${m.neg})`;
  document.getElementById("cm-tp").textContent = String(m.tp);
  document.getElementById("cm-fn").textContent = String(m.fn);
  document.getElementById("cm-fp").textContent = String(m.fp);
  document.getElementById("cm-tn").textContent = String(m.tn);

  const noteEl = document.getElementById("threshold-note");
  if (state.noteKey && typeof t(state.noteKey) === "function") {
    noteEl.textContent = t(state.noteKey)(...(state.noteArgs || []));
  } else {
    noteEl.textContent = "";
  }

  renderROC(splitData, activeModel, m);
  renderAlarmGrid(m);
  renderHistogram(splitData.y, activeModel.probs, state.threshold);
}

/* Rendering: Section 2 (Shift Cost Optimizer) */
function renderOptimizer() {
  const alarms = state.shiftAlarms;
  const prev = state.shiftPrev / 100;
  const costRatio = state.shiftCost;

  document.getElementById("shift-alarms-out").textContent = String(alarms);
  document.getElementById("shift-prev-out").textContent = `${state.shiftPrev.toFixed(1)}%`;
  document.getElementById("shift-cost-out").textContent = `${costRatio}×`;

  const nPos = alarms * prev;
  const nNeg = alarms * (1 - prev);
  const baseCost = nNeg; // No filter: every false alarm rings (cost = 1), 0 missed True VT

  const testObj = state.data.splits.test;
  const results = state.data.models.map((mod) => {
    const p = testObj.probs[mod.key];
    let best = null;
    for (let ts = 5; ts <= 95; ts++) {
      const thr = ts / 100;
      const m = evalAtThreshold(testObj.y, p, thr);
      const expFN = nPos * (1 - m.sens);
      const expFP = nNeg * m.fpr;
      const expTN = nNeg * m.spec;
      const cost = costRatio * expFN + expFP;
      if (!best || cost < best.cost) {
        best = { mod, thr, expFN, expFP, expTN, cost };
      }
    }
    return best;
  });

  results.sort((a, b) => a.cost - b.cost);
  const win = results[0];

  const rec = document.getElementById("opt-recommendation");
  rec.innerHTML = t("opt_rec")(
    win.mod.name,
    win.thr.toFixed(2),
    win.expFN.toFixed(1),
    Math.round(win.expTN),
    Math.round(win.expFP),
    win.cost.toFixed(1),
    baseCost.toFixed(1)
  );

  const list = document.getElementById("opt-model-rows");
  list.textContent = "";
  for (const r of results) {
    const silPct = nNeg ? (r.expTN / nNeg) * 100 : 0;
    const keptPct = 100 - silPct;
    const silBar = el("div", { class: "opt-bar-silenced" });
    silBar.style.inlineSize = `${silPct.toFixed(1)}%`;
    const keptBar = el("div", { class: "opt-bar-kept" });
    keptBar.style.inlineSize = `${keptPct.toFixed(1)}%`;

    list.append(
      el("div", { class: "opt-row" }, [
        el("div", { class: "opt-row-head" }, [
          el("span", { dir: "ltr", text: r.mod.name, style: `color:${r.mod.color};font-weight:700` }),
          el("span", {
            class: "muted-sm",
            text: t("opt_row_sub")(r.thr.toFixed(2), Math.round(r.expTN), r.expFN.toFixed(1)),
          }),
        ]),
        el("div", { class: "opt-bar-track", role: "img", "aria-label": `${silPct.toFixed(0)}% false alarms silenced` }, [silBar, keptBar]),
      ])
    );
  }
}

/* Rendering: Section 3 (1,000-Iteration CCP Trees) */
function renderTreeExplorer() {
  for (const btn of document.querySelectorAll("#sampling-group button")) {
    btn.setAttribute("aria-pressed", String(btn.dataset.mode === state.samplingMode));
  }
  const tabButtons = document.querySelectorAll("#level-tabs [role='tab']");
  for (const tb of tabButtons) {
    const active = tb.dataset.level === state.treeLevel;
    tb.setAttribute("aria-selected", String(active));
    tb.toggleAttribute("focusgroupstart", active);
    tb.setAttribute("tabindex", active ? "0" : "-1");
    if (active) {
      document.getElementById("panel-features").setAttribute("aria-labelledby", tb.id);
    }
  }

  const block = state.data.ccp_features[state.samplingMode][state.treeLevel];
  const container = document.getElementById("feature-bars");
  container.textContent = "";

  const list = el("div", { class: "feat-list" });
  const maxPct = Math.max(1, ...block.items.map((x) => x.percent));
  for (const item of block.items) {
    const fill = el("div", { class: "feat-bar-fill" });
    fill.style.inlineSize = `${(item.percent / maxPct) * 100}%`;
    list.append(
      el("div", { class: "feat-item" }, [
        el("div", { class: "feat-top" }, [
          el("code", { text: item.feature, dir: "ltr" }),
          el("span", { dir: "ltr", text: `${item.percent.toFixed(1)}% (${item.count})` }),
        ]),
        el("div", { class: "feat-bar-bg" }, [fill]),
        el("span", { class: "feat-gloss", text: describeFeature(item.feature) }),
      ])
    );
  }
  container.append(list, el("p", { class: "hint-line", text: t("total_splits")(block.total_splits) }));

  renderCIChart();
  document.getElementById("ci-takeaway").textContent = t("ci_takeaway");
}

function renderCIChart() {
  const container = document.getElementById("ci-chart");
  container.textContent = "";
  const metrics = [
    ["auc", "ROC AUC"],
    ["accuracy", "Accuracy"],
    ["sensitivity", "Sensitivity"],
    ["specificity", "Specificity"],
    ["precision", "Precision"],
    ["f1", "F1 Score"],
  ];
  const noRep = state.data.ccp_summary.without_replacement;
  const wRep = state.data.ccp_summary.with_replacement;

  const W = 560, H = 300;
  const pad = { l: 92, r: 24, t: 18, b: 36 };
  const iw = W - pad.l - pad.r;
  const ih = H - pad.t - pad.b;
  const sx = (v) => pad.l + Math.max(0, Math.min(1, v)) * iw;

  const svg = svgEl("svg", {
    viewBox: `0 0 ${W} ${H}`,
    role: "img",
    "aria-label": t("ci_aria"),
  });

  for (let i = 0; i <= 5; i++) {
    const v = i * 0.2;
    svg.append(
      svgEl("line", { x1: sx(v), y1: pad.t, x2: sx(v), y2: pad.t + ih, stroke: "rgba(148,163,184,0.14)" }),
      svgEl("text", { x: sx(v), y: H - 12, fill: "#94a3b8", "font-size": 11, "text-anchor": "middle", text: v.toFixed(1) })
    );
  }

  const rowH = ih / metrics.length;
  metrics.forEach(([key, label], idx) => {
    const cy = pad.t + idx * rowH + rowH / 2;
    svg.append(
      svgEl("text", { x: pad.l - 10, y: cy + 4, fill: "#cbd5e1", "font-size": 12, "text-anchor": "end", text: label })
    );
    const draw = (obj, dy, color) => {
      const s = obj[key];
      const yPos = cy + dy;
      svg.append(
        svgEl("line", { x1: sx(s.ci95_low), y1: yPos, x2: sx(s.ci95_high), y2: yPos, stroke: color, "stroke-width": 3, "stroke-linecap": "round" }),
        svgEl("line", { x1: sx(s.ci95_low), y1: yPos - 5, x2: sx(s.ci95_low), y2: yPos + 5, stroke: color, "stroke-width": 1.6 }),
        svgEl("line", { x1: sx(s.ci95_high), y1: yPos - 5, x2: sx(s.ci95_high), y2: yPos + 5, stroke: color, "stroke-width": 1.6 }),
        svgEl("circle", { cx: sx(s.mean), cy: yPos, r: 4.5, fill: color, stroke: "#050b14", "stroke-width": 1.2 })
      );
    };
    draw(noRep, -7, "#10f5a0");
    draw(wRep, 7, "#fbbf24");
  });

  container.append(svg);
}

/* Rendering: Section 4 (Sortable Official Benchmark Table) */
function renderBenchTable() {
  const tbody = document.getElementById("bench-tbody");
  tbody.textContent = "";

  const colLabels = [
    t("col_mode"),
    t("col_thr"),
    t("col_auc"),
    t("col_acc"),
    t("col_sens"),
    t("col_spec"),
    t("col_f1"),
    t("col_fp"),
    t("col_fn"),
    t("col_action"),
  ];

  for (const r of state.data.test_summary) {
    const isWin = r.model_key === "rf_smote" && r.mode === "default_0.50";
    const loadBtn = el("button", { type: "button", class: "row-action", text: t("btn_load_row") });
    loadBtn.addEventListener("click", () => {
      state.split = "test";
      state.modelKey = r.model_key;
      state.threshold = r.threshold;
      state.noteKey = r.mode === "val_high_sens_90" ? "note_val90" : "";
      state.noteArgs = r.mode === "val_high_sens_90" ? [r.threshold.toFixed(2)] : null;
      renderLab();
      document.getElementById("lab").scrollIntoView({ behavior: "smooth" });
    });

    const cells = [
      el("td", { "data-label": colLabels[0], text: r.mode === "default_0.50" ? t("mode_default") : t("mode_high_sens") }),
      el("td", { "data-label": colLabels[1], "data-value": r.threshold }, [el("span", { dir: "ltr", text: r.threshold.toFixed(2) })]),
      el("td", { "data-label": colLabels[2], "data-value": r.auc }, [el("span", { dir: "ltr", text: r.auc.toFixed(4) })]),
      el("td", { "data-label": colLabels[3], "data-value": r.accuracy }, [el("span", { dir: "ltr", text: `${(r.accuracy * 100).toFixed(1)}%` })]),
      el("td", { "data-label": colLabels[4], "data-value": r.sensitivity }, [el("span", { dir: "ltr", text: `${(r.sensitivity * 100).toFixed(1)}%` })]),
      el("td", { "data-label": colLabels[5], "data-value": r.specificity }, [el("span", { dir: "ltr", text: `${(r.specificity * 100).toFixed(1)}%` })]),
      el("td", { "data-label": colLabels[6], "data-value": r.f1 }, [el("span", { dir: "ltr", text: r.f1.toFixed(3) })]),
      el("td", { "data-label": colLabels[7], "data-value": r.fp }, [el("span", { dir: "ltr", text: String(r.fp) })]),
      el("td", { "data-label": colLabels[8], "data-value": r.fn }, [el("span", { dir: "ltr", text: String(r.fn) })]),
      el("td", { "data-label": colLabels[9] }, [loadBtn]),
    ];

    const tr = el("tr", { class: isWin ? "winner-row" : "" }, [
      el("th", { scope: "row", "data-value": r.model }, [el("span", { dir: "ltr", text: isWin ? `${r.model} ★` : r.model })]),
      ...cells,
    ]);
    tbody.append(tr);
  }

  // Preserve active sort across language toggles
  const table = document.getElementById("bench-table");
  for (const h of table.tHead.rows[0].cells) h.removeAttribute("aria-sort");
  if (state.sort.colIdx !== null && state.sort.dir) {
    const th = table.tHead.rows[0].cells[state.sort.colIdx];
    if (th) {
      th.setAttribute("aria-sort", state.sort.dir);
      const factor = state.sort.dir === "ascending" ? 1 : -1;
      const type = th.dataset.type || "text";
      const val = (row) => row.cells[state.sort.colIdx].dataset.value ?? row.cells[state.sort.colIdx].textContent.trim();
      const sorted = [...tbody.rows].sort((a, b) =>
        factor * (type === "number" ? Number(val(a)) - Number(val(b)) : collator.compare(val(a), val(b)))
      );
      for (const row of sorted) tbody.appendChild(row);
    }
  }
}

/* Sorting logic (invoker command + click fallback + moveBefore fallback) */
const collator = new Intl.Collator(undefined, { numeric: true, sensitivity: "base" });

function sortBenchBy(button) {
  const table = document.getElementById("bench-table");
  const tbody = table.tBodies[0];
  const th = button.closest("th");
  const direction = th.getAttribute("aria-sort") === "ascending" ? "descending" : "ascending";
  for (const h of table.tHead.rows[0].cells) h.removeAttribute("aria-sort");
  th.setAttribute("aria-sort", direction);
  state.sort = { colIdx: th.cellIndex, dir: direction };

  const idx = th.cellIndex;
  const type = th.dataset.type || "text";
  const factor = direction === "ascending" ? 1 : -1;
  const val = (row) => row.cells[idx].dataset.value ?? row.cells[idx].textContent.trim();

  const sorted = [...tbody.rows].sort((a, b) =>
    factor * (type === "number" ? Number(val(a)) - Number(val(b)) : collator.compare(val(a), val(b)))
  );

  const reorder = () => {
    for (const row of sorted) {
      if (typeof tbody.moveBefore === "function") tbody.moveBefore(row, null);
      else tbody.appendChild(row);
    }
  };
  if (typeof table.startViewTransition === "function") table.startViewTransition(reorder);
  else reorder();

  document.getElementById("sort-status").textContent = t("sort_msg")(button.textContent.trim(), direction, sorted.length);
}

/* Safe Client-Side CSV Parser */
function parseCustomCSV(text) {
  const lines = text.split(/\r?\n/).map((l) => l.trim()).filter(Boolean);
  if (lines.length < 2) throw new Error(t("csv_err_empty"));
  const header = lines[0].split(",").map((s) => s.trim().replace(/^"|"$/g, "").toLowerCase());
  const yIdx = header.findIndex((h) => ["label", "y", "y_true", "target"].includes(h));
  const pIdx = header.findIndex((h) => ["prob", "probability", "score", "y_prob", "y_score"].includes(h));
  if (yIdx < 0 || pIdx < 0) throw new Error(t("csv_err_cols"));

  const y = [];
  const p = [];
  const limit = Math.min(lines.length, 50001);
  for (let i = 1; i < limit; i++) {
    const cols = lines[i].split(",").map((s) => s.trim().replace(/^"|"$/g, ""));
    const yv = Number(cols[yIdx]);
    const pv = Number(cols[pIdx]);
    if ((yv === 0 || yv === 1) && Number.isFinite(pv) && pv >= 0 && pv <= 1) {
      y.push(yv);
      p.push(pv);
    }
  }
  const pos = y.reduce((a, b) => a + b, 0);
  if (y.length < 2 || pos === 0 || pos === y.length) throw new Error(t("csv_err_rows"));
  return { y, p, pos };
}

function renderAll() {
  renderLab();
  renderOptimizer();
  renderTreeExplorer();
  renderBenchTable();
}

function wireEvents() {
  // Language switcher
  for (const btn of document.querySelectorAll(".lang-btn")) {
    btn.addEventListener("click", () => {
      state.lang = btn.dataset.lang;
      localStorage.setItem(STORAGE_LANG, state.lang);
      applyLanguage();
    });
  }

  // Motion pause/play control (WCAG 2.2.2)
  document.getElementById("motion-toggle").addEventListener("click", () => {
    const paused = document.body.dataset.motion === "paused";
    document.body.dataset.motion = paused ? "running" : "paused";
    document.getElementById("motion-icon").textContent = paused ? "❚❚" : "▶";
    const mt = document.getElementById("motion-toggle");
    mt.setAttribute("aria-label", paused ? t("pause_motion") : t("resume_motion"));
    mt.title = paused ? t("pause_motion") : t("resume_motion");
  });

  // Split toggle
  for (const btn of document.querySelectorAll("#split-group button")) {
    btn.addEventListener("click", () => {
      state.split = btn.dataset.split;
      state.noteKey = "";
      if (state.split === "val" && state.modelKey === "dt_ccp") {
        state.modelKey = "rf_smote";
      }
      renderLab();
    });
  }

  // Threshold slider
  const thrSlider = document.getElementById("threshold-slider");
  thrSlider.addEventListener("input", () => {
    state.threshold = Number(thrSlider.value);
    state.noteKey = "";
    renderLab();
  });

  // Threshold presets
  document.getElementById("preset-default").addEventListener("click", () => {
    state.threshold = 0.5;
    state.noteKey = "";
    renderLab();
  });

  document.getElementById("preset-val90").addEventListener("click", () => {
    const mod = state.data.models.find((m) => m.key === state.modelKey);
    if (!mod) return;
    state.threshold = mod.val_thr_90;
    state.noteKey = "note_val90";
    state.noteArgs = [mod.val_thr_90.toFixed(2)];
    renderLab();
  });

  document.getElementById("preset-bestf1").addEventListener("click", () => {
    const splitData = getActiveSplitData();
    const active = getActiveModel(splitData);
    const best = findBestF1(splitData.y, active.probs);
    state.threshold = best.thr;
    state.noteKey = "note_bestf1";
    state.noteArgs = [best.thr.toFixed(2), best.f1.toFixed(3), splitData.label];
    renderLab();
  });

  document.getElementById("lock-val-btn").addEventListener("click", () => {
    const mod = state.data.models.find((m) => m.key === state.modelKey);
    if (!mod) return;
    if (!mod.has_val) {
      state.split = "test";
      state.threshold = mod.val_thr_90;
      state.noteKey = "note_val90";
      state.noteArgs = [mod.val_thr_90.toFixed(2)];
      renderLab();
      return;
    }
    const valRes = findHighSensThreshold(state.data.splits.val.y, state.data.splits.val.probs[mod.key], 0.9);
    state.split = "test";
    state.threshold = valRes.thr;
    state.noteKey = "note_locked";
    state.noteArgs = [mod.name, valRes.thr.toFixed(2), (valRes.sens * 100).toFixed(1)];
    renderLab();
  });

  // Shift cost sliders
  const wireOpt = (id, key) => {
    const inp = document.getElementById(id);
    syncSliderVars(inp);
    inp.addEventListener("input", () => {
      syncSliderVars(inp);
      state[key] = Number(inp.value);
      renderOptimizer();
    });
  };
  wireOpt("shift-alarms", "shiftAlarms");
  wireOpt("shift-prev", "shiftPrev");
  wireOpt("shift-cost", "shiftCost");

  // CCP sampling toggle
  for (const btn of document.querySelectorAll("#sampling-group button")) {
    btn.addEventListener("click", () => {
      state.samplingMode = btn.dataset.mode;
      renderTreeExplorer();
    });
  }

  // CCP tree level tabs (with Arrow/Home/End fallback for focusgroup)
  const levelTabs = [...document.querySelectorAll("#level-tabs [role='tab']")];
  levelTabs.forEach((tab, idx) => {
    tab.addEventListener("click", () => {
      state.treeLevel = tab.dataset.level;
      renderTreeExplorer();
    });
    tab.addEventListener("keydown", (ev) => {
      const isRtl = document.documentElement.dir === "rtl";
      const nextKey = isRtl ? "ArrowLeft" : "ArrowRight";
      const prevKey = isRtl ? "ArrowRight" : "ArrowLeft";
      let targetIdx = idx;
      if (ev.key === nextKey) targetIdx = (idx + 1) % levelTabs.length;
      else if (ev.key === prevKey) targetIdx = (idx - 1 + levelTabs.length) % levelTabs.length;
      else if (ev.key === "Home") targetIdx = 0;
      else if (ev.key === "End") targetIdx = levelTabs.length - 1;
      else return;
      ev.preventDefault();
      levelTabs[targetIdx].focus();
      state.treeLevel = levelTabs[targetIdx].dataset.level;
      renderTreeExplorer();
    });
  });

  // Sortable table (invoker command + progressive fallback)
  const table = document.getElementById("bench-table");
  table.addEventListener("command", (ev) => {
    if (ev.command === "--sort") sortBenchBy(ev.source);
  });
  if (!("commandForElement" in HTMLButtonElement.prototype)) {
    for (const button of table.tHead.querySelectorAll('button[command="--sort"]')) {
      button.addEventListener("click", () => sortBenchBy(button));
    }
  }

  // Custom CSV upload (100% local)
  const csvInput = document.getElementById("csv-upload");
  const csvClear = document.getElementById("csv-clear");
  const csvStatus = document.getElementById("csv-status");
  csvInput.addEventListener("change", async () => {
    const file = csvInput.files?.[0];
    if (!file) return;
    if (file.size > 5 * 1024 * 1024) {
      csvStatus.textContent = t("csv_err_size");
      return;
    }
    try {
      const raw = await file.text();
      const parsed = parseCustomCSV(raw);
      state.customSplit = { y: parsed.y, p: parsed.p };
      state.customName = file.name.slice(0, 28);
      state.split = "custom";
      state.modelKey = "custom";
      state.threshold = 0.5;
      state.noteKey = "note_custom";
      state.noteArgs = [parsed.y.length, state.customName];
      document.getElementById("custom-split-btn").hidden = false;
      csvClear.hidden = false;
      csvStatus.textContent = t("csv_ok")(state.customName, parsed.y.length, parsed.pos);
      renderLab();
      document.getElementById("lab").scrollIntoView({ behavior: "smooth" });
    } catch (err) {
      csvStatus.textContent = err.message;
    }
    csvInput.value = "";
  });

  csvClear.addEventListener("click", () => {
    state.customSplit = null;
    state.customName = "";
    state.split = "test";
    state.modelKey = "rf_smote";
    state.threshold = 0.5;
    state.noteKey = "";
    document.getElementById("custom-split-btn").hidden = true;
    csvClear.hidden = true;
    csvStatus.textContent = "";
    renderLab();
  });
}

async function init() {
  try {
    const saved = localStorage.getItem(STORAGE_LANG);
    if (saved === "fa" || saved === "en") state.lang = saved;
  } catch {
    // ignore storage errors
  }

  wireEvents();

  try {
    const resp = await fetch("./data.json");
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    state.data = await resp.json();
    applyLanguage();
  } catch (err) {
    const banner = document.getElementById("load-error");
    banner.hidden = false;
    banner.textContent = `Could not load ./data.json (${err.message}). Serve site/ over HTTP (e.g., GitHub Pages or python -m http.server).`;
  }
}

init();
