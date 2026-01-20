# Generated using Claude
# uses the streamlit library
# here is the chat with Claude: https://claude.ai/chat/8b672302-8b30-4a9b-b6be-7275467fa342 


# -------------------------------- Version 15 ----------------------------------------------

import streamlit as st
import json
from datetime import datetime
import os

# File to store data
DATA_FILE = 'meal_planner_data.json'

# Load data from file
def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        except:
            return {}
    return {}

# Save data to file
def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

# Initialize session state for storing data
if 'recipes' not in st.session_state:
    data = load_data()
    st.session_state.recipes = data.get('recipes', {})
if 'meal_plan' not in st.session_state:
    data = load_data()
    st.session_state.meal_plan = data.get('meal_plan', {'meal1': None, 'meal2': None})
if 'extra_items' not in st.session_state:
    data = load_data()
    st.session_state.extra_items = data.get('extra_items', [])
if 'checked_items' not in st.session_state:
    st.session_state.checked_items = set()
if 'clear_trigger' not in st.session_state:
    st.session_state.clear_trigger = 0

st.title("🍽️ Meal Planner & Shopping List")

# Create tabs for different sections
tab1, tab2, tab3 = st.tabs(["📚 My Recipes", "📅 This Week's Plan", "🛒 Shopping List"])

# TAB 1: Recipe Management
with tab1:
    st.header("My Recipes")
    
    # Add new recipe
    with st.expander("➕ Add New Recipe"):
        recipe_name = st.text_input("Recipe Name")
        st.write("Add ingredients (one per line, e.g., '2 onions' or 'chicken breast')")
        ingredients_text = st.text_area("Ingredients", height=150)
        
        if st.button("Save Recipe"):
            if recipe_name and ingredients_text:
                ingredients = [ing.strip() for ing in ingredients_text.split('\n') if ing.strip()]
                st.session_state.recipes[recipe_name] = ingredients
                save_data({
                    'recipes': st.session_state.recipes,
                    'meal_plan': st.session_state.meal_plan,
                    'extra_items': st.session_state.extra_items
                })
                st.success(f"✅ Recipe '{recipe_name}' saved!")
            else:
                st.warning("Please enter both recipe name and ingredients")
    
    # Display existing recipes
    if st.session_state.recipes:
        st.subheader("Saved Recipes")
        for recipe_name, ingredients in st.session_state.recipes.items():
            with st.expander(f"🍳 {recipe_name}"):
                for ing in ingredients:
                    st.write(f"• {ing}")
                if st.button(f"Delete", key=f"del_{recipe_name}"):
                    del st.session_state.recipes[recipe_name]
                    save_data({
                        'recipes': st.session_state.recipes,
                        'meal_plan': st.session_state.meal_plan,
                        'extra_items': st.session_state.extra_items
                    })
                    st.rerun()
    else:
        st.info("No recipes yet. Add your first recipe above!")

# TAB 2: Meal Planning
with tab2:
    st.header("Plan Your 2 Meals This Week")
    
    if st.session_state.recipes:
        recipe_options = ["-- Select a recipe --"] + list(st.session_state.recipes.keys())
        
        st.subheader("Meal 1")
        meal1 = st.selectbox("Choose recipe for Meal 1", recipe_options, 
                            index=recipe_options.index(st.session_state.meal_plan['meal1']) 
                            if st.session_state.meal_plan['meal1'] in recipe_options else 0)
        if meal1 != "-- Select a recipe --":
            st.session_state.meal_plan['meal1'] = meal1
            save_data({
                'recipes': st.session_state.recipes,
                'meal_plan': st.session_state.meal_plan,
                'extra_items': st.session_state.extra_items
            })
            st.write("**Ingredients:**")
            for ing in st.session_state.recipes[meal1]:
                st.write(f"• {ing}")
        
        st.divider()
        
        st.subheader("Meal 2")
        meal2 = st.selectbox("Choose recipe for Meal 2", recipe_options,
                            index=recipe_options.index(st.session_state.meal_plan['meal2']) 
                            if st.session_state.meal_plan['meal2'] in recipe_options else 0)
        if meal2 != "-- Select a recipe --":
            st.session_state.meal_plan['meal2'] = meal2
            save_data({
                'recipes': st.session_state.recipes,
                'meal_plan': st.session_state.meal_plan,
                'extra_items': st.session_state.extra_items
            })
            st.write("**Ingredients:**")
            for ing in st.session_state.recipes[meal2]:
                st.write(f"• {ing}")
    else:
        st.info("Add some recipes first in the 'My Recipes' tab!")

# TAB 3: Shopping List
with tab3:
    st.header("Shopping List")
    
    # Generate list from meal plan
    shopping_list = []
    for meal_key, recipe_name in st.session_state.meal_plan.items():
        if recipe_name and recipe_name in st.session_state.recipes:
            shopping_list.extend(st.session_state.recipes[recipe_name])
    
    # Add extra items section
    with st.expander("➕ Add Extra Items (non-recipe items)"):
        extra_item = st.text_input("Item name (e.g., 'toilet paper', 'milk')")
        if st.button("Add to List"):
            if extra_item:
                st.session_state.extra_items.append(extra_item)
                save_data({
                    'recipes': st.session_state.recipes,
                    'meal_plan': st.session_state.meal_plan,
                    'extra_items': st.session_state.extra_items
                })
                st.success(f"Added: {extra_item}")
    
    # Display shopping list
    if shopping_list or st.session_state.extra_items:
        col1, col2 = st.columns([3, 1])
        with col1:
            st.subheader("Your Shopping List")
        with col2:
            if st.session_state.checked_items:
                if st.button("Clear Checked", type="primary"):
                    st.session_state.checked_items = set()
                    st.session_state.clear_trigger += 1
                    st.rerun()
        
        if shopping_list:
            st.write("**From your meal plan:**")
            for i, item in enumerate(shopping_list):
                item_key = f"meal_{i}_{st.session_state.clear_trigger}"
                checked = st.checkbox(item, key=item_key, value=item_key in st.session_state.checked_items)
                if checked:
                    st.session_state.checked_items.add(item_key)
                elif item_key in st.session_state.checked_items:
                    st.session_state.checked_items.remove(item_key)
        
        if st.session_state.extra_items:
            st.write("**Extra items:**")
            for i, item in enumerate(st.session_state.extra_items):
                col1, col2 = st.columns([6, 1])
                with col1:
                    item_key = f"extra_{i}_{st.session_state.clear_trigger}"
                    checked = st.checkbox(item, key=item_key, value=item_key in st.session_state.checked_items)
                    if checked:
                        st.session_state.checked_items.add(item_key)
                    elif item_key in st.session_state.checked_items:
                        st.session_state.checked_items.remove(item_key)
                with col2:
                    if st.button("🗑️", key=f"delete_extra_{i}"):
                        st.session_state.extra_items.pop(i)
                        save_data({
                            'recipes': st.session_state.recipes,
                            'meal_plan': st.session_state.meal_plan,
                            'extra_items': st.session_state.extra_items
                        })
                        st.rerun()
        

    else:
        st.info("Your shopping list is empty. Plan some meals first!")

# Footer
st.divider()
st.caption("💡 Tip: Bookmark this page on your phone for easy access while shopping!")