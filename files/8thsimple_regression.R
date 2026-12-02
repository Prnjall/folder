
# Q8: Simple Linear Regression

# 1. Create a data frame
customers <- data.frame(
  Visits = c(1, 2, 3, 4, 5, 6),
  PurchaseAmount = c(500, 1000, 1500, 2000, 2500, 3000)
)

# Display dataset
print(customers)

# 2. Build linear regression model
model <- lm(PurchaseAmount ~ Visits, data = customers)

# 3. Display model summary
summary(model)

# 4. Predict purchase amount for 7 visits
new_data <- data.frame(Visits = 7)

prediction <- predict(model, newdata = new_data)

print(prediction)

# 5. Create scatter plot
plot(
  customers$Visits,
  customers$PurchaseAmount,
  main = "Simple Linear Regression",
  xlab = "Number of Visits",
  ylab = "Purchase Amount",
  col = "blue",
  pch = 19
)

# 6. Add regression line
abline(model, col = "red", lwd = 2)
