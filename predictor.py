import streamlit as st
import pandas as pd
import numpy as np
from datetime import date, timedelta
from translations import t


def render(model, model_name, lang):
    tr = lambda k: t(k, lang)

    st.header(tr("page_predictor"))

    with st.container(border=True):
        st.subheader(tr("demo_header"))
        sex_labels = t("sex_options", lang)
        sex_codes  = ["M", "F", "I"]
        sex_sel    = st.radio(tr("sex"), sex_labels, horizontal=True)
        sex_val    = sex_codes[sex_labels.index(sex_sel)]

        col1, col2 = st.columns(2)
        with col1:
            age = st.slider(tr("age"), min_value=0, max_value=120, value=30)
            race_labels = t("race_options", lang)
            race_codes  = [1.0, 2.0, 3.0, 4.0, 5.0, np.nan]
            race_sel    = st.selectbox(tr("race"), race_labels, index=len(race_labels) - 1)
            race_val    = race_codes[race_labels.index(race_sel)]
        with col2:
            zone_labels = t("zone_options", lang)
            zone_codes  = [1.0, 2.0, 3.0, 9.0]
            zone_sel    = st.selectbox(tr("zone"), zone_labels)
            zone_val    = zone_codes[zone_labels.index(zone_sel)]
            if sex_val == "F":
                preg_labels = t("preg_options", lang)
                preg_codes  = [1.0, 2.0, 3.0, 4.0, 5.0]
                preg_sel    = st.selectbox(tr("pregnancy"), preg_labels, index=3)
                preg_val    = preg_codes[preg_labels.index(preg_sel)]
            else:
                preg_val = np.nan

    with st.container(border=True):
        st.subheader(tr("temporal_header"))
        t_col1, t_col2 = st.columns(2)
        with t_col1:
            notif_date = st.date_input(tr("notif_date"), value=date.today())
        with t_col2:
            symp_date  = st.date_input(tr("symptom_date"),
                                       value=date.today() - timedelta(days=3))

    if st.button(tr("predict_btn"), use_container_width=True):
        with st.spinner("..."):
            delay = (notif_date - symp_date).days
            delay_val = float(delay) if 0 <= delay <= 60 else np.nan

            row = {
                "AGE_YEARS_DECODED":         float(age),
                "Notification Delay (days)": delay_val,
                "Sex":                       sex_val,
                "Pregnancy Status":          preg_val,
                "Race/Ethnicity":            race_val,
                "Zone (Urban/Rural)":        zone_val,
                "Health Region ID":          np.nan,
                "Region of Residence ID":    np.nan,
                "Year":                      float(notif_date.year),
                "Notification Month":        float(notif_date.month),
                "Notification Epiweek":      float(notif_date.isocalendar()[1]),
            }

            X_input = pd.DataFrame([row])
            pred    = model.predict(X_input)[0]
            proba   = model.predict_proba(X_input)[0]
            classes = model.classes_

        label_map = {
            "Low risk":    tr("low_risk"),
            "Medium risk": tr("medium_risk"),
            "High risk":   tr("high_risk"),
        }
        guidance_map = {
            "Low risk":    tr("guidance_low"),
            "Medium risk": tr("guidance_medium"),
            "High risk":   tr("guidance_high"),
        }

        label = label_map.get(pred, pred)

        st.divider()
        if pred == "High risk":
            st.error(f"**{tr('risk_result')}: {label}**")
        elif pred == "Medium risk":
            st.warning(f"**{tr('risk_result')}: {label}**")
        else:
            st.success(f"**{tr('risk_result')}: {label}**")

        clinical_map = {
            "Low risk":    tr("clinical_low"),
            "Medium risk": tr("clinical_medium"),
            "High risk":   tr("clinical_high"),
        }
        lines_html = "".join(
            f"<p style='margin:0.4em 0'>{l}</p>"
            for l in clinical_map.get(pred, "").split("\n")
        )
        st.markdown(
            f'<div style="background:#dce9f7;padding:1em 1.2em;border-radius:0.5rem;">'
            f'<strong>{tr("clinical_header")}</strong><br><br>'
            f'{lines_html}</div>',
            unsafe_allow_html=True,
        )

        st.caption(tr('disclaimer'))
