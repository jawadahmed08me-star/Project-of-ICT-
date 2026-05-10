import streamlit as st

# --- Page Configuration ---
st.set_page_config(page_title="Mechanical Unit Converter", layout="centered")

# --- Identification Header ---
st.title("Mechanical Unit Converter & Material Density Checker")
st.subheader("Student Information")
st.info(f"**Name:** Jawad Ahmed  \n**Roll Number:** 25-ME-67")

---

# --- Sidebar / Navigation ---
option = st.sidebar.selectbox("Select Function", ["Unit Converter", "Material Density Checker"])

if option == "Unit Converter":
    st.header("⚙️ Mechanical Unit Converter")
    
    col1, col2 = st.columns(2)
    
    with col1:
        category = st.selectbox("Select Category", ["Length", "Pressure", "Energy"])
        value = st.number_input("Enter Value", value=1.0)

    if category == "Length":
        units = ["Meters (m)", "Millimeters (mm)", "Inches (in)", "Feet (ft)"]
        from_u = st.selectbox("From", units)
        to_u = st.selectbox("To", units)
        
        # Conversion factors to Meters
        factors = {"Meters (m)": 1.0, "Millimeters (mm)": 0.001, "Inches (in)": 0.0254, "Feet (ft)": 0.3048}
        result = value * (factors[from_u] / factors[to_u])

    elif category == "Pressure":
        units = ["Pascal (Pa)", "Bar", "PSI", "Atmosphere (atm)"]
        from_u = st.selectbox("From", units)
        to_u = st.selectbox("To", units)
        
        # Conversion factors to Pascal
        factors = {"Pascal (Pa)": 1.0, "Bar": 100000.0, "PSI": 6894.76, "Atmosphere (atm)": 101325.0}
        result = value * (factors[from_u] / factors[to_u])

    elif category == "Energy":
        units = ["Joules (J)", "Calories (cal)", "BTU", "Kilowatt-hour (kWh)"]
        from_u = st.selectbox("From", units)
        to_u = st.selectbox("To", units)
        
        # Conversion factors to Joules
        factors = {"Joules (J)": 1.0, "Calories (cal)": 4.184, "BTU": 1055.06, "Kilowatt-hour (kWh)": 3600000.0}
        result = value * (factors[from_u] / factors[to_u])

    st.success(f"**Result:** {value} {from_u} = {result:.4f} {to_u}")

else:
    st.header("⚖️ Material Density Checker")
    
    # Standard densities in kg/m^3
    densities = {
        "Steel": 7850,
        "Aluminum": 2700,
        "Copper": 8960,
        "Cast Iron": 7200,
        "Titanium": 4500,
        "Water": 1000,
        "Concrete": 2400
    }
    
    material = st.selectbox("Select Material", list(densities.keys()))
    
    st.write(f"The density of **{material}** is approximately:")
    st.metric(label="Density", value=f"{densities[material]} kg/m³")
    
    st.write("---")
    st.subheader("Mass Calculator")
    volume = st.number_input("Enter Volume (m³)", value=1.0)
    mass = volume * densities[material]
    st.write(f"The calculated mass for {volume} m³ of {material} is **{mass:,.2f} kg**.")
