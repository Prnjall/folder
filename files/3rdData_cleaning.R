
# Q3: Data Cleaning

# 1. Create the dataset
customers <- data.frame(
  CustomerID = c(101, 102, 103, 103, 104, 105),
  Name = c("Amit", "Riya", "Sneha", "Sneha", "Rahul", "Pooja"),
  PurchaseAmount = c(1200, NA, 1800, 1800, 3000, NA)
)

# Display original dataset
print(customers)

# 2. Identify missing values
print(is.na(customers))

# 3. Count missing values in each column
print(colSums(is.na(customers)))

# 4. Remove duplicate records
customers <- unique(customers)

# 5. Calculate mean excluding missing values
avg <- mean(customers$PurchaseAmount, na.rm = TRUE)

# Replace missing values with mean
customers$PurchaseAmount[
  is.na(customers$PurchaseAmount)
] <- avg

# 6. Display cleaned dataset
print(customers)
