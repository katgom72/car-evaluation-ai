Projekt wykorzystuje model **Machine Learning** (Random Forest) wytrenowany na zbiorze danych [UCI Car Evaluation](https://archive.ics.uci.edu/dataset/19/car+evaluation). 
Link do projektu sztucznej inteligencji: https://colab.research.google.com/drive/15E2pVB64bV801WvvXhrusCXrBDAjcU4Q?usp=sharing

### O projekcie
Interfejs pozwala użytkownikowi ocenić parametry samochodu według jego własnych odczuć. Model analizuje te dane i klasyfikuje pojazd do jednej z kategorii: **unacc, acc, good, vgood**.

### Technologie
- **Python (Flask)**: Backend obsługujący model AI.
- **JavaScript (Vanilla)**: Interfejs użytkownika.
- **Scikit-learn**: Model klasyfikacji.

### Jak uruchomić lokalnie?
1. Zainstaluj wymagania: `pip install -r requirements.txt` lub `pip3 install -r requirements.txt`
2. Uruchom serwer: `python app.py` lub `python3 app.py`
3. Otwórz `index.html` w przeglądarce.