import math
import tomllib

def load_config():
    with open("config.toml", "rb") as f:
        return tomllib.load(f)

def rectangle_area(a, b):
    return a * b

def rectangle_perimeter(a, b):
    return 2 * (a + b)

def triangle_area(base, height):
    return 0.5 * base * height

def circle_area(r):
    return math.pi * r * r

def circle_perimeter(r):
    return 2 * math.pi * r

def main():
    config = load_config()
    print(f"Projekt: {config['project']['name']}")
    print("Geometrie Rechner gestartet!\n")

    print("Beispiel:")
    print("Rechteck Fläche (5,3):", rectangle_area(5,3))
    print("Kreis Fläche (r=2):", round(circle_area(2), 2))

if __name__ == "__main__":
    main()
