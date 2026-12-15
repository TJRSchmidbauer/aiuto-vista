# Strom- und Verdrahtungspläne (CYD + 2 × MCP4725, 3 × AA)

| Datei | Inhalt |
|---|---|
| `stromlaufplan_blatt1` | Gesamtübersicht: Energie, CYD (P1/P3/CN1), I²C, 2 × DAC, BNC, Bauteilliste, Pinbelegung |
| `stromlaufplan_blatt2` | Zellfach K1a–K3b, Verbinder W1/W2, S1, MT3608, D1, optionaler Akku-Teiler |
| `stromlaufplan_blatt3` | MCP4725-Modul im Detail, Pull-ups, ADDR, 220 Ω, BNC |
| `verdrahtungsplan_blatt4` | Bauteilansicht: CYD-Rückseite, DAC-Module, Widerstände, BNC-Buchsen |
| `verdrahtungsplan_blatt5` | Bauteilansicht: Zellfach, Schalter, MT3608, Diode, CYD-P1, Inbetriebnahme |
| `Aiuto-Vista_Stromlauf-und_Verdrahtungsplaene.pdf` | alle 5 Blätter in einer Datei |

Quellen: `build_schematic.py`, `build_pictorial.py` (nur Python-Standardbibliothek, `svgkit.py`);
neu erzeugen mit `python3 build_schematic.py && python3 build_pictorial.py`.

**Stand: Entwurf, nicht an realer Hardware geprüft.** Maßgeblich ist immer der Platinenaufdruck:
Reihenfolge und Lage der CYD-Stecker P1/P3/CN1 sowie die Stiftfolge der MCP4725-Module
(OUT GND SCL SDA VCC GND) vor dem Löten am Bauteil kontrollieren.
