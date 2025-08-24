# Třída pro reprezentaci pojištěné osoby
class Pojisteny:
    def __init__(self, jmeno, prijmeni, vek, telefonni_cislo):
        """
        Konstruktor pro inicializaci objektu pojištěné osoby.
        """
        self.jmeno = jmeno
        self.prijmeni = prijmeni
        self.vek = vek
        self.telefonni_cislo = telefonni_cislo

    def __str__(self):
        """
        Metoda pro výpis informací o pojištěné osobě.
        """
        return f"{self.jmeno} {self.prijmeni}, Věk: {self.vek}, Telefon: {self.telefonni_cislo}"


# Třída pro správu evidence pojištěných
class EvidencePojistenych:
    def __init__(self):
        """
        Konstruktor inicializuje kolekci pro ukládání pojištěných.
        """
        self.seznam_pojistenych = []

    def pridej_pojisteneho(self, pojisteny):
        """Přidá novou pojištěnou osobu do seznamu."""
        self.seznam_pojistenych.append(pojisteny)

    def vypis_vsechny_pojistene(self):
        """Vrátí seznam všech evidovaných pojištěných."""
        return self.seznam_pojistenych

    def vyhledej_pojisteneho(self, jmeno, prijmeni):
        """Vyhledá pojištěného podle jména a příjmení."""
        for pojisteny in self.seznam_pojistenych:
            if pojisteny.jmeno.lower() == jmeno.lower() and pojisteny.prijmeni.lower() == prijmeni.lower():
                return pojisteny
        return None


# --- Hlavní logika a interakce s uživatelem (SoC) ---
def zadej_validovany_udaj(prompt):
    """
    Zajišťuje, že zadaná hodnota není prázdná.
    """
    while True:
        vstup = input(prompt)
        if vstup.strip():
            return vstup
        else:
            print("Zadaná hodnota nesmí být prázdná. Zkuste to znovu.")


def pridej_pojisteneho_z_konzole(evidence):
    """Zpracuje vstup pro přidání nového pojištěného."""
    print("\n--- Přidání nového pojištěného ---")
    jmeno = zadej_validovany_udaj("Zadejte jméno: ")
    prijmeni = zadej_validovany_udaj("Zadejte příjmení: ")

    while True:
        vek_text = zadej_validovany_udaj("Zadejte věk: ")
        if vek_text.isdigit() and int(vek_text) > 0:
            vek = int(vek_text)
            break
        else:
            print("Neplatný věk. Zadejte kladné celé číslo.")

    telefon = zadej_validovany_udaj("Zadejte telefonní číslo: ")

    evidence.pridej_pojisteneho(Pojisteny(jmeno, prijmeni, vek, telefon))
    print("\nPojištěný byl úspěšně přidán.")


def vypis_pojistene_z_konzole(evidence):
    """Vypíše všechny evidované pojištěné."""
    print("\n--- Seznam všech pojištěných ---")
    seznam = evidence.vypis_vsechny_pojistene()

    if not seznam:
        print("Žádní pojištění nejsou evidováni.")
    else:
        for pojisteny in seznam:
            print(pojisteny)


def vyhledej_pojisteneho_v_konzoli(evidence):
    """Zpracuje vstup pro vyhledání pojištěného."""
    print("\n--- Vyhledání pojištěného ---")
    jmeno = zadej_validovany_udaj("Zadejte jméno pojištěného: ")
    prijmeni = zadej_validovany_udaj("Zadejte příjmení pojištěného: ")

    nalezeny = evidence.vyhledej_pojisteneho(jmeno, prijmeni)

    if nalezeny:
        print(f"\nNalezený pojištěný: {nalezeny}")
    else:
        print("\nPojištěný s daným jménem a příjmením nebyl nalezen.")


def main():
    """Hlavní smyčka aplikace."""
    evidence = EvidencePojistenych()

    print("--------------------------")
    print("  Evidence pojištěných")
    print("--------------------------")

    while True:
        print("\nVyberte si akci:")
        print("1 - Přidat nového pojištěného")
        print("2 - Vypsat všechny pojištěné")
        print("3 - Vyhledat pojištěného")
        print("4 - Konec")

        volba = input("Vaše volba: ").strip()

        if volba == '1':
            pridej_pojisteneho_z_konzole(evidence)
        elif volba == '2':
            vypis_pojistene_z_konzole(evidence)
        elif volba == '3':
            vyhledej_pojisteneho_v_konzoli(evidence)
        elif volba == '4':
            print("\nAplikace se ukončuje. Děkujeme za použití.")
            break
        else:
            print("\nNeplatná volba, zkuste to znovu.")

        if volba != '4':
            input("\nStiskněte Enter pro návrat do menu.")


if __name__ == "__main__":
    main()
