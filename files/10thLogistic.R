
# Q10: Logistic Regression and Decision Tree Classification

# Install rpart package if not already installed
install.packages("rpart")

library(rpart)

# 1. Create the dataset
customers <- data.frame(
  CustomerID = c(101, 102, 103, 104, 105, 106, 107, 108),
  Visits = c(1, 2, 3, 4, 5, 6, 7, 8),
  PurchaseAmount = c(500, 800, 1200, 2000,
                     3500, 4000, 5000, 6000),
  Response = c(0, 0, 0, 0, 1, 1, 1, 1)
)

# Display dataset
print(customers)

# 2. Build Logistic Regression model
model <- glm(
  Response ~ Visits + PurchaseAmount,
  data = customers,
  family = binomial
)

# 3. Display model summary
summary(model)

# 4. Predict response probabilities
probability <- predict(model, type = "response")
print(probability)

# 5. Classify customers using 0.5 threshold
predicted_class <- ifelse(probability >= 0.5, 1, 0)

print(predicted_class)

# Display actual and predicted responses
result <- data.frame(
  CustomerID = customers$CustomerID,
  Actual = customers$Response,
  Probability = probability,
  Predicted = predicted_class
)

print(result)

# 6. Build Decision Tree Classification model
tree_model <- rpart(
  Response ~ Visits + PurchaseAmount,
  data = customers,
  method = "class",
  control = rpart.control(
    minsplit = 2,
    cp = 0.001,
    maxdepth = 3
  )
)

# Display decision tree
print(tree_model)

# Predict using decision tree
tree_prediction <- predict(tree_model, type = "class")

print(tree_prediction)

# Compare actual and predicted classes
print(table(
  Actual = customers$Response,
  Predicted = tree_prediction
))

# Plot the decision tree
plot(tree_model, uniform = TRUE, main = "Decision Tree")
text(tree_model, use.n = TRUE, all = TRUE, cex = 0.8)
