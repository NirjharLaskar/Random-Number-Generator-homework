
# Count frequencies
freq = {i: 0 for i in range(1, 11)}
for num in numbers:
    freq[num] += 1

print("Observed frequencies:")
for k, v in freq.items():
    print(f"{k}: {v}")

# Expected frequency (uniform distribution)
expected = len(numbers) / 10   # = 100

# Compute chi-square statistic
chi_square = 0
for k in freq:
    O = freq[k]
    E = expected
    chi_square += (O - E) ** 2 / E

print("\nChi-square statistic:", chi_square)


df = 9
print("Degrees of freedom:", df)

print("\nInterpretation:")
print("- Compare χ² value to a chi-square table for df=9")
print("- At 5% significance, critical value is 16.92")
print("  If χ² > 16.92, reject uniformity.")
print("  If χ² <= 16.92, numbers appear uniform.")
