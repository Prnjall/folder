
# Q6: Exploratory Data Analysis (EDA)

# 1. Create the dataset
customers <- data.frame(
  Name = c("Amit", "Riya", "Sneha", "Rahul", "Pooja", "Kiran"),
  Gender = c("Male", "Female", "Female", "Male", "Female", "Male"),
  PurchaseAmount = c(2500, 4000, 3500, 1800, 5000, 2200),
  Age = c(25, 30, 28, 35, 27, 32)
)

# Display dataset
print(customers)

# 2. Display summary
summary(customers)

# 3. Calculate average purchase amount
avg <- mean(customers$PurchaseAmount)
print(avg)

# 4. Find customer with highest purchase
highest <- which.max(customers$PurchaseAmount)
print(customers[highest, ])

# 5. Find customer with lowest purchase
lowest <- which.min(customers$PurchaseAmount)
print(customers[lowest, ])

# 6. Create bar plot
barplot(
  customers$PurchaseAmount,
  names.arg = customers$Name,
  main = "Customer-wise Purchase Amount",
  xlab = "Customer Name",
  ylab = "Purchase Amount",
  col = "skyblue"
)

# 7. Create histogram of age
hist(
  customers$Age,
  main = "Age Distribution of Customers",
  xlab = "Age",
  ylab = "Frequency",
  col = "lightgreen",
  border = "black"
)
