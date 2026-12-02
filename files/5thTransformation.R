
# Q5: Variable Transformation and Feature Creation

# 1. Create a data frame
customers <- data.frame(
  Name = c("Amit", "Riya", "Sneha", "Rahul", "Pooja"),
  PurchaseAmount = c(800, 2500, 4500, 7000, 9500),
  Visits = c(2, 4, 5, 6, 8)
)

# 2. Create CustomerCategory column
customers$CustomerCategory <- ifelse(
  customers$PurchaseAmount < 2000, "Low",
  ifelse(customers$PurchaseAmount <= 5000, "Medium", "High")
)

# 3. Create LoyaltyStatus column
customers$LoyaltyStatus <- ifelse(
  customers$Visits >= 5, "Loyal", "Regular"
)

# 4. Create AnnualPurchase column
customers$AnnualPurchase <- customers$PurchaseAmount * 12

# 5. Display updated dataset
print(customers)
