"""Estimation simple de production et d'économies d'une installation photovoltaïque.

E_annuelle = P_crete x H_ensoleillement x 365 x PR
Valeurs par défaut calées pour retrouver l'étude (609,7 kWc -> ~955 MWh/an -> ~1,15 MDH/an) ;
elles sont données en paramètres : remplacer par vos données d'irradiation (PVGIS/Meteonorm) et le tarif réel.
Le dimensionnement détaillé de l'étude a été fait sous MATLAB/Simulink ; ce script sert de vérification rapide.
"""
import argparse


def annual_energy_mwh(kwp, peak_sun_hours, pr):
    return kwp * peak_sun_hours * 365 * pr / 1000


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kwp", type=float, default=609.7)
    ap.add_argument("--psh", type=float, default=5.36, help="heures équivalentes plein soleil par jour (kWh/m2/j)")
    ap.add_argument("--pr", type=float, default=0.80, help="performance ratio")
    ap.add_argument("--tariff", type=float, default=1.204, help="valeur de l'énergie évitée (DH/kWh)")
    a = ap.parse_args()

    e = annual_energy_mwh(a.kwp, a.psh, a.pr)
    print(f"Puissance crête          : {a.kwp:.1f} kWc")
    print(f"Production annuelle      : {e:,.0f} MWh/an  ({e*1000/a.kwp:,.0f} kWh/kWc/an)")
    print(f"Économies potentielles   : {e*1000*a.tariff/1e6:.2f} MDH/an")
    print("\nSensibilité au performance ratio :")
    for pr in (0.70, 0.75, 0.80, 0.85):
        ee = annual_energy_mwh(a.kwp, a.psh, pr)
        print(f"  PR={pr:.2f} -> {ee:,.0f} MWh/an | {ee*1000*a.tariff/1e6:.2f} MDH/an")


if __name__ == "__main__":
    main()
