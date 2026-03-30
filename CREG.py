# ==========================================================
# FINAL HLA IMMUNOLOGICAL ANALYZER (FULL VERSION)
# ==========================================================

import math

# -------------------- CREG DATA ----------------------------

CREG_DICT = {

    "A1_CREG": ["A1", "A11", "A29", "A30", "A31", "A36", "A80"],
    "A2_CREG": ["A2", "A23", "A24", "A68", "A69", "B57", "B58"],
    "A3_CREG": ["A11", "A25", "A26", "A32", "A33", "A34", "A66", "A68", "A69", "A74"],

    "B5_CREG": ["B18", "B35", "B46", "B51", "B52", "B53", "B57", "B58",
                "B62", "B63", "B71", "B72", "B75", "B76", "B77", "B78"],

    "B12_CREG": ["B13", "B41", "B44", "B45", "B47", "B49", "B50", "B60", "B61"],

    "B7_CREG": ["B7", "B8", "B13", "B27", "B41", "B42", "B47", "B48",
                "B54", "B55", "B56", "B60", "B61", "B73", "B81"],

    "B8_CREG": ["B8", "B38", "B39", "B59", "B64", "B65", "B67"]
}

# -------------------- EPITOPE DATA -------------------------

EPITOPE_DICT = {

    "Aw4": ["A23", "A24", "A25", "A32"],

    "Bw4": ["B5", "B5102", "B5103", "B13", "B17", "B2703", "B2705",
            "B37", "B38", "B44", "B47", "B49", "B51", "B52",
            "B53", "B57", "B58", "B59", "B63", "B77"],

    "Bw6": ["B7", "B703", "B8", "B14", "B18", "B22", "B2708",
            "B35", "B39", "B3901", "B3902", "B40", "B4005",
            "B41", "B42", "B45", "B46", "B48", "B50",
            "B54", "B55", "B56", "B60", "B61", "B62",
            "B64", "B65", "B67", "B70", "B71", "B72",
            "B73", "B75", "B76", "B78", "B81", "B82"]
}

# -------------------- INPUT -------------------------------

def get_input():
    user_input = input("\nEnter antibodies: ")
    return [x.strip().upper() for x in user_input.split(",") if x.strip()]

# -------------------- ANALYSIS ----------------------------

def analyze(data_dict, antibodies):
    return {k: [ab for ab in antibodies if ab in v] for k, v in data_dict.items()}

# -------------------- Z-SCORE -----------------------------

def compute_z(scores_dict):
    scores = [len(v) for v in scores_dict.values()]

    mean = sum(scores) / len(scores)
    sd = math.sqrt(sum((x - mean) ** 2 for x in scores) / len(scores)) or 1

    z = {k: round((len(v) - mean) / sd, 2) for k, v in scores_dict.items()}
    return z

# -------------------- INTERPRETATION ----------------------

def interpret_z(z):
    if z > 2:
        return "🔥 Strong dominant"
    elif z > 1:
        return "Moderate dominance"
    elif z >= -1:
        return "Background"
    else:
        return "Low significance"

# -------------------- DISPLAY -----------------------------

def display(creg, epitope, z_creg, z_epi):

    print("\n🧬 CREG ANALYSIS")
    print("=" * 50)

    for k, v in creg.items():
        if v:
            print(f"{k} → {', '.join(v)} | Z={z_creg[k]} ({interpret_z(z_creg[k])})")

    print("\n🔥 Dominant CREG:", max(z_creg, key=z_creg.get))

    print("\n🧬 EPITOPE ANALYSIS")
    print("=" * 50)

    for k, v in epitope.items():
        if v:
            print(f"{k} → {', '.join(v)} | Z={z_epi[k]} ({interpret_z(z_epi[k])})")

    print("\n🔥 Dominant EPITOPE:", max(z_epi, key=z_epi.get))

# -------------------- MAIN -------------------------------

def main():
    print("\n🔬 FINAL IMMUNOLOGY ANALYZER\n")

    antibodies = get_input()

    creg = analyze(CREG_DICT, antibodies)
    epitope = analyze(EPITOPE_DICT, antibodies)

    z_creg = compute_z(creg)
    z_epi = compute_z(epitope)

    display(creg, epitope, z_creg, z_epi)


if __name__ == "__main__":
    main()