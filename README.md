# Sem5_JiPP

## Projekt gry na micro:bit

Głównym elementem projektu jest zręcznościowa gra działająca na mikrokontrolerze BBC micro:bit. Rozgrywka polega na ciągłym unikaniu nadciągających przeszkód, a użytkownicy rywalizują o przetrwanie jak najdłuższego czasu na wzór klasycznych automatów. Gdy gracz zakończy swój bieg, wybiera na urządzeniu swój unikalny, trzyliterowy identyfikator za pomocą przycisków A i B.

## Łączność i przesyłanie wyników

Z uwagi na brak modułu Wi-Fi w płytce micro:bit, komunikacja podzielona jest na dwa etapy. Po zakończonej rundzie konsola przesyła identyfikator gracza oraz wynik bezprzewodowo (przez wbudowany moduł **Radio 2,4 GHz**) do **bramki prowadzącego** (drugi micro:bit podłączony do komputera ze skryptem odbiorczym). Następnie bramka przekazuje dane przez internet żądaniem **HTTPS POST (JSON)** bezpośrednio do API w chmurze.

## Technologia

* **Konsola gry:** BBC micro:bit, MakeCode(python) – logika gry, wybór ID gracza i wysyłka radiowa.
* **Bramka prowadzącego:** micro:bit + skrypt pośredniczący (Python / Node.js) – odbiór pakietów radiowych i przesyłanie wyników do API.
* **Backend i aplikacja webowa:** Next.js (Route Handlers + React) hostowane na platformie Vercel.
* **Baza danych:** chmurowa baza PostgreSQL na platformie Neon (połączenie szyfrowane SQL / TLS).
* **Fizyczny wyświetlacz:** Arduino z ekranem OLED/LCD.

## Wizualizacja tablicy liderów

Wszystkie rezultaty zapisane w bazie danych udostępniane są przez API i prezentowane w dwóch miejscach:
* **Online (strona WWW):** globalna tabela wyników w przeglądarce, pobierająca aktualny ranking przez **HTTPS GET (JSON)**.
* **Na stanowisku (fizyczna tablica):** dedykowany wyświetlacz oparty na **Arduino + OLED/LCD**, który pobiera podium najlepszych graczy przez **HTTPS GET (Plain text)** i wyświetla je na żywo.

## Krótki schemat

```text
micro:bit (gra) --[Radio 2,4 GHz]--> Bramka prowadzącego --[HTTPS POST]--> API (Next.js / Vercel) <--> PostgreSQL (Neon)
                                                                                 ^
                                                                                 | [HTTPS GET]
                                                           Strona z rankingiem (WWW) & Wyświetlacz (Arduino)
```
## Architektura systemu (C4)

Plik źródłowy do edycji w draw.io: [cala_architektura_c4.drawio](docs/cala_architektura_c4.drawio)

### Poziom 1 – System Context
![Diagram C4 L1 - Context](<docs/c4-L1 - Context.png>)

### Poziom 2 – Container
![Diagram C4 L2 - Container](<docs/c4-L2 - Container.png>)
