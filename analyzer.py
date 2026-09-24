import math

def calculate_stats(readings):
    if not readings:
        return 0, 0
    mean = sum(readings) / len(readings)
    variance = sum((x - mean) ** 2 for x in readings) / len(readings)
    return round(mean, 2), round(math.sqrt(variance), 2)

if __name__ == "__main__":
    sensor_data = [12.4, 12.6, 12.5, 13.1, 12.3, 12.5]
    avg, std_dev = calculate_stats(sensor_data)
    print(f"Srednia: {avg} | Odchylenie: {std_dev}")