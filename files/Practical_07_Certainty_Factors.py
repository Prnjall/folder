def combine(a, b):
    if a > 0 and b > 0:
        return a + b - (a * b)
    elif a < 0 and b < 0:
        return a + b + (a * b)
    else:
        return (a + b) / (1 - min(abs(a), abs(b)))


print("=" * 50)
print("Medical Diagnosis: Certainty Factor Calculation")
print("=" * 50)

print("\nRules:")
print("1. IF fever THEN flu [CF = 0.7]")
print("2. IF cough THEN flu [CF = 0.6]")
print("3. IF body ache THEN flu [CF = 0.5]")
print("\n" + "=" * 50)

cf = [0.7, 0.6, 0.5]
result = cf[0]

print("Starting CF:", result)

for i in range(1, len(cf)):
    print(f"\nCombining CF{i-1} = {result} with CF{i} = {cf[i]}")
    result = round(combine(result, cf[i]), 4)
    print(f"Result: {result:.4f}")

print("\n" + "=" * 50)
print(f"Final Combined CF for Flu: {result:.4f}")
print(f"Confidence Level: {result * 100:.2f}%")
print("=" * 50)