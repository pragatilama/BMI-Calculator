# BMI Calculator in Python

def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi

def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"

# Step 1: Ask user for input
try:
    weight = float(input("Enter your weight in kilograms (kg): "))
    height = float(input("Enter your height in meters (m): "))

    # Step 2: Calculate BMI
    bmi = calculate_bmi(weight, height)

    # Step 3: Classify BMI
    category = classify_bmi(bmi)

    # Step 4: Display result
    print(f"\nYour BMI is: {bmi:.2f}")
    print(f"You are classified as: {category}")

except ValueError:
    print("❌ Please enter valid numbers for weight and height.")
