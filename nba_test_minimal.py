"""
🏀 NBA Test - MINIMAL VERSION (Streamlit Docs Recommended)
Purpose: Test if basic Streamlit works, then add complexity gradually
"""

import streamlit as st
import os

st.set_page_config(page_title="NBA Minimal Test", layout="centered")

st.title("🏀 NBA Dashboard - Minimal Test")
st.markdown("**Following Streamlit deployment docs recommendations**")

# Step 1: Basic Streamlit test
st.success("✅ Step 1: Streamlit is running!")

# Step 2: Check files
st.subheader("📁 File System Check")
try:
    files = os.listdir(".")
    st.write(f"Found {len(files)} files in directory")
    
    # Check for database
    if "nba_data.sqlite" in files:
        db_size = os.path.getsize("nba_data.sqlite") / (1024*1024)
        st.success(f"✅ Database found: nba_data.sqlite ({db_size:.1f} MB)")
    else:
        st.error("❌ Database NOT found in deployment")
        
except Exception as e:
    st.error(f"❌ File check error: {e}")

# Step 3: Simple interactive element
st.subheader("🎯 Interactive Test")
if st.button("Click to test interactivity"):
    st.balloons()
    st.success("🎉 Interactivity works!")

# Step 4: Display some static content
st.subheader("📊 Static Content Test")
st.write("""
### NBA Analysis Dashboard
This is a test version following Streamlit deployment docs.

**If you see this:**
1. ✅ Streamlit is working
2. ✅ Basic Python execution works
3. ✅ Static content displays

**Next steps would be:**
1. Add database connection
2. Add simple query
3. Add visualization
""")

st.info("🔧 Based on Streamlit docs: Deploy gradually, test each step.")