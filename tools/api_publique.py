import requests

API_URL = "https://api.frankfurter.app/latest"


def convertir_devise(input_str):
    """Conversion de devises. Entrée : "montant,FROM,TO" ex: "100,USD,EUR" """
    parties = input_str.strip().split(",")
    montant = float(parties[0])
    from_dev = parties[1].strip().upper()
    to_dev = parties[2].strip().upper()

    response = requests.get(API_URL, params={"amount": montant, "from": from_dev, "to": to_dev}, timeout=5)
    if response.status_code != 200:
        return f"Erreur API : {response.status_code}"
    data = response.json()
    converti = data["rates"][to_dev]
    taux = converti / montant
    return f"{montant:.2f} {from_dev} = {converti:.2f} {to_dev}\nTaux : 1 {from_dev} = {taux:.4f} {to_dev}"


def obtenir_taux_du_jour(devise_base="EUR"):
    """Taux du jour pour une devise de base. Entrée : code devise ex "EUR" """
    devise_base = devise_base.strip().upper()
    response = requests.get(API_URL, params={"from": devise_base}, timeout=5)
    if response.status_code != 200:
        return f"Erreur API : {response.status_code}"
    data = response.json()

    devises = ["USD", "GBP", "JPY", "CHF", "CAD", "AUD", "CNY"]
    result = f"Taux du {data['date']} — Base : {devise_base}\n"
    for dev in devises:
        if dev in data["rates"] and dev != devise_base:
            result += f"  1 {devise_base} = {data['rates'][dev]:.4f} {dev}\n"
    return result
