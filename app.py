import streamlit as st
import numpy as np
from scipy.stats import t



def ttest(data, mu0, alpha=0.05, alternative="two-sided"):
    data = np.array(data)
    n = len(data)

    xbar = np.mean(data)
    s = np.std(data, ddof=1)

    se = s / np.sqrt(n)
    t_cal = (xbar - mu0) / se
    df = n - 1

    if alternative == "two-sided":
        t_crit = t.ppf(1 - alpha/2, df)
        p_value = 2 * (1 - t.cdf(abs(t_cal), df))
        reject = abs(t_cal) > t_crit

    elif alternative == "greater":
        t_crit = t.ppf(1 - alpha, df)
        p_value = 1 - t.cdf(t_cal, df)
        reject = t_cal > t_crit

    elif alternative == "less":
        t_crit = t.ppf(alpha, df)
        p_value = t.cdf(t_cal, df)
        reject = t_cal < t_crit

    return {
        "xbar": xbar,
        "s": s,
        "t_cal": t_cal,
        "df": df,
        "p_value": p_value,
        "decision": "Reject H₀" if reject else "Fail to Reject H₀"
    }



st.set_page_config(page_title="T-Test Calculator", layout="centered")

st.title("One-Sample T-Test Calculator")

st.markdown("Enter sample data separated by commas:")

data_input = st.text_area("Sample Data", "10, 12, 9, 11, 10")

mu0 = st.number_input("Null Hypothesis Mean (μ₀)", value=10.0)

alpha = st.slider("Significance Level (α)", 0.01, 0.10, 0.05)

alternative = st.selectbox(
    "Alternative Hypothesis",
    ["two-sided", "greater", "less"]
)

if st.button("Run T-Test"):

    try:
        data = [float(x.strip()) for x in data_input.split(",")]

        if len(data) < 2:
            st.error("Please enter at least 2 data points.")
        else:
            result = ttest(data, mu0, alpha, alternative)

            st.subheader("Results")

            st.write(f"Sample Mean (x̄): {result['xbar']:.4f}")
            st.write(f"Sample Std Dev (s): {result['s']:.4f}")
            st.write(f"t Statistic: {result['t_cal']:.4f}")
            st.write(f"Degrees of Freedom: {result['df']}")
            st.write(f"P-value: {result['p_value']:.6f}")

            if result["decision"] == "Reject H₀":
                st.error(f"Decision: {result['decision']}")
            else:
                st.success(f"Decision: {result['decision']}")

    except:
        st.error("Invalid input. Please enter numbers separated by commas.")