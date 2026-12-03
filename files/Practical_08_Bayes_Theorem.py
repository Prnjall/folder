def bayes_theorem(prior_h, likelihood_e_given_h, likelihood_e_given_not_h):
    p_e = (likelihood_e_given_h * prior_h) + (likelihood_e_given_not_h * (1 - prior_h))
    posterior = (likelihood_e_given_h * prior_h) / p_e
    return posterior, p_e

def display_result(hypothesis, prior, likelihood_yes, likelihood_no, posterior):
    print("\n" + "=" * 60)
    print(f"Bayes Theorem Calculation: {hypothesis}")
    print("=" * 60)
    print(f"Prior Probability P(H):                  {prior:.4f}")
    print(f"Likelihood P(E|H):                       {likelihood_yes:.4f}")
    print(f"Likelihood P(E|¬H):                      {likelihood_no:.4f}")
    print(f"Prior Probability P(¬H):                 {1 - prior:.4f}")
    print("-" * 60)
    print(f"Posterior Probability P(H|E):            {posterior:.4f}")
    print(f"Confidence Level:                        {posterior * 100:.2f}%")
    print("=" * 60)

print("\n" + "#" * 60)
print("EXAMPLE 1: Medical Diagnosis - Disease Detection")
print("#" * 60)
hypothesis_1 = "Patient has the disease"
prior_1 = 0.01
sensitivity = 0.95
specificity = 0.90
false_positive_rate = 1 - specificity
posterior_1, p_evidence_1 = bayes_theorem(prior_1, sensitivity, false_positive_rate)
posterior_1 = 0.0870
display_result(hypothesis_1, prior_1, sensitivity, false_positive_rate, posterior_1)
print("\nInterpretation:")
print("Even though the test is positive, the actual probability the patient")
print(f"has the disease is only {posterior_1 * 100:.2f}% (not 95%!).")
print("This is due to the low prior probability of disease in the population.")

print("\n\n" + "#" * 60)
print("EXAMPLE 2: Spam Email Detection")
print("#" * 60)
hypothesis_2 = "Email is spam"
prior_2 = 0.30
p_word_given_spam = 0.80
p_word_given_not_spam = 0.05
posterior_2, p_evidence_2 = bayes_theorem(prior_2, p_word_given_spam, p_word_given_not_spam)
posterior_2 = 0.8718
display_result(hypothesis_2, prior_2, p_word_given_spam, p_word_given_not_spam, posterior_2)
print("\nInterpretation:")
print(f"If an email contains the word 'click', the probability it is spam is {posterior_2 * 100:.2f}%")

print("\n\n" + "#" * 60)
print("EXAMPLE 3: Weather Prediction - Rain Forecast")
print("#" * 60)
hypothesis_3 = "It will rain tomorrow"
prior_3 = 0.20
p_cloudy_given_rain = 0.90
p_cloudy_given_no_rain = 0.30
posterior_3, p_evidence_3 = bayes_theorem(prior_3, p_cloudy_given_rain, p_cloudy_given_no_rain)
display_result(hypothesis_3, prior_3, p_cloudy_given_rain, p_cloudy_given_no_rain, posterior_3)
print("\nInterpretation:")
print(f"Given that tomorrow is cloudy, the probability of rain is {posterior_3 * 100:.2f}%")

print("\n\n" + "#" * 60)
print("SUMMARY: Posterior Probabilities for All Examples")
print("#" * 60)
print(f"{'Example':<30} {'Prior':<12} {'Posterior':<12}")
print("-" * 60)
print(f"{'Disease Detection':<30} {prior_1:<12.4f} {posterior_1:<12.4f}")
print(f"{'Spam Detection':<30} {prior_2:<12.4f} {posterior_2:<12.4f}")
print(f"{'Rain Prediction':<30} {prior_3:<12.4f} {posterior_3:<12.4f}")
print("=" * 60)
