"""
Závěrečný projekt – Bucket list cestovatelských přání

- konzolová aplikace pro správu osobního bucket listu cestovatelských přání
- umožňuje přidávat, upravovat, mazat a označovat přání jako splněná, filtrovat podle priority nebo stavu splnění, vyhledávat položky podle textu
a ukládat a načítat data do/z CSV souboru
"""

import csv

# Třída přání – jedna položka bucket listu
class Prani:
    def __init__(self, nazev, zeme, priorita, tagy="", poznamky="", splneno="Ne"):
        self.nazev = nazev
        self.zeme = zeme
        self.priorita = priorita
        self.tagy = tagy
        self.poznamky = poznamky
        self.splneno = splneno

# Třída bucketlist – správa seznamu přání
class BucketList:
    def __init__(self, soubor="bucket_list.csv"):
        self.soubor = soubor
        self.prani = []
        self.hlavicky = ["IDX", "NÁZEV", "ZEMĚ", "PRIORITA", "TAGY", "POZNÁMKY", "SPLNĚNO"]
        self.nacist()

    # Načtení CSV souboru
    def nacist(self):
        try:
            with open(self.soubor, encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for r in reader:
                    self.prani.append(
                        Prani(
                            r["NÁZEV"],
                            r["ZEMĚ"],
                            int(r["PRIORITA"]),
                            r.get("TAGY", ""),
                            r.get("POZNÁMKY", ""),
                            r.get("SPLNĚNO", "Ne"),
                        )
                    )
        except FileNotFoundError:
            pass
        except ValueError:
            print("Chybná data v CSV.")

    # Uložení CSV souboru
    def ulozit(self):
        with open(self.soubor, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(self.hlavicky[1:])
            for p in self.prani:
                writer.writerow([p.nazev, p.zeme, p.priorita, p.tagy, p.poznamky, p.splneno])
        print("Data byla uložena.")

    # Tabulka
    @staticmethod
    def zkrat(text, sirka):
        text = str(text)
        return text if len(text) <= sirka else text[:sirka - 3] + "..."

    def spocitej_sirky(self, data):
        sirky = [len(h) for h in self.hlavicky]
        for r in data:
            for i, h in enumerate(r):
                sirky[i] = max(sirky[i], len(str(h)))
        return sirky

    def vypis_tabulku(self, seznam=None):
        if seznam is None:
            seznam = self.prani
        if not seznam:
            print("Seznam je prázdný.")
            return

        data = []
        for i, p in enumerate(seznam):
            data.append([i, p.nazev, p.zeme, p.priorita, p.tagy, p.poznamky, p.splneno])

        sirky = self.spocitej_sirky(data)
        cara = "+" + "+".join("-" * (s + 2) for s in sirky) + "+"
        print(cara)
        print("|" + "|".join(f" {self.hlavicky[i].ljust(sirky[i])} " for i in range(len(self.hlavicky))) + "|")
        print(cara)
        for r in data:
            print("|" + "|".join(f" {self.zkrat(r[i], sirky[i]).ljust(sirky[i])} " for i in range(len(r))) + "|")
        print(cara)

    # Přidání přání
    def pridat(self):
        while True:
            nazev = input("Název: ").strip()
            if nazev:
                break
            print("Název je povinný, zadej prosím.")

        zeme = input("Země: ").strip() or "Neznámo"

        while True:
            priorita = input("Priorita (1–5): ").strip()
            if priorita.isdigit() and 1 <= int(priorita) <= 5:
                priorita = int(priorita)
                break
            print("Priorita je povinná, zadej číslo 1–5.")

        tagy = input("Tagy: ").strip()
        poznamky = input("Poznámky: ").strip()
        self.prani.append(Prani(nazev, zeme, priorita, tagy, poznamky))
        print("Přání bylo přidáno.")
        self.ulozit()

    # Úprava přání
    def upravit(self):
        try:
            index = int(input("Zadej index přání k úpravě: "))
            if not (0 <= index < len(self.prani)):
                print("Neplatný index.")
                return
            p = self.prani[index]
            print("Enter = ponechat původní hodnotu")
            novy_nazev = input(f"Název [{p.nazev}]: ").strip()
            if novy_nazev:
                p.nazev = novy_nazev
            nova_zeme = input(f"Země [{p.zeme}]: ").strip()
            if nova_zeme:
                p.zeme = nova_zeme
            while True:
                nova_priorita = input(f"Priorita [{p.priorita}]: ").strip()
                if not nova_priorita:
                    break
                if nova_priorita.isdigit() and 1 <= int(nova_priorita) <= 5:
                    p.priorita = int(nova_priorita)
                    break
                print("Zadej číslo 1–5.")
            nove_tagy = input(f"Tagy [{p.tagy}]: ").strip()
            if nove_tagy:
                p.tagy = nove_tagy
            nove_poznamky = input(f"Poznámky [{p.poznamky}]: ").strip()
            if nove_poznamky:
                p.poznamky = nove_poznamky
            print("Přání bylo upraveno.")
            self.ulozit()
        except ValueError:
            print("Neplatný vstup.")

    # Smazání přání
    def smazat(self):
        try:
            index = int(input("Zadej index přání ke smazání: "))
            if not (0 <= index < len(self.prani)):
                print("Neplatný index.")
                return
            del self.prani[index]
            print("Přání bylo smazáno.")
            self.ulozit()
        except ValueError:
            print("Neplatný vstup.")

    # Označení přání jako splněné
    def splnit(self):
        try:
            index = int(input("Zadej index přání ke splnění: "))
            if not (0 <= index < len(self.prani)):
                print("Neplatný index.")
                return
            self.prani[index].splneno = "Ano"
            print("Přání bylo označeno jako splněné.")
            self.ulozit()
        except ValueError:
            print("Neplatný vstup.")

    # Filtrování a vyhledávání
    def filtrovat_prioritu(self):
        try:
            p = int(input("Zadej prioritu (1–5): "))
            self.vypis_tabulku([x for x in self.prani if x.priorita == p])
        except ValueError:
            print("Neplatná priorita.")

    def filtrovat_splneno(self):
        stav = input("Stav (Ano/Ne): ").strip().lower()
        self.vypis_tabulku([x for x in self.prani if x.splneno.lower() == stav])

    def vyhledat(self):
        text = input("Hledaný text: ").lower()
        vysledek = [p for p in self.prani if text in p.nazev.lower() or text in p.zeme.lower() or text in p.tagy.lower() or text in p.poznamky.lower()]
        self.vypis_tabulku(vysledek)

# Menu
def menu():
    print("""
1 – Vypsat položky
2 – Přidat položku
3 – Upravit položku
4 – Smazat položku
5 – Označit přání jako splněné
6 – Filtrovat podle priority
7 – Filtrovat podle splnění
8 – Vyhledávání
S – Uložit
Q – Konec
""")

# Hlavní program v konzoli
bucket = BucketList()

# Testovací data
bucket.prani.append(Prani("Roadtrip po Islandu", "Island", 1, "příroda", "polární záře"))
bucket.prani.append(Prani("New York city break", "USA", 3, "město", "vánoční atmosféra", "Ano"))
bucket.prani.append(Prani("Safari v Keni", "Keňa", 2, "zvířata", "národní parky"))

while True:
    menu()
    volba = input("Volba: ").upper()

    if volba == "1":
        bucket.vypis_tabulku()
    elif volba == "2":
        bucket.pridat()
    elif volba == "3":
        bucket.upravit()
    elif volba == "4":
        bucket.smazat()
    elif volba == "5":
        bucket.splnit()
    elif volba == "6":
        bucket.filtrovat_prioritu()
    elif volba == "7":
        bucket.filtrovat_splneno()
    elif volba == "8":
        bucket.vyhledat()
    elif volba == "S":
        bucket.ulozit()
    elif volba == "Q":
        bucket.ulozit()
        print("Konec programu.")
        break
    else:
        print("Neplatná volba.")
