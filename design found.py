import streamlit as st
import math
import numpy as np

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Terzaghi Bearing Capacity",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── CSS Styling ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@400;500;600;700&family=Share+Tech+Mono&family=Exo+2:wght@300;400;600;800&display=swap');

:root {
    --steel: #1a2332;
    --steel-mid: #243447;
    --steel-light: #2e4057;
    --amber: #f5a623;
    --amber-dim: #c47f0c;
    --cyan: #00d4ff;
    --cyan-dim: #0099bb;
    --green: #39ff14;
    --green-dim: #28b80f;
    --red: #ff4444;
    --text: #e8edf5;
    --text-dim: #8fa3bc;
    --border: #2e4057;
}

* { box-sizing: border-box; }

.stApp {
    background: var(--steel) !important;
    font-family: 'Exo 2', sans-serif;
}

/* Hide Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 1.5rem 2rem 2rem 2rem !important; max-width: 1200px; }

/* ── Header ── */
.eng-header {
    background: linear-gradient(135deg, #0d1b2a 0%, #1a2e44 50%, #0d1b2a 100%);
    border: 1px solid var(--amber);
    border-radius: 8px;
    padding: 1.2rem 2rem;
    margin-bottom: 1.5rem;
    display: flex;
    align-items: center;
    gap: 1.5rem;
    position: relative;
    overflow: hidden;
}
.eng-header::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, transparent, var(--amber), var(--cyan), var(--amber), transparent);
}
.header-icon {
    font-size: 3rem;
    filter: drop-shadow(0 0 12px rgba(245,166,35,0.7));
}
.header-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: 2.2rem;
    font-weight: 700;
    color: var(--amber);
    letter-spacing: 2px;
    line-height: 1.1;
    text-shadow: 0 0 20px rgba(245,166,35,0.4);
}
.header-sub {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.8rem;
    color: var(--cyan);
    letter-spacing: 3px;
    margin-top: 0.2rem;
    opacity: 0.8;
}
.header-badge {
    margin-left: auto;
    background: rgba(245,166,35,0.1);
    border: 1px solid var(--amber);
    border-radius: 4px;
    padding: 0.4rem 0.8rem;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.7rem;
    color: var(--amber);
    letter-spacing: 2px;
    text-align: center;
}

/* ── Section Cards ── */
.section-card {
    background: linear-gradient(145deg, #1e3040, #243447);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1.2rem 1.5rem;
    margin-bottom: 1rem;
}
.section-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1rem;
    font-weight: 600;
    color: var(--cyan);
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 0.8rem;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid rgba(0,212,255,0.2);
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* ── Input Labels ── */
.stNumberInput label, .stSelectbox label, .stRadio label {
    font-family: 'Rajdhani', sans-serif !important;
    font-weight: 600 !important;
    color: var(--text) !important;
    font-size: 0.9rem !important;
    letter-spacing: 1px !important;
}

/* ── Input Fields ── */
.stNumberInput input {
    background: #0d1b2a !important;
    border: 1px solid var(--steel-light) !important;
    border-radius: 4px !important;
    color: var(--cyan) !important;
    font-family: 'Share Tech Mono', monospace !important;
    font-size: 1rem !important;
}
.stNumberInput input:focus {
    border-color: var(--amber) !important;
    box-shadow: 0 0 0 2px rgba(245,166,35,0.2) !important;
}

/* ── Selectbox ── */
.stSelectbox > div > div {
    background: #0d1b2a !important;
    border: 1px solid var(--steel-light) !important;
    color: var(--cyan) !important;
    font-family: 'Share Tech Mono', monospace !important;
}

/* ── Buttons ── */
.stButton > button {
    width: 100%;
    font-family: 'Rajdhani', sans-serif !important;
    font-weight: 700 !important;
    letter-spacing: 3px !important;
    font-size: 1rem !important;
    border-radius: 5px !important;
    transition: all 0.2s ease !important;
    padding: 0.6rem 1.5rem !important;
}
.stButton:first-child > button {
    background: linear-gradient(135deg, #d4880a, #f5a623) !important;
    color: #0d1b2a !important;
    border: none !important;
    box-shadow: 0 4px 15px rgba(245,166,35,0.3) !important;
}
.stButton:first-child > button:hover {
    background: linear-gradient(135deg, #f5a623, #ffc044) !important;
    box-shadow: 0 6px 25px rgba(245,166,35,0.5) !important;
    transform: translateY(-1px) !important;
}
.stButton:last-child > button {
    background: transparent !important;
    color: var(--text-dim) !important;
    border: 1px solid var(--steel-light) !important;
}
.stButton:last-child > button:hover {
    border-color: var(--red) !important;
    color: var(--red) !important;
}

/* ── Result Panel ── */
.result-panel {
    background: linear-gradient(145deg, #0d1b2a, #162030);
    border: 1px solid var(--amber);
    border-radius: 8px;
    padding: 1.5rem;
    margin-top: 0.5rem;
    position: relative;
    overflow: hidden;
}
.result-panel::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, var(--amber), transparent);
}
.result-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.72rem;
    color: var(--text-dim);
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 0.3rem;
}
.result-value {
    font-family: 'Rajdhani', sans-serif;
    font-size: 2.8rem;
    font-weight: 800;
    letter-spacing: 1px;
    line-height: 1;
    margin-bottom: 0.2rem;
}
.result-unit {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.8rem;
    color: var(--text-dim);
    letter-spacing: 2px;
}
.qu-value { color: var(--cyan); text-shadow: 0 0 20px rgba(0,212,255,0.4); }
.qa-value { color: var(--green); text-shadow: 0 0 20px rgba(57,255,20,0.4); }

/* ── Factors Table ── */
.factor-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 0.6rem;
    margin-top: 0.8rem;
}
.factor-item {
    background: #0d1b2a;
    border: 1px solid var(--border);
    border-radius: 4px;
    padding: 0.6rem 0.8rem;
    text-align: center;
}
.factor-name {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.75rem;
    color: var(--text-dim);
    letter-spacing: 1px;
    margin-bottom: 0.2rem;
}
.factor-val {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    color: var(--amber);
}

/* ── Formula Box ── */
.formula-box {
    background: #0a1520;
    border: 1px solid rgba(0,212,255,0.2);
    border-left: 3px solid var(--cyan);
    border-radius: 4px;
    padding: 1rem 1.2rem;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.82rem;
    color: var(--text-dim);
    line-height: 1.9;
    margin-top: 0.8rem;
}
.formula-box span { color: var(--amber); }
.formula-box em { color: var(--cyan); font-style: normal; }

/* ── Warning / Info ── */
.info-bar {
    background: rgba(0,212,255,0.05);
    border: 1px solid rgba(0,212,255,0.2);
    border-radius: 4px;
    padding: 0.6rem 1rem;
    font-size: 0.8rem;
    color: var(--text-dim);
    font-family: 'Rajdhani', sans-serif;
    margin-top: 0.5rem;
    letter-spacing: 0.5px;
}

/* ── Footer ── */
.eng-footer {
    text-align: center;
    margin-top: 2rem;
    padding-top: 1rem;
    border-top: 1px solid var(--border);
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.7rem;
    color: var(--text-dim);
    letter-spacing: 2px;
}

/* ── Divider ── */
hr { border-color: var(--border) !important; margin: 0.5rem 0 !important; }

/* ── Selectbox dropdown ── */
div[data-baseweb="select"] span {
    color: var(--cyan) !important;
    font-family: 'Share Tech Mono', monospace !important;
}

/* ── Radio ── */
.stRadio > div { gap: 0.3rem !important; }
.stRadio > div > label {
    background: #0d1b2a !important;
    border: 1px solid var(--border) !important;
    border-radius: 4px !important;
    padding: 0.3rem 0.8rem !important;
    color: var(--text-dim) !important;
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 0.85rem !important;
    letter-spacing: 1px !important;
    cursor: pointer !important;
    transition: all 0.15s !important;
}
.stRadio > div > label:has(input:checked) {
    border-color: var(--amber) !important;
    color: var(--amber) !important;
    background: rgba(245,166,35,0.1) !important;
}

/* Tooltip-style caption */
.stCaption { color: var(--text-dim) !important; font-size: 0.72rem !important; }
</style>
""", unsafe_allow_html=True)


# ─── Terzaghi Bearing Capacity Factors ─────────────────────────────────────────
def get_terzaghi_factors(phi_deg: float) -> tuple[float, float, float]:
    """
    Compute Terzaghi bearing capacity factors Nc, Nq, Nγ
    using Terzaghi's original formulas.
    """
    phi_rad = math.radians(phi_deg)

    if phi_deg == 0:
        Nc = 5.14
        Nq = 1.0
        Ng = 0.0
    else:
        # Kp (passive pressure coefficient approximation by Terzaghi)
        # Nq = e^(π·tan(φ)) · tan²(45 + φ/2)
        Nq = math.exp(math.pi * math.tan(phi_rad)) * (math.tan(math.radians(45 + phi_deg / 2))) ** 2
        Nc = (Nq - 1) / math.tan(phi_rad)
        Ng = (Nq - 1) * math.tan(1.4 * phi_rad)  # Terzaghi original Nγ

    return Nc, Nq, Ng


# ─── Bearing Capacity Calculation ──────────────────────────────────────────────
def calculate_bearing_capacity(
    B: float, L: float, Df: float,
    c: float, phi: float, gamma: float, FS: float,
    shape: str
) -> dict:
    Nc, Nq, Ng = get_terzaghi_factors(phi)

    # Terzaghi shape factors
    if shape == "Strip (B/L → 0)":
        sc, sq, sg = 1.0, 1.0, 1.0
        q_ult = c * Nc + gamma * Df * Nq + 0.5 * gamma * B * Ng
        formula_label = "Strip: q_ult = c·Nc + γ·Df·Nq + 0.5·γ·B·Nγ"
    elif shape == "Square (B = L)":
        sc, sq, sg = 1.3, 1.0, 0.8
        q_ult = 1.3 * c * Nc + gamma * Df * Nq + 0.4 * gamma * B * Ng
        formula_label = "Square: q_ult = 1.3c·Nc + γ·Df·Nq + 0.4·γ·B·Nγ"
    elif shape == "Circular (B = D)":
        sc, sq, sg = 1.3, 1.0, 0.6
        q_ult = 1.3 * c * Nc + gamma * Df * Nq + 0.3 * gamma * B * Ng
        formula_label = "Circular: q_ult = 1.3c·Nc + γ·Df·Nq + 0.3·γ·B·Nγ"
    else:  # Rectangular
        if L > 0 and B > 0:
            sc = 1 + 0.3 * (B / L)
            sg = 1 - 0.2 * (B / L)
        else:
            sc, sg = 1.0, 1.0
        sq = 1.0
        q_ult = sc * c * Nc + gamma * Df * Nq + 0.5 * sg * gamma * B * Ng
        formula_label = "Rectangular: q_ult = sc·c·Nc + γ·Df·Nq + 0.5·sγ·γ·B·Nγ"

    q_net_ult = q_ult - gamma * Df
    q_allow = q_net_ult / FS + gamma * Df

    return {
        "Nc": Nc, "Nq": Nq, "Ng": Ng,
        "sc": sc, "sq": sq, "sg": sg,
        "q_ult": q_ult,
        "q_net_ult": q_net_ult,
        "q_allow": q_allow,
        "formula_label": formula_label,
    }


# ─── Session State Init ─────────────────────────────────────────────────────────
def init_state():
    defaults = dict(B=1.5, L=1.5, Df=1.0, c=20.0, phi=25.0, gamma=18.0, FS=3.0)
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v
    if "result" not in st.session_state:
        st.session_state.result = None
    if "shape" not in st.session_state:
        st.session_state.shape = "Square (B = L)"

init_state()

# ─── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="eng-header">
    <div class="header-icon">🏗️</div>
    <div>
        <div class="header-title">TERZAGHI BEARING CAPACITY</div>
        <div class="header-sub">SHALLOW FOUNDATION ANALYSIS · กำลังรับน้ำหนักฐานรากตื้น</div>
    </div>
    <div class="header-badge">
        REV 2.0<br>kPa · SI
    </div>
</div>
""", unsafe_allow_html=True)

# ─── Layout ────────────────────────────────────────────────────────────────────
col_input, col_result = st.columns([1.1, 1], gap="large")

with col_input:
    # ── Foundation Geometry ──
    st.markdown('<div class="section-title">📐 ขนาดและความลึกฐานราก</div>', unsafe_allow_html=True)

    shape = st.radio(
        "รูปทรงฐานราก",
        ["Strip (B/L → 0)", "Square (B = L)", "Circular (B = D)", "Rectangular (B × L)"],
        index=["Strip (B/L → 0)", "Square (B = L)", "Circular (B = D)", "Rectangular (B × L)"].index(st.session_state.shape),
        horizontal=True,
        key="shape"
    )

    g1, g2, g3 = st.columns(3)
    with g1:
        B = st.number_input("B — ความกว้าง (m)", min_value=0.1, max_value=50.0,
                            value=st.session_state.B, step=0.1, format="%.2f", key="B")
    with g2:
        label_L = "L — ความยาว (m)" if shape == "Rectangular (B × L)" else "L — (ไม่ใช้)"
        L = st.number_input(label_L, min_value=0.1, max_value=200.0,
                            value=st.session_state.L, step=0.1, format="%.2f",
                            disabled=(shape != "Rectangular (B × L)"), key="L")
    with g3:
        Df = st.number_input("Df — ความลึก (m)", min_value=0.0, max_value=30.0,
                             value=st.session_state.Df, step=0.1, format="%.2f", key="Df")

    st.markdown("---")

    # ── Soil Parameters ──
    st.markdown('<div class="section-title">🔬 คุณสมบัติดิน (Soil Parameters)</div>', unsafe_allow_html=True)

    s1, s2 = st.columns(2)
    with s1:
        c = st.number_input("c — แรงยึดเกาะ (kPa)", min_value=0.0, max_value=500.0,
                            value=st.session_state.c, step=1.0, format="%.1f", key="c")
        gamma = st.number_input("γ — หน่วยน้ำหนักดิน (kN/m³)", min_value=10.0, max_value=25.0,
                                value=st.session_state.gamma, step=0.5, format="%.1f", key="gamma")
    with s2:
        phi = st.number_input("φ — มุมเสียดทาน (°)", min_value=0.0, max_value=45.0,
                              value=st.session_state.phi, step=0.5, format="%.1f", key="phi")
        FS = st.number_input("FS — ค่าความปลอดภัย", min_value=1.0, max_value=10.0,
                             value=st.session_state.FS, step=0.5, format="%.1f", key="FS")

    st.markdown("")

    # ── Buttons ──
    b1, b2 = st.columns([2, 1])
    with b1:
        calc = st.button("⚙  คำนวณกำลังรับน้ำหนัก", use_container_width=True)
    with b2:
        clear = st.button("↺  ล้างค่า", use_container_width=True)

    if clear:
        for k in ["B", "L", "Df", "c", "phi", "gamma", "FS"]:
            del st.session_state[k]
        st.session_state.result = None
        st.session_state.shape = "Square (B = L)"
        st.rerun()

    if calc:
        if phi > 0 and shape == "Strip (B/L → 0)" and c == 0:
            st.warning("⚠️ Strip footing ควรมี c > 0 หรือ φ > 0 เพื่อผลลัพธ์ที่ถูกต้อง")
        res = calculate_bearing_capacity(B, L if shape == "Rectangular (B × L)" else B, Df, c, phi, gamma, FS, shape)
        st.session_state.result = res

    # ── Formula Reference ──
    st.markdown('<div class="section-title" style="margin-top:1rem;">📋 สูตร Terzaghi</div>', unsafe_allow_html=True)
    st.markdown("""
<div class="formula-box">
<em>ปัจจัยกำลังรับน้ำหนัก (Bearing Capacity Factors):</em><br>
<span>Nq</span> = e<sup>π·tanφ</sup> · tan²(45 + φ/2)<br>
<span>Nc</span> = (Nq − 1) / tan(φ)<br>
<span>Nγ</span> = (Nq − 1) · tan(1.4φ)<br>
<br>
<em>กำลังรับน้ำหนักประลัย (General Shear Failure):</em><br>
<span>Strip :</span>       q_ult = c·Nc + γ·Df·Nq + 0.5·γ·B·Nγ<br>
<span>Square :</span>      q_ult = 1.3c·Nc + γ·Df·Nq + 0.4·γ·B·Nγ<br>
<span>Circular :</span>    q_ult = 1.3c·Nc + γ·Df·Nq + 0.3·γ·B·Nγ<br>
<span>Rectangular :</span> q_ult = sc·c·Nc + γ·Df·Nq + 0.5·sγ·γ·B·Nγ<br>
<br>
<em>กำลังรับน้ำหนักที่ยอมให้:</em><br>
<span>q_net,ult</span> = q_ult − γ·Df<br>
<span>q_allow</span>   = q_net,ult / FS + γ·Df
</div>
""", unsafe_allow_html=True)

# ─── Results Column ────────────────────────────────────────────────────────────
with col_result:
    st.markdown('<div class="section-title">📊 ผลการคำนวณ</div>', unsafe_allow_html=True)

    res = st.session_state.result

    if res is None:
        st.markdown("""
<div style="
    background: #0d1b2a;
    border: 1px dashed #2e4057;
    border-radius: 8px;
    padding: 3rem 2rem;
    text-align: center;
    margin-top: 0.5rem;
">
    <div style="font-size:3rem;margin-bottom:1rem;opacity:0.4;">⚙️</div>
    <div style="font-family:'Share Tech Mono',monospace;font-size:0.8rem;color:#8fa3bc;letter-spacing:2px;">
        กรอกค่าพารามิเตอร์<br>และกด คำนวณ
    </div>
</div>
""", unsafe_allow_html=True)
    else:
        # ── q_ultimate ──
        st.markdown(f"""
<div class="result-panel" style="margin-bottom:0.8rem;">
    <div class="result-label">▸ กำลังรับน้ำหนักประลัย</div>
    <div class="result-value qu-value">{res['q_ult']:,.2f}</div>
    <div class="result-unit">kPa  ·  q<sub>ultimate</sub></div>
</div>
""", unsafe_allow_html=True)

        # ── q_net_ultimate ──
        st.markdown(f"""
<div class="result-panel" style="margin-bottom:0.8rem;border-color:#2e4057;">
    <div class="result-label">▸ กำลังรับน้ำหนักสุทธิประลัย</div>
    <div class="result-value" style="color:#00d4ff;font-size:2rem;text-shadow:0 0 15px rgba(0,212,255,0.3);">{res['q_net_ult']:,.2f}</div>
    <div class="result-unit">kPa  ·  q<sub>net,ultimate</sub></div>
</div>
""", unsafe_allow_html=True)

        # ── q_allowable ──
        st.markdown(f"""
<div class="result-panel" style="margin-bottom:0.8rem;border-color:#39ff14;">
    <div class="result-label">▸ กำลังรับน้ำหนักที่ยอมให้</div>
    <div class="result-value qa-value">{res['q_allow']:,.2f}</div>
    <div class="result-unit">kPa  ·  q<sub>allowable</sub>  (FS = {FS:.1f})</div>
</div>
""", unsafe_allow_html=True)

        # ── Bearing Capacity Factors ──
        st.markdown('<div class="section-title" style="margin-top:1.2rem;">📐 ค่า Bearing Capacity Factors</div>', unsafe_allow_html=True)
        st.markdown(f"""
<div class="factor-grid">
    <div class="factor-item">
        <div class="factor-name">Nc</div>
        <div class="factor-val">{res['Nc']:.3f}</div>
    </div>
    <div class="factor-item">
        <div class="factor-name">Nq</div>
        <div class="factor-val">{res['Nq']:.3f}</div>
    </div>
    <div class="factor-item">
        <div class="factor-name">Nγ</div>
        <div class="factor-val">{res['Ng']:.3f}</div>
    </div>
</div>
""", unsafe_allow_html=True)

        # ── Shape Factors ──
        st.markdown('<div class="section-title" style="margin-top:1rem;">📦 Shape Factors</div>', unsafe_allow_html=True)
        st.markdown(f"""
<div class="factor-grid">
    <div class="factor-item">
        <div class="factor-name">sc</div>
        <div class="factor-val">{res['sc']:.3f}</div>
    </div>
    <div class="factor-item">
        <div class="factor-name">sq</div>
        <div class="factor-val">{res['sq']:.3f}</div>
    </div>
    <div class="factor-item">
        <div class="factor-name">sγ</div>
        <div class="factor-val">{res['sg']:.3f}</div>
    </div>
</div>
""", unsafe_allow_html=True)

        # ── Summary ──
        st.markdown(f"""
<div class="info-bar" style="margin-top:1rem;">
    ✔ สูตรที่ใช้: {res['formula_label']}
</div>
<div class="info-bar">
    ⚠ สูตร Terzaghi ใช้สำหรับ General Shear Failure เท่านั้น · ควรตรวจสอบโดยวิศวกรที่มีใบอนุญาต
</div>
""", unsafe_allow_html=True)

# ─── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="eng-footer">
    TERZAGHI SHALLOW FOUNDATION CALCULATOR  ·  คำนวณตามทฤษฎีของ Terzaghi (1943)  ·  หน่วย SI / kPa
</div>
""", unsafe_allow_html=True)
