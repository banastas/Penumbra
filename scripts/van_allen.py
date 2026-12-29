"""Radiation dose on an Apollo 11-like trip: arithmetic on published figures.
Every input is quoted from a source listed in results/radiation/RESULTS.md. Doses in rad (1 rad = 10 mGy)."""
import json

# Peak belt dose rates, rad per hour
MODEL_P, MODEL_E = 46.5, 35.5      # AP-8/AE-8 via SPENVIS behind 4 mm aluminum (Maerki 2020): 465 and 355 mSv/h
RADOM_P, RADOM_E = 13.0, 4.0       # measured, Chandrayaan-1 2008, thin shielding (Vadawale et al.)
ORION_P = (0.41, 1.72)             # measured, Artemis I 2022, most and least shielded: 69 and 287 uGy/min

# Worst case: straight through the thickest part of both belts, out and back.
# Time at peak rate is set long on purpose: 15 min inner, 60 min outer, each way.
T_IN, T_OUT = 0.25, 1.0
def worst(p, e): return 2 * (p * T_IN + e * T_OUT)

# Maerki's dose along the Apollo 11 path (belts only), by aluminum thickness in mm -> mSv
PATH = {4: 39.6, 5: 15.5, 6: 5.9, 7: 2.1, 8: 0.8, 10: 0.2, 20: 0.1}
cut = PATH[7] / PATH[4]            # how much 3 more mm removes, used to scale the electron peak
out = {
 "worst_4mm_model": worst(MODEL_P, MODEL_E),
 "worst_thin_measured": worst(RADOM_P, RADOM_E),
 "worst_cm_wall": worst(RADOM_P, MODEL_E * cut),   # protons as measured thin; electrons cut as in PATH
 "path_belts_rad": {k: v / 10 for k, v in PATH.items()},
}
# Realistic: cosmic rays over the mission plus belts along the path
HOURS = 195.3                      # Apollo 11 mission length
GCR = 0.001                        # 1.0 millirad/h in cislunar space (SP-368)
gcr = HOURS * GCR
out["cosmic_rays"] = gcr
out["realistic_low"] = gcr + PATH[20] / 10      # thick wall: belts add almost nothing
out["realistic_high"] = gcr + PATH[7] / 10      # 7 mm wall
PUBLISHED = 0.18
out["ratio_to_published"] = [out["realistic_low"] / PUBLISHED, out["realistic_high"] / PUBLISHED]

# Film: fog density per rad read off Lockheed CR-61281 Fig. C-3 (5 g/cm2): 0.2 density at about 3 rad
# for Plus-X and about 10 rad for Panatomic-X. Limit called seriously degrading: 0.2.
FOG = {"Plus-X": 0.2 / 3, "Panatomic-X": 0.2 / 10}
film = {}
for dose in (0.18, 1.0, 1.14 * 5):  # crew dose; 5x for thin spots; 5x the highest Apollo crew dose
    film[dose] = {k: round(v * dose, 3) for k, v in FOG.items()}
out["film_fog_density"] = film
out["rad_to_reach_0.2"] = {k: 0.2 / v for k, v in FOG.items()}
json.dump(out, open("results/radiation/result.json", "w"), indent=1)
print(json.dumps(out, indent=1))
