
# Q9: Regression Model Evaluation

# 1. Create the dataset
customers <- data.frame(
  Visits = c(1, 2, 3, 4, 5, 6),
  PurchaseAmount = c(600, 1100, 1450, 2100, 2400, 3100)
)

# Display dataset
print(customers)

# 2. Build linear regression model
model <- lm(PurchaseAmount ~ Visits, data = customers)

# 3. Display model coefficients
print(coef(model))

# 4. Display model summary and R-squared
summary(model)

# 5. Predict purchase amounts
predicted <- predict(model)
print(predicted)

# 6. Calculate residuals
residuals <- customers$PurchaseAmount - predicted
print(residuals)

# 7. Create actual vs predicted plot
plot(
  customers$PurchaseAmount,
  predicted,
  main = "Actual vs Predicted Purchase Amount",
  xlab = "Actual Purchase Amount",
  ylab = "Predicted Purchase Amount",
  col = "blue",
  pch = 19
)

# Add reference line
abline(0, 1, col = "red", lwd = 2)
