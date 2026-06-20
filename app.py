import streamlit as st
import random

# --- Sample data ---
meals = {
    "Breakfast": ["Oatmeal", "Eggs & Toast", "Smoothie", "Idli & Sambar"],
    "Lunch": ["Grilled Chicken Salad", "Veggie Stir Fry", "Dal & Rice", "Pasta"],
    "Dinner": ["Paneer Curry", "Fish Tacos", "Veggie Soup", "Biryani"]
}

substitutions = {
    "Oatmeal": "Poha",
    "Eggs & Toast": "Upma",
    "Smoothie": "Fruit Bowl",
    "Idli & Sambar": "Dosa",
    "Grilled Chicken Salad": "Chickpea Salad",
    "Veggie Stir Fry": "Paneer Stir Fry",
    "Dal & Rice": "Khichdi",
    "Pasta": "Noodles",
    "Paneer Curry": "Tofu Curry",
    "Fish Tacos": "Veggie Wrap",
    "Veggie Soup": "Tomato Soup",
    "Biryani": "Pulao"
}

prices = {
    "Oatmeal": 50, "Eggs & Toast": 40, "Smoothie": 60, "Idli & Sambar": 70,
    "Grilled Chicken Salad": 150, "Veggie Stir Fry": 120, "Dal & Rice": 80, "Pasta": 100,
    "Paneer Curry": 130, "Fish Tacos": 160, "Veggie Soup": 90, "Biryani": 150
}

# --- Streamlit UI ---
st.title("🍳 Cooking To-Do List AI Micro-App")

budget = st.number_input("Enter your budget (₹)", min_value=100, value=300)

# Generate random plan
plan = {meal: random.choice(options) for meal, options in meals.items()}

st.subheader("Today's Meal Plan")
for meal, dish in plan.items():
    st.write(f"**{meal}:** {dish}")

# Grocery list (simplified)
st.subheader("🛒 Grocery List")
grocery_list = [dish for dish in plan.values()]
st.write(", ".join(grocery_list))

# Substitutions
st.subheader("🔄 Suggested Substitutions")
for dish in plan.values():
    st.write(f"{dish} → {substitutions[dish]}")

# Budget feasibility
total_cost = sum(prices[dish] for dish in plan.values())
st.subheader("💰 Budget Check")
st.write(f"Estimated cost: ₹{total_cost}")
if total_cost <= budget:
    st.success("✅ Within budget!")
else:
    st.error("⚠️ Over budget! Try substitutions or adjust meals.")

