import streamlit as st

# ---------- 1. Page setup ----------
st.set_page_config(page_title="FoodShare", page_icon="🥗")


# ---------- 2. Memory (session_state) ----------
if "entries" not in st.session_state:
    st.session_state.entries = []

if "meals" not in st.session_state:
    st.session_state.meals = 0


# ---------- 3. Sidebar (optional) ----------
with st.sidebar:
    st.header("🌍 About FoodShare")
    st.write("Reduce food waste and help people in need.")
    st.write("Created by: Krishna N M")
    st.write("Buildathon 2 Project")


# ---------- 4. Title ----------
st.title("🥗 FoodShare")
st.caption("Share extra food, spread happiness!")


# ---------- 5. Inputs ----------
name = st.text_input("Donor Name")

food = st.text_input("Food Available")

food_type = st.selectbox(
    "Food Type", ["Vegetarian", "Non-Vegetarian"]
)

quantity = st.number_input("Number of Servings", min_value=1, step=1)

location = st.text_input("Pickup Location")


# ---------- 6. Action + logic ----------
if st.button("Donate Food"):
    if name.strip() and food.strip() and location.strip():

        donation = f"🍱 {food} | {food_type} | {quantity} servings | 📍 {location} | Donor: {name}"

        st.session_state.entries.append(donation)

        st.session_state.meals += quantity

        st.success("Thank you for donating food! ❤️")

    else:
        st.warning("Please fill in all the details.")

st.metric("🍽️ Total Meals Offered", st.session_state.meals)


# ---------- 7. Output ----------
st.subheader("Your items")
if st.session_state.entries:
    for number, item in enumerate(st.session_state.entries, start=1):
        st.write(f"{number}. {item}")
else:
    st.info("Nothing yet. Add something above!")