## Snake Game (Python)

Gra Snake napisana w Pythonie z wykorzystaniem biblioteki `turtle`. Gracz steruje wężem, zbiera jedzenie i zdobywa punkty, a gra kończy się po kolizji z własnym ogonem. Projekt wykorzystuje programowanie obiektowe, podział na moduły oraz dynamiczną zmianę prędkości w zależności od poziomu trudności.

---

## Cel projektu

Celem projektu jest stworzenie klasycznej gry Snake, która:

- wykorzystuje programowanie obiektowe (OOP),
- posiada oddzielne moduły: Snake, Food, Scoreboard,
- obsługuje kolizje i logikę gry,
- umożliwia wybór poziomu trudności,
- implementuje teleportację przez krawędzie ekranu,
- dynamicznie zwiększa długość węża.

Projekt prezentuje umiejętność pracy z modułami, klasami, pętlą gry oraz grafiką w Pythonie.

---

## Technologie

- **Python 3**
- **turtle** – grafika i obsługa ruchu
- **time** – kontrola prędkości gry
- **random** – losowanie pozycji jedzenia

---

## Zrzuty ekranu

### Ekran główny - Poziom trudności

![Wybór poziomu trudności](images/menu_i_poziom_trudnosci.PNG)
*Ekran startowy gry Snake z oknem wyboru poziomu trudności. Gracz może rozpocząć rozgrywkę w trybie „easy” lub „hard”, co wpływa na prędkość węża i dynamikę gry.*



### Rozgrywka

![Widok podczas gry](images/gra.PNG)
*Widok rozgrywki: wąż porusza się po planszy, zbierając jedzenie i zwiększając swoją długość. Na górze ekranu wyświetlany jest aktualny wynik.*



### GAME OVER

![Widok po przegranej - Game Over](images/Game_Over.PNG)
*Ekran końcowy wyświetlany po kolizji węża z własnym ogonem. Komunikat „GAME OVER” informuje o zakończeniu gry.*



---

## Funkcjonalności

- Sterowanie strzałkami.
- Zbieranie jedzenia i zwiększanie długości węża.
- System punktacji.
- Teleportacja przez krawędzie ekranu.
- Kolizja z własnym ogonem kończy grę.
- Dwa poziomy trudności:
  - **easy** – stała prędkość,
  - **hard** – prędkość rośnie wraz z wynikiem.

---

## Struktura projektu

- `main.py` – główna pętla gry i logika sterowania.
- `snake.py` – klasa węża, ruch, kolizje, teleportacja.
- `food.py` – generowanie jedzenia w losowych miejscach.
- `scoreboard.py` – wyświetlanie wyniku i komunikatów.

---

## Uruchomienie

Wymagania: Python 3.x

Uruchomienie gry:

```bash
python main.py
```

---

## Możliwe ulepszenia

- zapis najwyższego wyniku,
- animacje i efekty graficzne,
- dźwięki kolizji i zbierania jedzenia.
