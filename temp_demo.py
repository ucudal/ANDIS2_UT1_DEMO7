import psutil

def show_temperatures():
    temps = getattr(psutil, "sensors_temperatures", None)
    if temps is None:
        print("Este sistema/versión de psutil no soporta lectura de temperatura.")
        return

    data = psutil.sensors_temperatures(fahrenheit=False)
    if not data:
        print("No se encontraron sensores de temperatura accesibles desde psutil.")
        return

    for name, entries in data.items():
        print(f"Sensor group: {name}")
        for entry in entries:
            # entry tiene .label, .current, .high, .critical (según plataforma)
            label = entry.label or "sin_label"
            print(f"  {label:15s}  actual={entry.current:.1f} °C", end="")
            if entry.high is not None:
                print(f"  high={entry.high:.1f} °C", end="")
            if entry.critical is not None:
                print(f"  crit={entry.critical:.1f} °C", end="")
            print()

if __name__ == "__main__":
    show_temperatures()
