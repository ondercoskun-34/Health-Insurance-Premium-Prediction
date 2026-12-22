import streamlit as st  # Web uygulaması
import pandas as pd  # Veri analizi
import pickle  # Model yükleme

# Sayfa ayarları
st.set_page_config(
    page_title="Health Insurance Predictor",
    page_icon="🏥",
    layout="wide"
)

# Eğitilmiş modeli yükle
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

# Modern arayüz tasarımı
st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(circle at 10% 20%, #1c4359 0%, transparent 40%),
        radial-gradient(circle at 90% 80%, #164e63 0%, transparent 40%),
        linear-gradient(135deg, #0b192c, #102b40, #0d353d);
    color: #f1f5f9;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 1rem;
}

[data-testid="stHeader"] {
    background: transparent;
}

/* Ana başlık */
.hero {
    background: linear-gradient(120deg, #102b40, #0f4c5c);
    border: 1px solid #36768a;
    border-radius: 22px;
    padding: 30px;
    text-align: center;
    margin-bottom: 20px;
    box-shadow: 0 8px 30px #00000030;
}

.hero h1 {
    color: #ffffff;
    font-size: 38px;
    margin: 10px 0;
}

.hero p {
    color: #cbd5e1;
    font-size: 17px;
}

.hero-label {
    color: #5eead4;
    font-size: 14px;
    letter-spacing: 3px;
    font-weight: bold;
}

/* Performans kartları */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #e0f2fe, #f0fdfa);
    border: 1px solid #99f6e4;
    border-top: 4px solid #14b8a6;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 5px 20px #00000020;
}

[data-testid="stMetricValue"] {
    color: #0f766e;
    font-size: 32px;
    font-weight: bold;
}

[data-testid="stMetricLabel"] p {
    color: #334155;
    font-size: 16px;
    font-weight: 600;
}

/* Bölüm başlıkları */
[data-testid="stMarkdownContainer"] h3 {
    color: #f1f5f9;
    font-size: 27px;
    font-weight: 700;
    margin-bottom: 15px;
}

/* Kullanıcı giriş başlıkları */
[data-testid="stWidgetLabel"] p {
    color: #e0f2fe;
    font-size: 19px;
    font-weight: 600;
}

/* Seçim kutuları */
[data-baseweb="select"] > div {
    background: #eaf5fa;
    border: 2px solid #7dd3fc;
    color: #102b40;
    border-radius: 12px;
    min-height: 55px;
    font-size: 18px;
    font-weight: 500;
}

[data-baseweb="select"] span {
    color: #102b40;
    font-size: 18px;
}

[data-baseweb="select"] svg {
    fill: #0e7490;
}

/* Açılır seçim menüsü */
[data-baseweb="popover"] [role="listbox"] {
    background: #f0f9ff;
}

[data-baseweb="popover"] [role="option"] {
    color: #102b40;
    font-size: 17px;
}

/* Slider alanları */
[data-testid="stSlider"] {
    background: #ffffff0b;
    border: 1px solid #ffffff20;
    border-radius: 12px;
    padding: 12px 16px;
    margin-bottom: 8px;
}

[data-baseweb="slider"] [role="slider"] {
    background: #2dd4bf;
    width: 23px;
    height: 23px;
    box-shadow: 0 0 12px #2dd4bf80;
}

[data-baseweb="slider"] [data-testid="stTickBar"] {
    font-size: 15px;
}

/* Sekmeler */
[data-testid="stTabs"] button {
    padding: 12px 20px;
}

[data-testid="stTabs"] button p {
    color: #e0f2fe;
    font-size: 17px;
    font-weight: 600;
}

/* Tahmin butonu */
.stButton > button {
    background: linear-gradient(90deg, #0284c7, #0d9488, #10b981);
    color: white;
    border: 1px solid #5eead4;
    border-radius: 14px;
    min-height: 60px;
    width: 100%;
    padding: 16px 25px;
    box-shadow: 0 5px 25px #14b8a650;
    transition: 0.2s;
}

.stButton > button p {
    font-size: 20px;
    font-weight: 700;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #06b6d4, #10b981);
    color: white;
    transform: translateY(-2px);
    box-shadow: 0 8px 30px #14b8a680;
}

/* Tahmin sonuç kartı */
.result {
    background: linear-gradient(135deg, #ccfbf1, #ecfdf5, #e0f2fe);
    border: 2px solid #2dd4bf;
    border-radius: 22px;
    padding: 28px;
    text-align: center;
    margin-top: 20px;
    box-shadow: 0 0 30px #14b8a630;
}

.result h1 {
    color: #047857;
    font-size: 52px;
    font-weight: 800;
    margin: 10px 0;
}

.result p {
    color: #155e75;
    font-size: 17px;
    font-weight: 600;
}

/* Alt bilgi */
.footer {
    text-align: center;
    color: #cbd5e1;
    font-size: 14px;
    padding: 25px 0 10px;
}

/* Mobil ekran uyumu */
@media (max-width: 600px) {
    .hero h1 {
        font-size: 26px;
    }

    .result h1 {
        font-size: 36px;
    }

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}

</style>
""", unsafe_allow_html=True)

# Ana başlık
st.markdown("""
<div class="hero">
    <div style="font-size:35px;">🏥</div>
    <div class="hero-label">
        AI-POWERED HEALTH ANALYTICS
    </div>
    <h1>Health Insurance Predictor</h1>
    <p>Intelligent Insurance Cost Estimation</p>
</div>
""", unsafe_allow_html=True)

# Model performans kartları
col1, col2, col3, col4 = st.columns(4)

col1.metric("R² Score", "0.9009")
col2.metric("RMSE", "$4,268")
col3.metric("MAE", "$2,517")
col4.metric("Models", "9")

st.divider()

# Uygulama sekmeleri
tab1, tab2, tab3 = st.tabs([
    "🔮 Cost Prediction",
    "📊 Model Performance",
    "ℹ️ About"
])

with tab1:

    st.subheader("Personal Health Profile")

    col1, col2 = st.columns(2, gap="large")

    # Kullanıcı bilgilerini al
    with col1:
        age = st.slider("Age", 18, 64, 35)
        bmi = st.slider("Body Mass Index (BMI)", 16.0, 53.0, 25.0)
        children = st.slider("Number of Children", 0, 5, 0)

    with col2:
        sex = st.selectbox("Gender", ["Female", "Male"])
        smoker = st.selectbox("Smoking Status", ["No", "Yes"])
        region = st.selectbox("Region", [
            "Northeast",
            "Northwest",
            "Southeast",
            "Southwest"
        ])

    # Kullanıcı bilgilerini model formatına dönüştür
    input_data = pd.DataFrame({
        "age": [age],
        "bmi": [bmi],
        "children": [children],
        "sex_male": [int(sex == "Male")],
        "smoker_yes": [int(smoker == "Yes")],
        "region_northwest": [int(region == "Northwest")],
        "region_southeast": [int(region == "Southeast")],
        "region_southwest": [int(region == "Southwest")]
    })

    st.write("")

    # Tahmin butonunu ortala
    left, center, right = st.columns([1, 2, 1])

    with center:
        predict_button = st.button(
            "Calculate Insurance Cost",
            use_container_width=True
        )

    # Model ile tahmin yap
    if predict_button:

        prediction = model.predict(input_data)[0]

        st.markdown(f"""
        <div class="result">
            <p>ESTIMATED INSURANCE COST</p>
            <h1>${prediction:,.2f}</h1>
            <p>Gradient Boosting Regressor</p>
        </div>
        """, unsafe_allow_html=True)

        st.caption(
            "For educational purposes only. "
            "This is not an official insurance quote."
        )

with tab2:

    st.subheader("Model Performance Comparison")

    # Model performans sonuçları
    results = pd.DataFrame({
        "Model": [
            "Gradient Boosting",
            "XGBoost",
            "Decision Tree",
            "Linear Regression",
            "Lasso",
            "Ridge",
            "Extra Tree",
            "ElasticNet",
            "KNeighbors"
        ],
        "R² Score": [
            0.9009, 0.8653, 0.8194,
            0.8069, 0.8069, 0.8060,
            0.7467, 0.3929, 0.0981
        ]
    })

    # Model karşılaştırma grafiği
    st.bar_chart(
        results.set_index("Model"),
        color="#14b8a6"
    )

    # Model sonuç tablosu
    st.dataframe(
        results,
        hide_index=True,
        use_container_width=True
    )

    st.success(
        "Gradient Boosting Regressor achieved "
        "the best test-set performance."
    )

with tab3:

    st.subheader("About the Project")

    st.info("""
    This machine learning application estimates health
    insurance costs using demographic and health-related
    information.
    """)

    st.markdown("""
    **Project Information**

    - Dataset: Medical Insurance Dataset
    - Records: 1,337
    - Input Features: 8
    - Models Evaluated: 9
    - Best Model: Gradient Boosting Regressor
    - Training / Testing Split: 80% / 20%
    - Framework: Streamlit
    """)

# Alt bilgi
st.markdown("""
<div class="footer">
    Developed by <b>Önder Coşkun | Data Scientist</b>
    <br><br>
    MACHINE LEARNING · DATA SCIENCE · PREDICTIVE ANALYTICS
</div>
""", unsafe_allow_html=True)