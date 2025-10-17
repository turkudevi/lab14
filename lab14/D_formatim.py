def format_numrin(vlera: float, shifra: int = 2, monedha: str = "Lek") -> str:
    if shifra < 0 or shifra > 4:
        return "-1"
    format_string = f"{{:,.{shifra}f}} {monedha}"
    return format_string.format(vlera)

if __name__ == "__main__":
    shuma = float(input("Shuma: "))
    
    shifra_input = input("Shifra decimale (Enter për parazgjedhje): ")
    monedha_input = input("Monedha (Enter për Lek): ")
    
    # Vendos vlera sipas inputit
    shifra = int(shifra_input) if shifra_input else 2
    monedha = monedha_input if monedha_input else "Lek"
    
    rezultati = format_numrin(shuma, shifra, monedha)
    
    if rezultati == "-1":
        print("Gabim")
    else:
        print(rezultati)
