"""
Funciones de cálculo simplificadas para cámaras frigoríficas.
NOTA: Son modelos de primer orden para auditorías rápidas.
"""

from dataclasses import dataclass
import math

AIR_RHO = 1.2          # kg/m3
AIR_CP = 1.005         # kJ/(kg·K)
PRODUCT_CP = 3.7e3     # J/(kg·K) -> 3.7 kJ/kgK comida aprox
W_TO_KWH = 1/3600000   # 1 W·s to kWh
SEC_PER_H = 3600

def transmission_load(U: float, area: float, deltaT: float) -> float:
    """Carga de transmisión (W)."""
    return U * area * deltaT

def product_load(mass_kg: float, cp_JkgK: float, deltaT: float, latent_Jkg: float = 0.0) -> float:
    """Carga térmica por enfriar producto (W promedio si se reparte en una hora)."""
    Q_J = mass_kg * (cp_JkgK * deltaT + latent_Jkg)
    # por defecto, distribuimos en 1 hora para obtener W promedio
    return Q_J / SEC_PER_H

def infiltration_load(volume_m3: float, air_changes_per_h: float, deltaT: float) -> float:
    """
    Carga por infiltraciones aproximada (W).
    Simplificado: masa de aire renovada por hora * cp * deltaT.
    """
    m_dot = AIR_RHO * volume_m3 * air_changes_per_h / SEC_PER_H  # kg/s
    Q_W = m_dot * (AIR_CP * 1000) * deltaT                       # W (AIR_CP kJ → J)
    return Q_W

def to_kwh_per_day(power_W: float) -> float:
    """Convierte potencia media (W) a energía diaria (kWh/día)."""
    return power_W * W_TO_KWH * 24

def electrical_from_cooling(cooling_kwh_day: float, COP: float) -> float:
    """Convierte demanda de frío (kWh/día) a consumo eléctrico (kWh/día)."""
    return cooling_kwh_day / max(COP, 0.1)

def blackout_hours_until(temp_start_C: float, temp_limit_C: float, UA_WK: float, volume_m3: float, load_W: float = 0.0) -> float:
    """
    Estimación muy simple del tiempo hasta alcanzar temp_limit sin aporte de frío.
    Modelo RC lumped: C * dT/dt = UA*(Text - T) + cargas internas.
    Aquí pedimos UA y suponemos Text fija y cargas internas = load_W.
    Para MVP, pedimos deltaT efectiva y UA equivalente ya calculados fuera.
    """
    # Placeholder lineal: si no hay capacidad térmica modelada, devolvemos una heurística
    # Se recomienda sustituir por tu modelo más detallado si ya lo tienes.
    # A falta de datos, devolvemos 0 para evitar falsas expectativas.
    return max(0.0, 0.0)
