
def bayes_theorem(prior, likelihood, false_rate):
    p_e = likelihood * prior + false_rate * (1 - prior)
    posterior = (likelihood * prior) / p_e
    return posterior, p_e

def display_result(prior, likelihood, false_rate):
    posterior, p_e = bayes_theorem(prior, likelihood, false_rate)

    print("\nBayes Theorem - Medical Diagnosis")
    print("Prior Probability:", prior)
    print("Likelihood P(E|H):", likelihood)
    print("Likelihood P(E|¬H):", false_rate)
    print("Probability P(E):", round(p_e, 4))
    print("Posterior P(H|E):", round(posterior, 4))
    print("Confidence Level:", round(posterior * 100, 2), "%")

# Medical Diagnosis
display_result(0.01, 0.95, 0.10)
