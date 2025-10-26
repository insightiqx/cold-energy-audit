# Mini Auditoría Energética – Cold Store Audit

> Herramienta en Python para estimar el consumo energético, pérdidas térmicas y autonomía ante cortes eléctricos en **cámaras frigoríficas industriales**.  
> Desarrollado por [InsightIQx](https://github.com/insightiqx) – proyecto MVP en evolución.

---

## Qué hace

- Calcula cargas térmicas: **transmisión**, **infiltraciones**, **producto**.  
- Estima consumo eléctrico (**kWh/día**) y coste (**€/mes**).  
- Simula mejoras de eficiencia: COP, aislamiento, aperturas, setpoint.  
- Evalúa la **resiliencia ante blackout** (horas hasta +5 °C).  
- Genera un **informe automático** en Markdown/PDF con tablas y gráficos.  
- Incluye una **demo interactiva** en *Streamlit*.

---

## Ejemplo rápido

```bash
python src/main.py --input src/examples/intake_example.yaml --out reports/demo
