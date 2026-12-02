
# Q4: Descriptive Statistics and Visualization

# 1. Create the dataset
customers <- data.frame(
  Name = c("Amit", "Riya", "Sneha", "Rahul", "Pooja"),
  PurchaseAmount = c(1200, 2500, 1800, 3000, 2200),
  Visits = c(2, 4, 3, 5, 4)
)

# Display dataset
print(customers)

# 2. Calculate mean, median and standard deviation
print(mean(customers$PurchaseAmount))
print(median(customers$PurchaseAmount))
print(sd(customers$PurchaseAmount))

# 3. Create a user-defined function to find mode
find_mode <- function(x) {
  values <- unique(x)
  frequencies <- tabulate(match(x, values))
  
  if (max(frequencies) == 1) {
    return("No mode")
  } else {
    return(values[which.max(frequencies)])
  }
}

# Calculate mode
print(find_mode(customers$PurchaseAmount))

# 4. Create a histogram
hist(
  customers$PurchaseAmount,
  main = "Histogram of Purchase Amounts",
  xlab = "Purchase Amount",
  ylab = "Frequency",
  col = "skyblue",
  border = "black"
)

# 5. Create a scatter plot
plot(
  customers$Visits,
  customers$PurchaseAmount,
  main = "Visits vs Purchase Amount",
  xlab = "Number of Visits",
  ylab = "Purchase Amount",
  col = "blue",
  pch = 19
)

# 6. Interpretation
# Mean = 2140
# Median = 2200
# Standard deviation = 684.11
# No mode
