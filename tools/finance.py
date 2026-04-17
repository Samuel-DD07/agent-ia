import yfinance as yf

SYMBOLES_FR = {
    "LVMH": "MC.PA",
    "AIR": "AIR.PA",
}


def obtenir_cours_action(symbole):
    symbole = symbole.strip().upper()

    yf_symbol = SYMBOLES_FR.get(symbole, symbole)
    try:
        history = yf.Ticker(yf_symbol).history(period="2d")
        if len(history) < 1:
            return f"Données indisponibles pour '{symbole}'."
        cours = history["Close"][-1]
        variation = 0.0
        if len(history) >= 2:
            variation = ((cours - history["Close"][-2]) / history["Close"][-2]) * 100
        volume = history["Volume"][-1]
        tendance = "+" if variation >= 0 else "-"
        return f"{symbole} {tendance} : {cours:.2f} $ ({variation:+.2f}%) | Volume : {int(volume):,}"
    except Exception as e:
        return f"Erreur pour '{symbole}' : {e}"


def obtenir_cours_crypto(symbole):
    symbole = symbole.strip().upper()
    
    yf_symbol = f"{symbole}-USD"
    try:
        history = yf.Ticker(yf_symbol).history(period="2d")
        if len(history) < 1:
            return f"Données indisponibles pour '{symbole}'."
        cours = history["Close"][-1]
        variation = 0.0
        if len(history) >= 2:
            variation = ((cours - history["Close"][-2]) / history["Close"][-2]) * 100
        tendance = "+" if variation >= 0 else "-"
        return f"{symbole} {tendance} : {cours:.2f} $ ({variation:+.2f}%)"
    except Exception as e:
        return f"Erreur pour '{symbole}' : {e}"
