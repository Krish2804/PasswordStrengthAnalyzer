import streamlit as st
from password_checker import score_password
import pandas as pd

# Initialize session history
if "history" not in st.session_state:
    st.session_state.history = []

st.set_page_config(page_title="Password Strength Analyzer", layout="centered")
st.title("🔐 Password Strength Analyzer")

st.markdown("Enter a password below to test its strength.")

password_input = st.text_input("Enter Password", type="password")

if password_input:
    score, suggestions = score_password(password_input)

    # Strength Meter Bar
    st.markdown("### Strength Meter:")
    strength_labels = ["Very Weak", "Weak", "Medium", "Strong", "Very Strong"]
    strength_color = ["🔴", "🟠", "🟡", "🟢", "✅"]
    
    st.progress(min(score, 6) / 6)

    # Display result
    if score <= 2:
        st.error(f"{strength_color[0]} Weak Password")
    elif score <= 4:
        st.warning(f"{strength_color[2]} Medium Password")
    else:
        st.success(f"{strength_color[4]} Strong Password")

    st.markdown(f"**Score:** `{score} / 6`")
    
    # Store to history
    st.session_state.history.append({
        "Password": password_input,
        "Score": score,
        "Suggestions": ", ".join(suggestions)
    })


    if suggestions:
        st.markdown("### 💡 Suggestions to Improve:")
        for tip in suggestions:
            st.markdown(f"- {tip}")
    else:
        st.success("✅ No suggestions. This is a strong password!")

if st.session_state.history:
    st.markdown("## 📜 Password Check History")

    df = pd.DataFrame(st.session_state.history)
    st.dataframe(df)

    # Download option
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Download History as CSV",
        data=csv,
        file_name="password_check_history.csv",
        mime="text/csv"
    )
