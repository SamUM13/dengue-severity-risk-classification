import streamlit as st
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent

st.set_page_config(
    page_title="Dengue Prognosis Predictor",
    page_icon="🦟",
    layout="wide",
    initial_sidebar_state="expanded",
)

if "lang" not in st.session_state:
    st.session_state["lang"] = "EN"

from translations import t

with open(APP_DIR / "best_model.txt") as f:
    model_name = f.read().strip()

with st.sidebar:
    lang_labels = ["EN", "中文", "BM"]
    lang_codes  = ["EN", "ZH", "MS"]
    current_idx = lang_codes.index(st.session_state["lang"])
    selected = st.selectbox("🌐 Language", lang_labels, index=current_idx)
    st.session_state["lang"] = lang_codes[lang_labels.index(selected)]
    st.divider()
    st.caption(f"{t('model_selector', st.session_state['lang'])}: **{model_name}**")

lang = st.session_state["lang"]

st.title(f"🦟 {t('app_title', lang)}")

@st.cache_resource
def load_models():
    import cloudpickle
    result = {}
    model_files = {
        "Logistic Regression": "lr_pipeline.pkl",
        "Decision Tree":       "dt_pipeline.pkl",
        "Random Forest":       "rf_pipeline.pkl",
    }
    for name, path in model_files.items():
        model_path = APP_DIR / path
        if not model_path.exists():
            raise FileNotFoundError(f"Model artifact not found: {model_path}")
        with open(model_path, "rb") as f:
            result[name] = cloudpickle.load(f)
    return result

models = load_models()
model = models[model_name]

tab1, tab2 = st.tabs([t("page_dashboard", lang), t("page_predictor", lang)])

with tab1:
    import dashboard
    dashboard.render(lang)

with tab2:
    import predictor
    predictor.render(model, model_name, lang)
