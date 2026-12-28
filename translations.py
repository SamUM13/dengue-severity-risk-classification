TRANSLATIONS = {
    "EN": {
        "app_title":      "Dengue Prognosis Predictor",
        "page_predictor": "Case Risk Predictor",
        "page_dashboard": "Population Dashboard",
        "model_selector": "Model",
        "demo_header":  "Patient Demographics",
        "age":          "Age (years)",
        "sex":          "Sex",
        "sex_options":  ["Male", "Female", "Unknown"],
        "pregnancy":    "Pregnancy Status",
        "preg_options": ["1st Trimester", "2nd Trimester", "3rd Trimester",
                         "Not Pregnant", "Unknown"],
        "race":         "Race / Ethnicity",
        "race_options": ["White", "Black", "Yellow", "Brown / Mixed",
                         "Indigenous", "Unknown"],
        "zone":         "Residential Zone",
        "zone_options": ["Urban", "Rural", "Peri-urban", "Unknown"],
        "temporal_header": "Notification Timing",
        "notif_date":      "Notification Date",
        "symptom_date":    "Date of First Symptoms",
        "predict_btn":    "Predict Risk Level",
        "risk_result":    "Predicted Risk Level",
        "low_risk":       "Low Risk",
        "medium_risk":    "Medium Risk",
        "high_risk":      "High Risk",
        "prob_chart":     "Prediction Probabilities",
        "guidance_low":   "Routine monitoring. Follow standard dengue management guidelines.",
        "guidance_medium":"Warning signs present. Closer observation and follow-up within 24 hours recommended.",
        "guidance_high":  "Severe dengue indicators present. Prioritise immediate clinical assessment.",
        "disclaimer":     ("This tool is a research prototype trained on Brazilian SINAN data "
                           "(2015-2020). Results are for reference only and do not constitute "
                           "a clinical diagnosis."),
        "dash_title":    "Population Risk Profile Dashboard",
        "filters":       "Filters",
        "filter_year":   "Year Range",
        "filter_sex":    "Sex",
        "filter_zone":   "Zone",
        "filter_all":    "All",
        "chart1_title":  "Overall Risk Distribution",
        "chart2_title":  "Risk Level by Age Group",
        "chart3_title":  "Risk Level by Residential Zone",
        "chart4_title":  "High-Risk Rate by Health Region",
        "chart5_title":  "High-Risk Trend by Year",
        "records":       "records",
        "clinical_header": "Clinical Implications",
        "clinical_high": (
            "1. This result indicates the patient is at high risk of severe dengue. "
            "Immediate clinical assessment and escalation of care are recommended.\n"
            "2. Early intervention is critical to reducing mortality. Healthcare teams should "
            "prioritise ICU bed availability and critical care equipment.\n"
            "3. Timely action supports optimal patient outcomes and efficient allocation "
            "of hospital resources."
        ),
        "clinical_medium": (
            "1. This result suggests the patient shows warning signs that may progress to "
            "severe dengue. Data-driven insights support informed clinical decision-making.\n"
            "2. Close monitoring and follow-up within 24 hours are advised to enable early "
            "intervention if risk escalates.\n"
            "3. Proactive management helps prevent deterioration and contributes to better "
            "patient outcomes and appropriate resource planning."
        ),
        "clinical_low": (
            "1. This result indicates the patient does not currently present severe dengue "
            "indicators. Standard outpatient management is appropriate at this stage.\n"
            "2. ICU beds and specialist equipment can be directed toward higher-priority cases, "
            "supporting efficient resource allocation.\n"
            "3. Continued monitoring aligned with clinical guidelines helps ensure positive "
            "patient outcomes and overall treatment effectiveness."
        ),
    },

    "ZH": {
        "app_title":      "\u767b\u9769\u70ed\u9884\u540e\u9884\u6d4b\u7cfb\u7edf",
        "page_predictor": "\u75c5\u4f8b\u98ce\u9669\u9884\u6d4b",
        "page_dashboard": "\u4eba\u7fa4\u98ce\u9669\u753b\u50cf",
        "model_selector": "\u6a21\u578b",
        "demo_header":  "\u60a3\u8005\u57fa\u672c\u4fe1\u606f",
        "age":          "\u5e74\u9f84\uff08\u5c81\uff09",
        "sex":          "\u6027\u522b",
        "sex_options":  ["\u7537", "\u5973", "\u672a\u77e5"],
        "pregnancy":    "\u6000\u5b55\u72b6\u6001",
        "preg_options": ["\u598a\u5a20\u65e9\u671f", "\u598a\u5a20\u4e2d\u671f", "\u598a\u5a20\u6669\u671f", "\u672a\u6000\u5b55", "\u672a\u77e5"],
        "race":         "\u79cd\u65cf / \u6c11\u65cf",
        "race_options": ["\u767d\u4eba", "\u9ed1\u4eba", "\u9ec4\u79cd\u4eba", "\u68d5\u8272/\u6df7\u8840", "\u539f\u4f4f\u6c11", "\u672a\u77e5"],
        "zone":         "\u5c45\u4f4f\u533a\u57df",
        "zone_options": ["\u57ce\u5e02", "\u519c\u6751", "\u534a\u57ce\u5e02", "\u672a\u77e5"],
        "temporal_header": "\u901a\u62a5\u65f6\u95f4\u4fe1\u606f",
        "notif_date":      "\u901a\u62a5\u65e5\u671f",
        "symptom_date":    "\u9996\u6b21\u75c7\u72b6\u65e5\u671f",
        "predict_btn":    "\u9884\u6d4b\u98ce\u9669\u7b49\u7ea7",
        "risk_result":    "\u9884\u6d4b\u98ce\u9669\u7b49\u7ea7",
        "low_risk":       "\u4f4e\u98ce\u9669",
        "medium_risk":    "\u4e2d\u98ce\u9669",
        "high_risk":      "\u9ad8\u98ce\u9669",
        "prob_chart":     "\u9884\u6d4b\u6982\u7387",
        "guidance_low":   "\u5e38\u89c4\u76d1\u6d4b\uff0c\u6309\u6807\u51c6\u767b\u9769\u70ed\u8bca\u7597\u6307\u5357\u5904\u7406\u3002",
        "guidance_medium":"\u68c0\u6d4b\u5230\u9884\u8b66\u75c7\u72b6\uff0c\u5efa\u8bae\u52a0\u5f3a\u89c2\u5bdf\uff0c24\u5c0f\u65f6\u5185\u968f\u8bbf\u3002",
        "guidance_high":  "\u5b58\u5728\u91cd\u75c7\u767b\u9769\u70ed\u6307\u5f81\uff0c\u5efa\u8bae\u7acb\u5373\u4f18\u5148\u8fdb\u884c\u4e34\u5e8a\u8bc4\u4f30\u3002",
        "disclaimer":     ("\u672c\u5de5\u5177\u4e3a\u7814\u7a76\u539f\u578b\uff0c\u57fa\u4e8e\u5df4\u897fSINAN\u6570\u636e\uff082015-2020\u5e74\uff09\u8bad\u7ec3\u3002"
                           "\u7ed3\u679c\u4ec5\u4f9b\u53c2\u8003\uff0c\u4e0d\u6784\u6210\u4e34\u5e8a\u8bca\u65ad\u4f9d\u636e\u3002"),
        "dash_title":    "\u4eba\u7fa4\u98ce\u9669\u753b\u50cf\u4eea\u8868\u677f",
        "filters":       "\u7b5b\u9009\u6761\u4ef6",
        "filter_year":   "\u5e74\u4efd\u8303\u56f4",
        "filter_sex":    "\u6027\u522b",
        "filter_zone":   "\u533a\u57df",
        "filter_all":    "\u5168\u90e8",
        "chart1_title":  "\u98ce\u9669\u7b49\u7ea7\u603b\u4f53\u5206\u5e03",
        "chart2_title":  "\u5404\u5e74\u9f84\u7ec4\u98ce\u9669\u7b49\u7ea7\u5206\u5e03",
        "chart3_title":  "\u5404\u5c45\u4f4f\u533a\u57df\u98ce\u9669\u7b49\u7ea7\u5206\u5e03",
        "chart4_title":  "\u5404\u5065\u5eb7\u533a\u57df\u9ad8\u98ce\u9669\u6bd4\u4f8b",
        "chart5_title":  "\u5386\u5e74\u9ad8\u98ce\u9669\u75c5\u4f8b\u8d8b\u52bf",
        "records":       "\u6761\u8bb0\u5f55",
        "clinical_header": "\u4e34\u5e8a\u610f\u4e49",
        "clinical_high": (
            "1. \u8be5\u9884\u6d4b\u7ed3\u679c\u8868\u660e\u60a3\u8005\u5c5e\u4e8e\u91cd\u75c7\u767b\u9769\u70ed\u9ad8\u98ce\u9669\u4eba\u7fa4\uff0c"
            "\u5efa\u8bae\u7acb\u5373\u8fdb\u884c\u4e34\u5e8a\u8bc4\u4f30\u5e76\u5347\u7ea7\u62a4\u7406\u7ea7\u522b\u3002\n"
            "2. \u65e9\u671f\u5e72\u9884\u5bf9\u4e8e\u964d\u4f4e\u6b7b\u4ea1\u7387\u81f3\u5173\u91cd\u8981\uff0c"
            "\u533b\u7597\u56e2\u961f\u5e94\u4f18\u5148\u786e\u4fdd\u91cd\u75c7\u76d1\u62a4\u5e8a\u4f4d\uff08ICU\uff09\u53ca\u6025\u6551\u8bbe\u5907\u7684\u53ef\u7528\u6027\u3002\n"
            "3. \u53ca\u65f6\u54cd\u5e94\u6709\u52a9\u4e8e\u4f18\u5316\u533b\u7597\u8d44\u6e90\u914d\u7f6e\uff0c\u6539\u5584\u60a3\u8005\u6cbb\u7597\u7ed3\u5c40\u3002"
        ),
        "clinical_medium": (
            "1. \u8be5\u9884\u6d4b\u7ed3\u679c\u63d0\u793a\u60a3\u8005\u5b58\u5728\u53ef\u80fd\u8fdb\u5c55\u4e3a\u91cd\u75c7\u767b\u9769\u70ed\u7684\u9884\u8b66\u4fe1\u53f7\uff0c"
            "\u6570\u636e\u9a71\u52a8\u7684\u6d1e\u5bdf\u6709\u52a9\u4e8e\u4e34\u5e8a\u51b3\u7b56\u3002\n"
            "2. \u5efa\u8bae\u572824\u5c0f\u65f6\u5185\u5b89\u6392\u5bc6\u5207\u968f\u8bbf\u89c2\u5bdf\uff0c\u4ee5\u4fbf\u5728\u98ce\u9669\u5347\u7ea7\u65f6\u53ca\u65f6\u5e72\u9884\u3002\n"
            "3. \u4e3b\u52a8\u7ba1\u7406\u6709\u52a9\u4e8e\u9632\u6b62\u75c5\u60c5\u6076\u5316\uff0c\u4ece\u800c\u63d0\u5347\u6574\u4f53\u6cbb\u7597\u6548\u7387\u548c\u60a3\u8005\u9884\u540e\u3002"
        ),
        "clinical_low": (
            "1. \u8be5\u9884\u6d4b\u7ed3\u679c\u8868\u660e\u60a3\u8005\u76ee\u524d\u672a\u51fa\u73b0\u91cd\u75c7\u767b\u9769\u70ed\u76f8\u5173\u6307\u5f81\uff0c"
            "\u53ef\u6309\u6807\u51c6\u95e8\u8bca\u6d41\u7a0b\u5904\u7f6e\u3002\n"
            "2. ICU\u5e8a\u4f4d\u53ca\u4e13\u79d1\u8bbe\u5907\u7b49\u8d44\u6e90\u53ef\u4f18\u5148\u7528\u4e8e\u66f4\u9ad8\u98ce\u9669\u7684\u60a3\u8005\uff0c"
            "\u6709\u52a9\u4e8e\u63d0\u5347\u533b\u9662\u6574\u4f53\u8d44\u6e90\u5229\u7528\u6548\u7387\u3002\n"
            "3. \u4f9d\u7167\u4e34\u5e8a\u6307\u5357\u6301\u7eed\u76d1\u6d4b\uff0c\u6709\u52a9\u4e8e\u786e\u4fdd\u60a3\u8005\u83b7\u5f97\u826f\u597d\u7684\u6cbb\u7597\u7ed3\u5c40\u3002"
        ),
    },

    "MS": {
        "app_title":      "Peramal Prognosis Denggi",
        "page_predictor": "Peramal Risiko Kes",
        "page_dashboard": "Papan Pemuka Penduduk",
        "model_selector": "Model",
        "demo_header":  "Demografi Pesakit",
        "age":          "Umur (tahun)",
        "sex":          "Jantina",
        "sex_options":  ["Lelaki", "Perempuan", "Tidak Diketahui"],
        "pregnancy":    "Status Kehamilan",
        "preg_options": ["Trimester Pertama", "Trimester Kedua", "Trimester Ketiga",
                         "Tidak Hamil", "Tidak Diketahui"],
        "race":         "Kaum / Etnik",
        "race_options": ["Putih", "Hitam", "Kuning", "Coklat / Campuran",
                         "Orang Asal", "Tidak Diketahui"],
        "zone":         "Zon Kediaman",
        "zone_options": ["Bandar", "Luar Bandar", "Pinggir Bandar", "Tidak Diketahui"],
        "temporal_header": "Masa Notifikasi",
        "notif_date":      "Tarikh Notifikasi",
        "symptom_date":    "Tarikh Gejala Pertama",
        "predict_btn":    "Ramal Tahap Risiko",
        "risk_result":    "Tahap Risiko Dijangka",
        "low_risk":       "Risiko Rendah",
        "medium_risk":    "Risiko Sederhana",
        "high_risk":      "Risiko Tinggi",
        "prob_chart":     "Kebarangkalian Ramalan",
        "guidance_low":   "Pemantauan rutin. Ikut garis panduan pengurusan denggi standard.",
        "guidance_medium":"Tanda amaran dikesan. Cadangkan pemerhatian lebih rapat dan susulan dalam 24 jam.",
        "guidance_high":  "Petanda denggi teruk hadir. Utamakan penilaian klinikal segera.",
        "disclaimer":     ("Alat ini adalah prototaip penyelidikan yang dilatih menggunakan data "
                           "SINAN Brazil (2015-2020). Keputusan adalah untuk rujukan sahaja dan "
                           "bukan diagnosis klinikal."),
        "dash_title":    "Papan Pemuka Profil Risiko Penduduk",
        "filters":       "Penapis",
        "filter_year":   "Julat Tahun",
        "filter_sex":    "Jantina",
        "filter_zone":   "Zon",
        "filter_all":    "Semua",
        "chart1_title":  "Taburan Risiko Keseluruhan",
        "chart2_title":  "Tahap Risiko mengikut Kumpulan Umur",
        "chart3_title":  "Tahap Risiko mengikut Zon Kediaman",
        "chart4_title":  "Kadar Risiko Tinggi mengikut Kawasan Kesihatan",
        "chart5_title":  "Trend Kes Risiko Tinggi mengikut Tahun",
        "records":       "rekod",
        "clinical_header": "Implikasi Klinikal",
        "clinical_high": (
            "1. Keputusan ini menunjukkan pesakit berisiko tinggi mengalami denggi teruk. "
            "Penilaian klinikal segera dan peningkatan tahap penjagaan adalah disyorkan.\n"
            "2. Intervensi awal adalah kritikal untuk mengurangkan kadar kematian. Pasukan "
            "perubatan harus mengutamakan ketersediaan katil ICU dan peralatan penjagaan kritikal.\n"
            "3. Tindakan tepat masa menyokong hasil rawatan yang optimum dan peruntukan "
            "sumber hospital yang cekap."
        ),
        "clinical_medium": (
            "1. Keputusan ini mencadangkan pesakit menunjukkan tanda amaran yang mungkin "
            "berkembang menjadi denggi teruk. Wawasan berasaskan data menyokong pembuatan "
            "keputusan klinikal yang lebih baik.\n"
            "2. Pemantauan rapat dan susulan dalam 24 jam adalah disyorkan bagi membolehkan "
            "intervensi awal sekiranya risiko meningkat.\n"
            "3. Pengurusan proaktif membantu mencegah kemerosotan dan menyumbang kepada hasil "
            "rawatan yang lebih baik serta perancangan sumber yang sesuai."
        ),
        "clinical_low": (
            "1. Keputusan ini menunjukkan pesakit pada masa ini tidak menunjukkan petanda denggi "
            "teruk. Pengurusan pesakit luar standard adalah sesuai pada peringkat ini.\n"
            "2. Katil ICU dan peralatan pakar boleh diagihkan kepada kes yang lebih memerlukan, "
            "menyokong peruntukan sumber yang cekap.\n"
            "3. Pemantauan berterusan mengikut garis panduan klinikal membantu memastikan hasil "
            "rawatan pesakit yang positif dan keberkesanan rawatan keseluruhan."
        ),
    },
}


def t(key, lang="EN"):
    return TRANSLATIONS.get(lang, TRANSLATIONS["EN"]).get(key, key)
