"""Sensor-datalogger: generera, spara och analysera sensordata (CSV)."""
import csv
import math
import statistics

def generera_data(antal=60, bas=22.0):
    """Simulera temperaturdata: dygnsvariation + liten störning."""
    data = []
    for i in range(antal):
        temp = bas + 3 * math.sin(i / 10) + (0.2 if i % 7 == 0 else 0)
        data.append((i, round(temp, 2)))
    return data

def spara_csv(data, fil="sensordata.csv"):
    with open(fil, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["minut", "temperatur_c"])
        w.writerows(data)

def analysera(data):
    temps = [t for _, t in data]
    return {
        "medel": round(statistics.mean(temps), 2),
        "min": min(temps),
        "max": max(temps),
        "std": round(statistics.pstdev(temps), 2),
    }

if __name__ == "__main__":
    data = generera_data()
    spara_csv(data)
    print("Sparade", len(data), "mätpunkter till sensordata.csv")
    print(analysera(data))
