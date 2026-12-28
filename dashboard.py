import os
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
from translations import t
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent

RISK_COLOURS = {
    "Low risk":    "#3498db",
    "Medium risk": "#e67e22",
    "High risk":   "#e74c3c",
}
TARGET_ORDER = ["Low risk", "Medium risk", "High risk"]


def render(lang):
    tr = lambda k: t(k, lang)

    st.header(tr("dash_title"))

    #if not os.path.exists("sample_data.csv"):
    #    st.warning("sample_data.csv not found. Please run Step 3b first.")
    #    return

    #df = pd.read_csv("sample_data.csv")
    DATA_FILE = APP_DIR / "sample_data.csv"
    if not DATA_FILE.exists():
        st.warning("sample_data.csv not found.")
        return
    df = pd.read_csv(DATA_FILE)

    label_map = {
        "Low risk":    tr("low_risk"),
        "Medium risk": tr("medium_risk"),
        "High risk":   tr("high_risk"),
    }

    with st.sidebar:
        st.subheader(tr("filters"))

        year_min = int(df["Year"].min()) if "Year" in df.columns else 2015
        year_max = int(df["Year"].max()) if "Year" in df.columns else 2020
        year_range = st.slider(tr("filter_year"), year_min, year_max, (year_min, year_max))

        sex_opts   = [None, "M", "F"]
        sex_labels = [tr("filter_all"), t("sex_options", lang)[0], t("sex_options", lang)[1]]
        sex_sel    = st.radio(tr("filter_sex"), sex_labels)
        sex_filter = sex_opts[sex_labels.index(sex_sel)]

        zone_map  = {tr("filter_all"): None, "Urban": 1.0, "Rural": 2.0, "Peri-urban": 3.0}
        zone_disp = list(zone_map.keys())
        zone_sel  = st.radio(tr("filter_zone"), zone_disp)
        zone_filter = zone_map[zone_sel]

    fdf = df.copy()
    if "Year" in fdf.columns:
        fdf = fdf[(fdf["Year"] >= year_range[0]) & (fdf["Year"] <= year_range[1])]
    if sex_filter is not None and "Sex" in fdf.columns:
        fdf = fdf[fdf["Sex"] == sex_filter]
    if zone_filter is not None and "Zone (Urban/Rural)" in fdf.columns:
        fdf = fdf[fdf["Zone (Urban/Rural)"] == zone_filter]

    st.caption(f"{len(fdf):,} / {len(df):,} {tr('records')}")

    # ── Chart 5: High-Risk Trend by Year (row 1, full width) ──────────────────
    with st.container(border=True):
        st.subheader(tr("chart5_title"))
        if "Year" in fdf.columns and len(fdf) > 0:
            trend = (fdf.groupby("Year")["DENGUE_RISK_LEVEL"]
                        .apply(lambda x: (x == "High risk").mean() * 100)
                        .reset_index())
            trend.columns = ["Year", "High risk %"]

            fig, ax = plt.subplots(figsize=(9, 3))
            ax.plot(trend["Year"], trend["High risk %"],
                    marker="o", color="#e74c3c", linewidth=2)
            ax.fill_between(trend["Year"], trend["High risk %"], alpha=0.1, color="#e74c3c")
            ax.set_ylabel("% High risk"); ax.set_xlabel("Year")
            ax.set_xticks(trend["Year"])
            fig.tight_layout(); st.pyplot(fig); plt.close(fig)

    # ── Charts 1 / 2 / 3: three columns (row 2) ────────────────────────────
    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.subheader(tr("chart1_title"))
            counts = fdf["DENGUE_RISK_LEVEL"].value_counts().reindex(TARGET_ORDER).fillna(0)
            counts = counts[counts > 0]
            fig, ax = plt.subplots(figsize=(4, 4))
            if len(counts) > 0:
                ax.pie(
                    counts.values,
                    labels=[label_map.get(l, l) for l in counts.index],
                    colors=[RISK_COLOURS[l] for l in counts.index],
                    autopct="%1.1f%%", startangle=90,
                )
            else:
                ax.text(0.5, 0.5, "No data", ha="center", va="center", transform=ax.transAxes)
            st.pyplot(fig, use_container_width=True); plt.close(fig)

    with col2:
        with st.container(border=True):
            st.subheader(tr("chart2_title"))
            fdf2 = fdf.copy()
            fdf2["age_group"] = pd.cut(
                fdf2["AGE_YEARS_DECODED"],
                bins=[0, 14, 29, 44, 59, 120],
                labels=["0-14", "15-29", "30-44", "45-59", "60+"],
            )
            grp = (fdf2.groupby(["age_group", "DENGUE_RISK_LEVEL"], observed=True)
                       .size().unstack(fill_value=0)
                       .reindex(columns=TARGET_ORDER, fill_value=0))
            pct = grp.div(grp.sum(axis=1), axis=0) * 100

            fig, ax = plt.subplots(figsize=(4, 4))
            bottom = np.zeros(len(pct))
            for risk in TARGET_ORDER:
                if risk in pct.columns:
                    ax.bar(pct.index.astype(str), pct[risk], bottom=bottom,
                           label=label_map[risk], color=RISK_COLOURS[risk])
                    bottom += pct[risk].values
            ax.set_ylabel("%"); ax.set_ylim(0, 105); ax.legend(fontsize=7)
            plt.xticks(rotation=30, fontsize=7); fig.tight_layout()
            st.pyplot(fig, use_container_width=True); plt.close(fig)

    with col3:
        with st.container(border=True):
            st.subheader(tr("chart3_title"))
            zone_disp_map = {1.0: "Urban", 2.0: "Rural", 3.0: "Peri-urban", 9.0: "Unknown"}
            fdf3 = fdf.copy()
            fdf3["zone_label"] = fdf3["Zone (Urban/Rural)"].map(zone_disp_map)
            grp3 = (fdf3.groupby(["zone_label", "DENGUE_RISK_LEVEL"])
                        .size().unstack(fill_value=0)
                        .reindex(columns=TARGET_ORDER, fill_value=0))
            pct3 = grp3.div(grp3.sum(axis=1), axis=0) * 100

            fig, ax = plt.subplots(figsize=(4, 4))
            bottom = np.zeros(len(pct3))
            for risk in TARGET_ORDER:
                if risk in pct3.columns:
                    ax.bar(pct3.index.astype(str), pct3[risk], bottom=bottom,
                           label=label_map[risk], color=RISK_COLOURS[risk])
                    bottom += pct3[risk].values
            ax.set_ylabel("%"); ax.set_ylim(0, 105); ax.legend(fontsize=7)
            plt.xticks(rotation=15, fontsize=7); fig.tight_layout()
            st.pyplot(fig, use_container_width=True); plt.close(fig)
