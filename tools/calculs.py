def calculer_tva(input_str):
    """Calcule TVA et TTC. Entrée : "prix_ht,taux" ex: "100,20" """
    parties = input_str.strip().split(",")
    ht, taux = float(parties[0]), float(parties[1])
    montant_tva = ht * (taux / 100)
    ttc = ht + montant_tva
    return f"HT: {ht:.2f}€  TVA({taux}%): {montant_tva:.2f}€  TTC: {ttc:.2f}€"


def calculer_interets_composes(input_str):
    """Intérêts composés. Entrée : "capital,taux_annuel,années" """
    c, t, n = input_str.strip().split(",")
    capital, taux, duree = float(c), float(t), int(n)
    final = capital * ((1 + taux / 100) ** duree)
    return f"Capital final : {final:,.2f}€ (gain : {final - capital:,.2f}€)"


def calculer_marge(input_str):
    """Marge commerciale. Entrée : "prix_vente,cout_achat" """
    pv, ca = input_str.strip().split(",")
    marge = float(pv) - float(ca)
    taux = (marge / float(ca)) * 100
    return f"Marge : {marge:.2f}€ | Taux : {taux:.1f}%"


def calculer_mensualite_pret(input_str):
    """Mensualité de prêt. Entrée : "capital,taux_annuel,durée_mois" """
    c, t, d = input_str.strip().split(",")
    K, r, n = float(c), float(t) / 100 / 12, int(d)
    M = K * (r * (1 + r) ** n) / ((1 + r) ** n - 1)
    return f"Mensualité : {M:.2f}€/mois | Coût total : {M * n:,.2f}€"
