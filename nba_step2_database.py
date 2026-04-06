"""
🏀 NBA Dashboard - STEP 2: Database Connection Test
Following Streamlit docs gradual deployment strategy
"""

import streamlit as st
import os
import sqlite3

st.set_page_config(page_title="NBA Step 2 - DB Test", layout="centered")

st.title("🏀 NBA Dashboard - Step 2: Database Test")
st.markdown("**Gradual deployment: Testing database connection**")

# Step 1: Basic check
st.success("✅ Step 1: Streamlit is running!")

# Step 2: Check files
st.subheader("📁 File System Check")
try:
    files = os.listdir(".")
    st.write(f"Found {len(files)} files in directory")
    
    # List important files
    important_files = [f for f in files if f.endswith(('.py', '.sqlite', '.txt', '.md'))]
    st.write("Important files:", important_files)
    
except Exception as e:
    st.error(f"❌ File check error: {e}")
    st.stop()

# Step 3: Database connection test
st.subheader("🔗 Database Connection Test")

db_path = "nba_data.sqlite"
if os.path.exists(db_path):
    db_size = os.path.getsize(db_path) / (1024*1024)
    st.success(f"✅ Database found: {db_path} ({db_size:.1f} MB)")
    
    try:
        # Attempt connection
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Get table list
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        if tables:
            st.success(f"✅ Connected! Found {len(tables)} tables")
            st.write("Tables:", [t[0] for t in tables])
            
            # Try a simple count query on first table
            first_table = tables[0][0]
            try:
                cursor.execute(f"SELECT COUNT(*) FROM {first_table};")
                count = cursor.fetchone()[0]
                st.info(f"📊 Table '{first_table}' has {count:,} records")
            except:
                st.warning(f"⚠️ Could not count records in '{first_table}'")
                
        else:
            st.warning("⚠️ Connected but no tables found")
            
        conn.close()
        
    except sqlite3.Error as e:
        st.error(f"❌ Database connection error: {e}")
        
else:
    st.error(f"❌ Database NOT found: {db_path}")
    st.info("This suggests the file isn't in the deployment or Git")

# Step 4: Simple interactive test
st.subheader("🎯 Interactive Elements")
if st.button("Test Database Connection"):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' LIMIT 1;")
        table = cursor.fetchone()
        conn.close()
        
        if table:
            st.success(f"🎉 Live connection successful! First table: {table[0]}")
        else:
            st.warning("⚠️ Connected but no tables")
    except Exception as e:
        st.error(f"❌ Live connection failed: {e}")

# Step 5: Next steps
st.subheader("📈 Next Steps")
st.write("""
**If this works:**
1. ✅ Streamlit runs
2. ✅ Database file is present  
3. ✅ Database connection works

**Next step (Step 3):** Add a simple query and display results
""")

st.info("🔧 Following Streamlit docs: Test each component separately")