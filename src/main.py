import argparse, yaml
from pathlib import Path
import matplotlib.pyplot as plt
from src.core.models import Intake, Results
from src.core.physics import transmission_load, product_load, infiltration_load, to_kwh_per_day, electrical_from_cooling
from src.core.report import render_markdown

def compute(intake: Intake):
    L, W, H = intake.length_m, intake.width_m, intake.height_m
    A = 2*(L*W + L*H + W*H)  # m2, caja rectangular
    dT = intake.t_outside_C - intake.t_inside_C

    q_trans_W = transmission_load(intake.panel_U_Wm2K, A, dT)
    q_trans_kwh_day = to_kwh_per_day(q_trans_W)

    vol = L*W*H
    q_infil_W = infiltration_load(vol, intake.door_air_changes_per_h, dT)
    q_infil_kwh_day = to_kwh_per_day(q_infil_W)

    q_prod_W = product_load(intake.product_kg_day, intake.product_cp_JkgK, intake.product_t_in_C - intake.t_inside_C)
    q_prod_kwh_day = to_kwh_per_day(q_prod_W)

    q_other_kwh_day = 0.0

    q_total_kwh_day = q_trans_kwh_day + q_infil_kwh_day + q_prod_kwh_day + q_other_kwh_day
    elec_kwh_day = electrical_from_cooling(q_total_kwh_day, intake.COP)
    cost_eur_month = elec_kwh_day * 30 * intake.tariff_eur_kwh

    return Results(
        q_trans_kwh_day=round(q_trans_kwh_day,2),
        q_infil_kwh_day=round(q_infil_kwh_day,2),
        q_prod_kwh_day=round(q_prod_kwh_day,2),
        q_other_kwh_day=round(q_other_kwh_day,2),
        q_total_kwh_day=round(q_total_kwh_day,2),
        elec_kwh_day=round(elec_kwh_day,2),
        cost_eur_month=round(cost_eur_month,2),
    )

def make_charts(res: Results, outdir: Path):
    # Pie chart cargas
    labels = ["Transmisión","Infiltraciones","Producto","Otros"]
    vals = [res.q_trans_kwh_day, res.q_infil_kwh_day, res.q_prod_kwh_day, res.q_other_kwh_day]
    plt.figure()
    plt.pie(vals, labels=labels, autopct='%1.1f%%')
    plt.tight_layout()
    (outdir/"chart_loads.png").parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(outdir/"chart_loads.png", dpi=160)
    plt.close()

    # Escenarios dummy (solo para demo)
    base = res.elec_kwh_day
    escs = {
        "Base": base,
        "+2 cm aislamiento": base*0.95,
        "Reducción 20% aperturas": base*0.9,
        "Mejora COP +10%": base*0.91,
        "Setpoint -2 °C": base*1.05,
    }
    names = list(escs.keys()); values = list(escs.values())
    plt.figure()
    plt.barh(names, values)
    plt.xlabel("kWh/día (eléctrico)")
    plt.tight_layout()
    plt.savefig(outdir/"chart_scenarios.png", dpi=160)
    plt.close()

    # Blackout dummy
    import numpy as np
    t = np.linspace(0, 12, 100)
    temp =  -18 + 2.0*t  # curva ficticia
    plt.figure()
    plt.plot(t, temp)
    plt.axhline(5, linestyle="--")
    plt.xlabel("Horas")
    plt.ylabel("Temperatura (°C)")
    plt.tight_layout()
    plt.savefig(outdir/"chart_blackout.png", dpi=160)
    plt.close()

    return {
        "escenarios": [{"nombre": n, "cambio": "", "kwh_dia": round(v,2),
                        "ahorro_pct": f"{round((1-v/base)*100,1)}%", "comentario": ""} for n,v in escs.items()],
        "blackout": {"t_ini": -18, "hora_limite": "hh:mm", "horas_duracion": 12}
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="YAML con los datos de entrada")
    parser.add_argument("--out", required=True, help="Carpeta de salida para el informe")
    args = parser.parse_args()

    intake_data = yaml.safe_load(Path(args.input).read_text(encoding="utf-8"))
    intake = Intake(**intake_data)
    res = compute(intake)

    outdir = Path(args.out)
    charts_ctx = make_charts(res, outdir)

    context = {
        "cliente": intake_data.get("cliente",""),
        "ubicacion": intake_data.get("ubicacion",""),
        "fecha": intake_data.get("fecha",""),
        "autor": intake_data.get("autor",""),
        "contacto": intake_data.get("contacto",""),
        "intake": intake.model_dump(),
        "res": res.model_dump(),
        "kpi": {
            "consumo_kwh_dia": res.elec_kwh_day,
            "coste_eur_mes": res.cost_eur_month,
            "horas_blackout": charts_ctx["blackout"]["horas_duracion"],
            "ahorro_potencial": "—"
        },
        "escenarios": charts_ctx["escenarios"],
        "blackout": charts_ctx["blackout"],
        "recomendaciones": [
            {"medida":"Mejora aislamiento","inversion":"—","ahorro_anual":"—","payback":"—","prioridad":"Alta"},
            {"medida":"Cortinas de aire","inversion":"—","ahorro_anual":"—","payback":"—","prioridad":"Media"},
        ],
        "conclusiones": {
            "origen_principal":"transmisión",
            "n_medidas_bajas": 2
        }
    }

    from src.core.report import render_markdown
    out_md = outdir/"report.md"
    render_markdown("src/templates", "report.md.j2", context, str(out_md))
    print(f"Informe generado en: {out_md}")

if __name__ == "__main__":
    main()
