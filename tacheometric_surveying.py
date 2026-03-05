import math

import matplotlib
matplotlib.use("Agg")  # Non-interactive backend required for Streamlit Cloud
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

# ─────────────────────────────────────────────
# Page configuration
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Tacheometric Surveying – Problem 7",
    page_icon="📐",
    layout="wide",
)

# ─────────────────────────────────────────────
# Custom CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

.main { background: #0f1117; }

/* Hero banner */
.hero {
    background: linear-gradient(135deg, #1a1f35 0%, #0d2137 50%, #1a1f35 100%);
    border: 1px solid #2a3a5c;
    border-radius: 16px;
    padding: 28px 36px;
    margin-bottom: 28px;
    text-align: center;
}
.hero h1 { font-size: 2rem; font-weight: 700; color: #e8f4ff; margin: 0 0 8px; }
.hero p  { color: #8ab4d4; font-size: 0.95rem; margin: 0; }

/* Cards */
.card {
    background: linear-gradient(145deg, #161b2e, #0e1520);
    border: 1px solid #252f4a;
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 18px;
}
.card h3 { color: #60a4dc; font-size: 1rem; font-weight: 600; margin: 0 0 14px; letter-spacing: .5px; }

/* Result metric boxes */
.metric-box {
    background: linear-gradient(135deg, #0f3460, #16213e);
    border: 1px solid #1e4b8a;
    border-radius: 10px;
    padding: 14px 18px;
    margin: 6px 0;
    text-align: center;
}
.metric-label { font-size: 0.75rem; color: #7fa8cb; text-transform: uppercase; letter-spacing: 1px; }
.metric-value { font-size: 1.4rem; font-weight: 700; color: #54d0ff; margin-top: 4px; }
.metric-unit  { font-size: 0.8rem; color: #5b8eaa; }

/* Step table */
.step-table { width: 100%; border-collapse: collapse; margin-top: 8px; }
.step-table th {
    background: #1b2745;
    color: #7fc8f8;
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: .6px;
    padding: 8px 12px;
    border-bottom: 2px solid #2a3a5c;
    text-align: left;
}
.step-table td {
    padding: 7px 12px;
    font-size: 0.875rem;
    color: #c8dff0;
    border-bottom: 1px solid #1e2c44;
}
.step-table tr:hover td { background: #1a2540; }

/* Formula highlight */
.formula {
    background: #0b1a2e;
    border-left: 3px solid #2196F3;
    border-radius: 6px;
    padding: 10px 16px;
    font-family: 'Courier New', monospace;
    color: #82d0ff;
    font-size: 0.9rem;
    margin: 8px 0;
    white-space: pre-wrap;
}

/* Section divider */
.section-title {
    font-size: 0.85rem;
    font-weight: 600;
    color: #4a7fa5;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin: 18px 0 8px;
    padding-bottom: 4px;
    border-bottom: 1px solid #1e3050;
}

/* Final answer box */
.answer-box {
    background: linear-gradient(135deg, #003d1a, #002510);
    border: 2px solid #00b84c;
    border-radius: 14px;
    padding: 20px 28px;
    text-align: center;
    margin: 16px 0;
}
.answer-box .label { font-size: 0.9rem; color: #69e89a; letter-spacing: 1px; }
.answer-box .value { font-size: 2.6rem; font-weight: 700; color: #00e676; margin: 6px 0 0; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# Helper functions
# ─────────────────────────────────────────────
def dms_to_deg(degrees, minutes, seconds=0):
    return degrees + minutes / 60 + seconds / 3600

def reduced_bearing_components(bearing_deg, quadrant):
    """Return (lat_sign, dep_sign) based on quadrant letter pair e.g. 'SE'"""
    q = quadrant.upper()
    lat_sign = 1 if q[0] == 'N' else -1
    dep_sign = 1 if q[1] == 'E' else -1
    return lat_sign, dep_sign


# ─────────────────────────────────────────────
# Hero
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <h1>📐 Tacheometric Surveying · Problem 7</h1>
  <p>Stadia tacheometer with anallatic lens · Instrument constant k = 100 · Find length CD</p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# Sidebar – Inputs
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Input Parameters")
    st.markdown("---")

    st.markdown("### 🗺️ Known Coordinates")
    col1, col2 = st.columns(2)
    with col1:
        Ax = st.number_input("A – Northing (N)", value=112.8, step=0.1, format="%.2f")
        Bx = st.number_input("B – Northing (N)", value=198.5, step=0.1, format="%.2f")
    with col2:
        Ay = st.number_input("A – Westing (W)", value=106.4, step=0.1, format="%.2f")
        By = st.number_input("B – Westing (W)", value=292.6, step=0.1, format="%.2f")

    st.markdown("---")
    st.markdown("### 🔭 Station A → C")
    HI_A = st.number_input("Height of Instrument (HI_A)", value=1.48, step=0.01, format="%.2f")

    col1, col2, col3 = st.columns(3)
    with col1:
        bear_AC_d = st.number_input("Bearing AC °", value=126, step=1)
    with col2:
        bear_AC_m = st.number_input("Bearing AC ′", value=30, step=1)
    with col3:
        bear_AC_s = st.number_input("Bearing AC ″", value=0, step=1)

    col1, col2 = st.columns(2)
    with col1:
        va_AC_d = st.number_input("Vert Angle °", value=12, step=1, key="va_AC_d")
        va_AC_m = st.number_input("Vert Angle ′", value=10, step=1, key="va_AC_m")
        va_AC_sign = st.selectbox("Elevation (+/-)", ["+", "-"], index=0, key="va_AC_sign")

    sr_AC = st.text_input("Staff Readings (top, mid, bot)", value="0.77, 1.60, 2.43")

    st.markdown("---")
    st.markdown("### 🔭 Station B → D")
    HI_B = st.number_input("Height of Instrument (HI_B)", value=1.42, step=0.01, format="%.2f")

    col1, col2, col3 = st.columns(3)
    with col1:
        bear_BD_d = st.number_input("Bearing BD °", value=184, step=1)
    with col2:
        bear_BD_m = st.number_input("Bearing BD ′", value=45, step=1)
    with col3:
        bear_BD_s = st.number_input("Bearing BD ″", value=0, step=1)

    col1, col2 = st.columns(2)
    with col1:
        va_BD_d = st.number_input("Vert Angle °", value=10, step=1, key="va_BD_d")
        va_BD_m = st.number_input("Vert Angle ′", value=30, step=1, key="va_BD_m")
        va_BD_sign = st.selectbox("Elevation (+/-)", ["+", "-"], index=1, key="va_BD_sign")

    sr_BD = st.text_input("Staff Readings (top, mid, bot)", value="0.86, 1.84, 2.82")

    st.markdown("---")
    k = st.number_input("Instrument Constant (k)", value=100, step=1)


# ─────────────────────────────────────────────
# Parse inputs & compute
# ─────────────────────────────────────────────
try:
    sr_AC_list = [float(x.strip()) for x in sr_AC.split(",")]
    sr_BD_list = [float(x.strip()) for x in sr_BD.split(",")]
    if len(sr_AC_list) != 3 or len(sr_BD_list) != 3:
        raise ValueError("Need exactly 3 readings")
    staff_intercept_AC = sr_AC_list[2] - sr_AC_list[0]
    staff_intercept_BD = sr_BD_list[2] - sr_BD_list[0]
except Exception:
    st.error("⚠️ Staff readings must be three comma-separated numbers, e.g. 0.77, 1.60, 2.43")
    st.stop()

# Bearings in degrees
bearing_AC = dms_to_deg(bear_AC_d, bear_AC_m, bear_AC_s)
bearing_BD = dms_to_deg(bear_BD_d, bear_BD_m, bear_BD_s)

# Vertical angles
va_AC = dms_to_deg(va_AC_d, va_AC_m)
if va_AC_sign == "-":
    va_AC = -va_AC
va_BD = dms_to_deg(va_BD_d, va_BD_m)
if va_BD_sign == "-":
    va_BD = -va_BD

# Reduced bearing for AC  (126°30′ → S53°30′E)
def to_reduced(full_bearing_deg):
    b = full_bearing_deg % 360
    if 0 <= b < 90:
        return b, "NE"
    elif 90 <= b < 180:
        return 180 - b, "SE"
    elif 180 <= b < 270:
        return b - 180, "SW"
    else:
        return 360 - b, "NW"

rb_AC, q_AC = to_reduced(bearing_AC)
rb_BD, q_BD = to_reduced(bearing_BD)

# Distances using tacheometric formula: D = k * s * cos²(θ)
dist_AC = k * staff_intercept_AC * (math.cos(math.radians(va_AC))) ** 2
dist_BD = k * staff_intercept_BD * (math.cos(math.radians(va_BD))) ** 2

# Latitude & Departure
lat_sign_AC, dep_sign_AC = reduced_bearing_components(q_AC[0] + q_AC[1], q_AC)
lat_sign_BD, dep_sign_BD = reduced_bearing_components(q_BD[0] + q_BD[1], q_BD)

lat_AC = lat_sign_AC * dist_AC * math.cos(math.radians(rb_AC))
dep_AC = dep_sign_AC * dist_AC * math.sin(math.radians(rb_AC))

lat_BD = lat_sign_BD * dist_BD * math.cos(math.radians(rb_BD))
dep_BD = dep_sign_BD * dist_BD * math.sin(math.radians(rb_BD))

# Coordinates of C (from A)
# A is (Northing=+Ax, Easting=-Ay) in N-E system; Westing means easting is negative
A_N, A_E = Ax, -Ay
B_N, B_E = Bx, -By

C_N = A_N + lat_AC
C_E = A_E + dep_AC
D_N = B_N + lat_BD
D_E = B_E + dep_BD

# Length CD
DX = dep_AC + abs(dep_BD) if dep_sign_BD == -1 else dep_AC - dep_BD
# More robust: just use C and D coordinates directly
DX_coord = D_E - C_E
CX_coord = C_N - D_N
length_CD = math.sqrt(DX_coord**2 + CX_coord**2)


# ─────────────────────────────────────────────
# Layout columns
# ─────────────────────────────────────────────
left_col, right_col = st.columns([1, 1.1], gap="large")


# ─────────────────────────────────────────────
# LEFT – Step-by-step workings
# ─────────────────────────────────────────────
with left_col:
    st.markdown('<div class="section-title">Step-by-Step Solution</div>', unsafe_allow_html=True)

    # Step 1: Distances
    st.markdown('<div class="card"><h3>① Tacheometric Distances</h3>', unsafe_allow_html=True)
    st.markdown(f"""
<div class="formula">D = k × s × cos²(θ)

Distance AC = {k} × ({staff_intercept_AC:.2f}) × cos²({va_AC:.4f}°)
           = {dist_AC:.2f} m

Distance BD = {k} × ({staff_intercept_BD:.2f}) × cos²({va_BD:.4f}°)
           = {dist_BD:.2f} m</div>
""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Step 2: Reduced bearings
    st.markdown('<div class="card"><h3>② Reduced Bearings</h3>', unsafe_allow_html=True)
    st.markdown(f"""
<div class="formula">Bearing AC = {bear_AC_d}°{bear_AC_m}′  →  Reduced = {q_AC[0]}{rb_AC:.2f}°{q_AC[1]}
Bearing BD = {bear_BD_d}°{bear_BD_m}′  →  Reduced = {q_BD[0]}{rb_BD:.2f}°{q_BD[1]}</div>
""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Step 3: Latitude & Departure table
    st.markdown('<div class="card"><h3>③ Latitude & Departure</h3>', unsafe_allow_html=True)
    st.markdown(f"""
<table class="step-table">
  <tr>
    <th>Line</th><th>Latitude</th><th>Departure</th>
  </tr>
  <tr>
    <td>AC</td>
    <td>{lat_sign_AC:+} {dist_AC:.2f} cos {rb_AC:.2f}° = <b>{lat_AC:+.2f} m</b></td>
    <td>{dep_sign_AC:+} {dist_AC:.2f} sin {rb_AC:.2f}° = <b>{dep_AC:+.2f} m</b></td>
  </tr>
  <tr>
    <td>BD</td>
    <td>{lat_sign_BD:+} {dist_BD:.2f} cos {rb_BD:.2f}° = <b>{lat_BD:+.2f} m</b></td>
    <td>{dep_sign_BD:+} {dist_BD:.2f} sin {rb_BD:.2f}° = <b>{dep_BD:+.2f} m</b></td>
  </tr>
</table>
""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Step 4: Coordinates of C and D
    st.markdown('<div class="card"><h3>④ Coordinates of C & D</h3>', unsafe_allow_html=True)
    st.markdown(f"""
<div class="formula">Coordinates of C:
  Latitude  (N) = {A_N:.2f} + ({lat_AC:+.2f}) = {C_N:.2f} m (Northing)
  Departure (E) = {A_E:.2f} + ({dep_AC:+.2f}) = {C_E:.2f} m (Easting)

Coordinates of D:
  Latitude  (N) = {B_N:.2f} + ({lat_BD:+.2f}) = {D_N:.2f} m (Northing)
  Departure (E) = {B_E:.2f} + ({dep_BD:+.2f}) = {D_E:.2f} m (Easting)</div>
""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Step 5: Length CD
    st.markdown('<div class="card"><h3>⑤ Length CD</h3>', unsafe_allow_html=True)
    st.markdown(f"""
<div class="formula">ΔE (DX) = E_D – E_C = {D_E:.2f} – ({C_E:.2f}) = {DX_coord:.2f} m
ΔN (CX) = N_C – N_D = {C_N:.2f} – ({D_N:.2f}) = {CX_coord:.2f} m

Length CD = √(ΔE² + ΔN²)
          = √({DX_coord:.2f}² + {CX_coord:.2f}²)
          = {length_CD:.2f} m</div>
""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Final answer
    st.markdown(f"""
<div class="answer-box">
  <div class="label">🎯 FINAL ANSWER – LENGTH OF CD</div>
  <div class="value">{length_CD:.2f} m</div>
</div>
""", unsafe_allow_html=True)

    # Metric cards
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f"""
<div class="metric-box">
  <div class="metric-label">Distance AC</div>
  <div class="metric-value">{dist_AC:.2f}</div>
  <div class="metric-unit">metres</div>
</div>""", unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
<div class="metric-box">
  <div class="metric-label">Distance BD</div>
  <div class="metric-value">{dist_BD:.2f}</div>
  <div class="metric-unit">metres</div>
</div>""", unsafe_allow_html=True)

    c3, c4 = st.columns(2)
    with c3:
        st.markdown(f"""
<div class="metric-box">
  <div class="metric-label">ΔEasting (DX)</div>
  <div class="metric-value">{DX_coord:.2f}</div>
  <div class="metric-unit">metres</div>
</div>""", unsafe_allow_html=True)
    with c4:
        st.markdown(f"""
<div class="metric-box">
  <div class="metric-label">ΔNorthing (CX)</div>
  <div class="metric-value">{CX_coord:.2f}</div>
  <div class="metric-unit">metres</div>
</div>""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# RIGHT – Graph
# ─────────────────────────────────────────────
with right_col:
    st.markdown('<div class="section-title">Traverse Plot (N-E Coordinate System)</div>', unsafe_allow_html=True)

    fig, ax = plt.subplots(figsize=(7, 7))
    fig.patch.set_facecolor('#0e1520')
    ax.set_facecolor('#111827')

    # Grid
    ax.grid(color='#1e2c44', linestyle='--', linewidth=0.6, alpha=0.6)
    ax.set_axisbelow(True)

    pts = {
        'A': (A_E, A_N),
        'B': (B_E, B_N),
        'C': (C_E, C_N),
        'D': (D_E, D_N),
    }
    colors = {'A': '#54d0ff', 'B': '#ff9f54', 'C': '#a8ff78', 'D': '#ff6b9d'}

    # Draw sight lines A→C and B→D (dashed)
    ax.plot([A_E, C_E], [A_N, C_N], '--', color='#316fa8', linewidth=1.2, alpha=0.7, label='Sight AC')
    ax.plot([B_E, D_E], [B_N, D_N], '--', color='#8b5e3c', linewidth=1.2, alpha=0.7, label='Sight BD')

    # Draw line CD (main result)
    ax.plot([C_E, D_E], [C_N, D_N], '-', color='#00e676', linewidth=2.8, label=f'CD = {length_CD:.2f} m', zorder=5)

    # Faint reference lines between A-B
    ax.plot([A_E, B_E], [A_N, B_N], ':', color='#555f7a', linewidth=1.0, alpha=0.5, label='A-B baseline')

    # North arrow
    ax.annotate('', xy=(min(A_E, B_E, C_E, D_E) - 15, max(A_N, B_N, C_N, D_N) + 5),
                xytext=(min(A_E, B_E, C_E, D_E) - 15, max(A_N, B_N, C_N, D_N) - 15),
                arrowprops=dict(arrowstyle='->', color='#aacfe8', lw=2))
    ax.text(min(A_E, B_E, C_E, D_E) - 15, max(A_N, B_N, C_N, D_N) + 8, 'N',
            color='#aacfe8', fontsize=14, fontweight='bold', ha='center')

    # CD annotation
    mid_E = (C_E + D_E) / 2
    mid_N = (C_N + D_N) / 2
    ax.annotate(f'CD = {length_CD:.2f} m',
                xy=(mid_E, mid_N),
                xytext=(mid_E + 20, mid_N + 10),
                fontsize=9.5,
                color='#00e676',
                fontweight='bold',
                arrowprops=dict(arrowstyle='->', color='#00e676', lw=1.2))

    # Plot points
    for name, (ex, ny) in pts.items():
        ax.scatter(ex, ny, s=120, color=colors[name], zorder=6, edgecolors='white', linewidths=0.8)
        offset_e = 8
        offset_n = 8
        ax.text(ex + offset_e, ny + offset_n, name,
                fontsize=13, fontweight='bold', color=colors[name],
                bbox=dict(boxstyle='round,pad=0.25', facecolor='#0e1520', edgecolor=colors[name], alpha=0.85))
        ax.text(ex + offset_e, ny - 12,
                f'({ex:.1f}E, {ny:.1f}N)',
                fontsize=7.2, color='#7fa8cb')

    # Labels and ticks
    ax.set_xlabel('Easting (m)', color='#7fa8cb', fontsize=10)
    ax.set_ylabel('Northing (m)', color='#7fa8cb', fontsize=10)
    ax.set_title('Traverse Plot: Stations A, B → Points C, D', color='#c8dff0',
                 fontsize=12, fontweight='bold', pad=14)
    ax.tick_params(colors='#4a6580', labelsize=8)
    for spine in ax.spines.values():
        spine.set_edgecolor('#1e2c44')

    # Legend
    ax.legend(facecolor='#111827', edgecolor='#2a3a5c',
              labelcolor='#c8dff0', fontsize=8.5, loc='lower right')

    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)  # Free memory after rendering

    # ─── Summary table ──────────────────────
    st.markdown('<div class="section-title">📋 Coordinate Summary</div>', unsafe_allow_html=True)

    summary = pd.DataFrame({
        'Point': ['A', 'B', 'C', 'D'],
        'Northing (m)': [f"{A_N:.3f}", f"{B_N:.3f}", f"{C_N:.3f}", f"{D_N:.3f}"],
        'Easting (m)':  [f"{A_E:.3f}", f"{B_E:.3f}", f"{C_E:.3f}", f"{D_E:.3f}"],
    })
    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True,
    )
