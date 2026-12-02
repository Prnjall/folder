
# Q2: Creating and Inspecting a Customer Data Frame

# 1. Create a data frame
customers <- data.frame(
  CustomerID = c(101, 102, 103, 104, 105),
  Name = c("Amit", "Riya", "Sneha", "Rahul", "Pooja"),
  Age = c(25, 30, 28, 35, 27),
  PurchaseAmount = c(1200, 2500, 1800, 3000, 2200)
)

# 2. Display complete dataset
print(customers)

# 3. Inspect structure and summary
str(customers)
summary(customers)

# 4. Find number of rows and columns
print(nrow(customers))
print(ncol(customers))

# 5. Display column names
print(colnames(customers))
print(rownames(customers))
