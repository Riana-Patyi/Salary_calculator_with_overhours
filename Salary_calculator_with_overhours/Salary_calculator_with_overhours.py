# Ask the data from the user
hrs = input("Enter Hours:")
r = input("What is your rate?")

# Change datatype
h = float(hrs)
r = float(r)

# Calculate the number of overhours
x = h - 40

# Create variable for overhour rate
ohr = r * 1.5

# Calculating salary if there is no overhours
if h <= 40:
   print(h * r)

#Calculating salary of there is overhours
elif h > 40:
        print(40 * r + x * ohr)
