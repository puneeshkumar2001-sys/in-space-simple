# app.py - SIMPLE WORKING VERSION
import streamlit as st

# Page config
st.set_page_config(page_title="IN SPACE", page_icon="🪑", layout="wide")

# Title
st.title("🪑 IN SPACE FURNITURE")
st.write("Simple Working Version")

# Navigation
step = st.sidebar.selectbox(
    "Choose Step:",
    ["1. Search", "2. Location", "3. Scan", "4. Design", "5. AR", "6. Order", "7. Damage", "8. Transform"]
)

# Step 1: Search
if step == "1. Search":
    st.header("Step 1: Choose Product")
    product = st.selectbox("Select:", ["Sofa", "Chair", "Bed", "Table"])
    st.success(f"Selected: {product}")

# Step 2: Location
elif step == "2. Location":
    st.header("Step 2: Location Analysis")
    city = st.text_input("Your city:", "Chennai")
    
    if city.lower() == "chennai":
        st.write("📍 **Chennai Issues:** High humidity, termites")
        st.write("🪵 **Recommended:** Treated Teak wood")
    elif city.lower() == "mumbai":
        st.write("📍 **Mumbai Issues:** Bed bugs, humidity")
        st.write("🪵 **Recommended:** Bug-resistant Teak")
    else:
        st.write("🪵 **Recommended:** Mango Wood")

# Step 3: Room Scan
elif step == "3. Scan":
    st.header("Step 3: Room Scanning")
    st.write("📱 Camera opens - Scan your room")
    
    width = st.slider("Room Width (ft)", 8, 20, 15)
    walking = width - 8  # sofa size
    
    st.metric("Walking Space", f"{walking} ft")
    if walking >= 4:
        st.success("✅ Good walking space")

# Step 4: Design
elif step == "4. Design":
    st.header("Step 4: AI Design Studio")
    
    st.write("Empty sofa appears:")
    st.code("""
    ┌──────────────┐
    │ [EMPTY SOFA] │
    └──────────────┘
    """)
    
    designs = st.multiselect(
        "Choose designs:",
        ["Peacock 🦚", "Lion 🦁", "Flowers 🌸", "Tree 🌳"]
    )
    
    if "Peacock 🦚" in designs and "Lion 🦁" in designs:
        st.write("**🧠 AI Transformation:**")
        st.write("Peacock feathers → Tree branches")
        st.write("Lion → Sitting under tree")
        st.success("✅ Lion under peacock-tree created")

# Step 5: AR View
elif step == "5. AR":
    st.header("Step 5: AR Preview")
    st.write("📱 Your room with furniture in AR")
    st.write("• 360° rotation")
    st.write("• Walk around virtually")
    st.write("• See in different lighting")
    st.success("✅ Perfect fit confirmed")

# Step 6: Order
elif step == "6. Order":
    st.header("Step 6: Order")
    
    st.write("**Custom Sofa with lion-tree design**")
    st.write("• Treated Teak wood: $650")
    st.write("• Craftsmanship: $400")
    st.write("• Circular service: $150")
    st.write("**Total: $1,200**")
    
    if st.button("Place Order"):
        st.balloons()
        st.success("✅ Order placed! Delivery: 3-4 weeks")

# Step 7: Damage
elif step == "7. Damage":
    st.header("Step 7: Years Later - Damage Report")
    
    st.write("📸 Take photos of damaged sofa")
    st.write("AI analyzes damage:")
    
    good = st.slider("Good wood remaining %", 0, 100, 55)
    damaged = 100 - good
    
    st.metric("Good Wood", f"{good}%")
    st.metric("Damaged", f"{damaged}%")
    
    if good >= 60:
        st.write("**Can make:** 2 chairs + table")
    elif good >= 40:
        st.write("**Can make:** 1 chair")
    else:
        st.write("**Can make:** Small items")

# Step 8: Transform
elif step == "8. Transform":
    st.header("Step 8: Transform Old → New")
    
    st.write("Old sofa → New chair")
    st.write("Same wood, new product")
    
    if st.button("Create New Product"):
        st.balloons()
        st.success("✅ New chair created!")
        st.write("Wood life extended by 5+ years")

# Footer
st.markdown("---")
st.write("🪑 **IN SPACE FURNITURE** | Simple Working Version")
st.write("**Core Idea:** One wood → Multiple products → Until wood dies")
