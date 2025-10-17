def paga_neto(bruto: float, tatim: float = 13.0, sigurime: float = 9.5) -> float:
    if bruto < 0 or not (0 <= tatim <= 100) or not (0 <= sigurime <= 100):
        return -1
    return bruto * (1 - tatim / 100) * (1 - sigurime / 100)

if __name__ == "__main__":
    bruto = float(input("Bruto: "))
    
    zgjidhje = input("Dëshiron të japësh tatim dhe sigurime? (p/j): ").lower()
    if zgjidhje == "p":
        tatim = float(input("Tatim (%): "))
        sigurime = float(input("Sigurime (%): "))
        neto = paga_neto(bruto, tatim, sigurime)
    else:
        neto = paga_neto(bruto)

    if neto == -1:
        print("Të dhëna të pavlefshme")
    else:
        print(f"Neto: {neto:.2f}")
