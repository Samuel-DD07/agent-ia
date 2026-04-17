import yfinance as yf

SYMBOLES_FR = {
    "LVMH": "MC.PA",
    "AIR": "AIR.PA",
}

def calculer_portefeuille(input_str):
    """
    Calcule la valeur totale d'un portefeuille d'actions.
    Entrée : "SYMBOLE1:QTE1|SYMBOLE2:QTE2"  ex: "AAPL:10|MSFT:5"
    """
    valeur_totale = 0.0
    valeur_veille = 0.0
    lignes_resultat = []

    for item in input_str.strip().split("|"):
        if ":" not in item:
            continue
        symbole, qte = item.split(":")
        symbole = symbole.strip().upper()
        qte = float(qte.strip())
        yf_symbol = SYMBOLES_FR.get(symbole, symbole)

        try:
            history = yf.Ticker(yf_symbol).history(period="2d")
            if len(history) < 1:
                lignes_resultat.append(f"{symbole} — données indisponibles")
                continue
            cours = history["Close"][-1]
            valeur_ligne = cours * qte
            valeur_totale += valeur_ligne

            if len(history) >= 2:
                valeur_veille += history["Close"][-2] * qte
            else:
                valeur_veille += cours * qte
            lignes_resultat.append(f"{symbole} (x{qte}) : {valeur_ligne:.2f} $ (à {cours:.2f} $/u)")
        except Exception as e:
            lignes_resultat.append(f"{symbole} — Erreur : {e}")

    variation = 0.0
    if valeur_veille > 0:
        variation = ((valeur_totale - valeur_veille) / valeur_veille) * 100
    tendance = "+" if variation >= 0 else "-"

    result = "Détail du portefeuille :\n"
    for l in lignes_resultat:
        result += f"  - {l}\n"
    result += f"\nValeur totale : {valeur_totale:,.2f} $\n"
    result += f"Variation du jour : {tendance} {variation:+.2f}%"
    return result
