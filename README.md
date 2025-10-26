# cold-energy-audit
Mini-auditorías energéticas para cámaras frigoríficas (MVP).

## Qué hace
- Calcula cargas térmicas (transmisión, infiltraciones, producto).
- Estima consumo eléctrico (kWh/día) y coste (€).
- Simula escenarios y resiliencia ante blackout.
- Genera un informe en Markdown a partir de una plantilla Jinja2 (PDF opcional).

## Requisitos
Python 3.11 recomendado.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Uso rápido
```bash
python src/main.py --input src/examples/intake_example.yaml --out reports/demo
```

Esto generará:
- `reports/demo/report.md`
- Gráficos PNG dentro de `reports/demo/`

*(Opcional)* Convertir a PDF (por ejemplo, con WeasyPrint):
```bash
weasyprint reports/demo/report.md reports/demo/report.pdf
```

## Streamlit (demo ligera)
```bash
streamlit run src/app/streamlit_app.py
```

## Estructura
```
cold-energy-audit/
├─ src/
│  ├─ core/
│  │  ├─ physics.py
│  │  ├─ models.py
│  │  └─ report.py
│  ├─ templates/
│  │  └─ report.md.j2
│  ├─ app/
│  │  └─ streamlit_app.py
│  ├─ examples/
│  │  └─ intake_example.yaml
│  └─ main.py
├─ reports/
├─ data/
├─ tests/
├─ requirements.txt
└─ README.md
```

## Licencia
MIT
