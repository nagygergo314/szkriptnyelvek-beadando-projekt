# szkriptnyelvek-beadando-projekt

Nagy Gergő
RXS5S5

Választott feladat:
## Memóriajáték (Pexeso)
A játék 16 darab lefordított kártyából áll.
A játék lényege, hogy megtaláljuk a megegyező párokat a kártyák felfordításával!
Egyszerre csak 2 kártyát fordíthatunk fel. Ha azok nem egyezőek, akkor vissza kell őket fordítanunk és memóriánk segítségével emlékezni rá, hogy az adott lefordított kártyák éppen hol vannak.
A játék nyomon követi, hogy hány pár-felfordítást végeztünk, és mennyi megegyező párt találtunk meg.

## A játék indítása
A játékfájlok letöltését követően a mappájába navigálva a main-py fájl futtatásával indítható a játék.

## A játék működtetése
- Megnyitást követően egy új játék automatikusan elindul.
- Kártyát felfordítani a kártyárakattintással tudunk.
- Új játékot kezdeni az "Új játék" gombra kattintással lehet.
- A játékot bezárni a "Kilépés" gombra kattintva vagy az ablak bezárásával lehet.

## Felhasznált modulok és függvényeik
- Tkinter
	- Tk()
	- Label()
	- Frame()
	- Button()
	- title()
	- resizable()
	- configure()
	- destroy()
	- pack()
	- grid()
	- config()
	- after()
	- after_cancel()
	- mainloop()
	- messagebox.showinfo()
- Random
	- shuffle()