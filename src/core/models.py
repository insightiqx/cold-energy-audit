from pydantic import BaseModel, Field
from typing import Optional

class Intake(BaseModel):
    length_m: float = Field(..., gt=0)
    width_m: float = Field(..., gt=0)
    height_m: float = Field(..., gt=0)
    t_inside_C: float
    t_outside_C: float
    panel_U_Wm2K: float = Field(..., gt=0)  # Valor U global aproximado
    door_air_changes_per_h: float = Field(..., ge=0)  # recambios/h por aperturas
    product_kg_day: float = Field(..., ge=0)
    product_t_in_C: float
    product_cp_JkgK: float = 3700.0
    COP: float = Field(..., gt=0)
    tariff_eur_kwh: float = Field(..., gt=0)

class Results(BaseModel):
    q_trans_kwh_day: float
    q_infil_kwh_day: float
    q_prod_kwh_day: float
    q_other_kwh_day: float = 0.0
    q_total_kwh_day: float
    elec_kwh_day: float
    cost_eur_month: float
