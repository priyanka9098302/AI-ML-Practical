
print("UNCERTAIN REASONING SYSTEM")

# Confidence values
fever = 0.90
cough = 0.80
headache = 0.60

# Calculate confidence value
confidence = (fever + cough + headache) / 3

print("Fever Confidence:", fever)
print("Cough Confidence:", cough)
print("Headache Confidence:", headache)

print("Overall Confidence =", confidence)
print("Confidence Percentage =", confidence * 100, "%")

if confidence >= 0.70:
    print("Result: High possibility of illness")
else:
    print("Result: Low possibility of illness")
