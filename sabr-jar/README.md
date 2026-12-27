# Sabr Jar

A small command line app to stop impulse buying.

I add the thing I want to buy, and the app locks it for a few days.
When the time is over, I decide if I still want it. If not, the price
is counted as money saved.

## Waiting time

| Price (Rs.)   | Wait    |
|---------------|---------|
| Below 500     | 1 day   |
| 500 - 1999    | 3 days  |
| 2000 - 9999   | 7 days  |
| 10000 or more | 30 days |

## How to run

Needs Python 3.7 or newer. No extra libraries.

```
python main.py
```

## Files

- `main.py` - menu and user input
- `jar.py` - saving data and calculations

Data is saved in `jar_data.json`, in the folder you run the app from.

## Ideas for later

- Delete or edit an item
- Monthly savings report
- Simple GUI using tkinter
