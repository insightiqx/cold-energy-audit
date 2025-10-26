import streamlit as st
import yaml
from pathlib import Path
from src.core.models import Intake
from src.main import compute, make_charts

st.title("Mini-auditoría energética – Cámara frigorífica")

with st.form("inputs"):
    length = st.number_input("Largo (m)", value=20.0, min_value=1.0)
    width = st.number_input("Ancho (m)", value=12.0, min_value=1.0)
    height = st.number_input("Alto (m)", value=6.0, min_value=1.0)
    t_in = st.number_input("Tª interior (°C)", value=-18.0, step=0.5)
    t_out = st.number_input("Tª exterior (°C)", value=30.0, step=0.5)
    U = st.number_input("U panel (W/m²K)", value=0.25, min_value=0.05, step=0.01)
    ach = st.number_input("Renovaciones/h por puertas", value=2.0, min_value=0.0, step=0.1)
    prod = st.number_input("Carga diaria (kg)", value=5000.0, min_value=0.0, step=100.0)
    t_prod = st.number_input("Tª entrada producto (°C)", value=5.0, step=0.5)
    COP = st.number_input("COP medio", value=2.0, min_value=0.1, step=0.1)
    tariff = st.number_input("Tarifa (€/kWh)", value=0.18, min_value=0.01, step=0.01)
    submitted = st.form_submit_button("Calcular")

if submitted:
    intake = Intake(
        length_m=length, width_m=width, height_m=height,
        t_inside_C=t_in, t_outside_C=t_out, panel_U_Wm2K=U,
        door_air_changes_per_h=ach, product_kg_day=prod, product_t_in_C=t_prod,
        COP=COP, tariff_eur_kwh=tariff
    )
    res = compute(intake)
    st.subheader("Resultados (estimaciones)")
    st.write(res.model_dump())

    outdir = Path("reports/streamlit_demo")
    charts_ctx = make_charts(res, outdir)
    st.image(str(outdir/"chart_loads.png"))
    st.image(str(outdir/"chart_scenarios.png"))
    st.image(str(outdir/"chart_blackout.png"))

    st.caption("Genera informe con `python src/main.py --input src/examples/intake_example.yaml --out reports/demo`.")
