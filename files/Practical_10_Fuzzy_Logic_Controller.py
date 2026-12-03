
def triangle(x, a, b, c):
    if x <= a or x >= c:
        return 0
    return (x-a)/(b-a) if x <= b else (c-x)/(c-b)


def controller(temp, humidity):
    t = {
        'cold': triangle(temp, 0, 5, 15),
        'warm': triangle(temp, 10, 17.5, 25),
        'hot': triangle(temp, 20, 27.5, 35)
    }

    h = {
        'low': triangle(humidity, 0, 20, 40),
        'medium': triangle(humidity, 30, 50, 70),
        'high': triangle(humidity, 60, 80, 100)
    }

    rules = [
        ('OFF', 0, min(t['cold'], h['low'])),
        ('LOW', 30, min(t['warm'], h['low'])),
        ('MEDIUM', 60, min(t['warm'], h['medium'])),
        ('LOW', 30, min(t['hot'], h['low'])),
        ('MEDIUM', 60, min(t['hot'], h['medium'])),
        ('HIGH', 90, min(t['hot'], h['high']))
    ]

    total = sum(speed * strength for name, speed, strength in rules)
    weight = sum(strength for name, speed, strength in rules)

    return (total / weight if weight else 0), t, h, rules


# Five test cases
print("FUZZY LOGIC FAN SPEED CONTROLLER")
print("-" * 55)
print(f"{'Temp':<10}{'Humidity':<12}{'Fan Speed':<15}{'Status'}")

for temp, humidity in [(10, 30), (18, 45), (28, 75), (5, 20), (32, 90)]:
    speed, t, h, rules = controller(temp, humidity)
    status = "OFF" if speed < 20 else "LOW" if speed < 50 else "MEDIUM" if speed < 80 else "HIGH"
    print(f"{temp:<10}{humidity:<12}{speed:<15.2f}{status}")

# Detailed analysis
temp, humidity = 28, 75
speed, t, h, rules = controller(temp, humidity)

print("\nDETAILED ANALYSIS")
print("Temperature:", temp, "°C")
print("Humidity:", humidity, "%")

print("\nTemperature Membership:", t)
print("Humidity Membership:", h)

print("\nRules Fired:")
for name, center, strength in rules:
    if strength > 0:
        print(name, ":", round(strength, 4))

print("\nFinal Fan Speed:", round(speed, 2), "%")
print("Status:", "HIGH" if speed >= 80 else "MEDIUM" if speed >= 50 else "LOW" if speed >= 20 else "OFF")
