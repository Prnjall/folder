
# Q7: Statistical Testing and Correlation

# 1. Create the dataset
customers <- data.frame(
  Gender = c("Male", "Male", "Male",
             "Female", "Female", "Female"),
  PurchaseAmount = c(2500, 3000, 3500,
                     4000, 4500, 5000),
  Visits = c(2, 3, 4, 5, 6, 7)
)

# Display dataset
print(customers)

# 2. Separate male and female purchase amounts
male <- customers$PurchaseAmount[customers$Gender == "Male"]
female <- customers$PurchaseAmount[customers$Gender == "Female"]

print(male)
print(female)

# 3. Apply independent two-sample t-test
result <- t.test(male, female)

print(result)

# 4. Calculate correlation
correlation <- cor(
  customers$Visits,
  customers$PurchaseAmount
)

print(correlation)

# 5. Interpret the correlation
if (correlation > 0) {
  print("Positive correlation")
} else if (correlation < 0) {
  print("Negative correlation")
} else {
  print("No correlation")
}
