# Build a Marks Report using 3 subjects

sub1 = float(input("Enter marks in Mathematics: "))
sub2 = float(input("Enter marks in Physics: "))
sub3 = float(input("Enter marks in Chemistry: "))

# Calculate total, average, and percentage
total = sub1 + sub2 + sub3
average = total / 3
percentage = (total / 300) * 100

# Display the report
print("\n----- MARKS REPORT -----")
print("Mathematics :", sub1)
print("Physics     :", sub2)
print("Chemistry   :", sub3)
print("Total Marks :", total)
print("Average     :", average)
print("Percentage  :", percentage, "%")