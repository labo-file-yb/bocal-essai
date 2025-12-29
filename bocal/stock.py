def ajouter(stock, nom, quantite):
    stock[nom] = stock.get(nom, 0) + quantite
    return stock


def retirer(stock, nom, quantite):
    if stock.get(nom, 0) < quantite:
        raise ValueError("stock insuffisant")
    stock[nom] -= quantite
    return stock
