"""
🏀 NBA Dashboard - VERSIÓN SIMPLE PARA DIAGNÓSTICO
"""

import streamlit as st
import sqlite3
import os

st.set_page_config(page_title="NBA Simple Test", page_icon="🏀")

st.title("🏀 NBA Dashboard - Simple Test Version")

# Verificar que archivos existen
st.subheader("📁 File Check")
files = os.listdir(".")
st.write("Files in directory:", files)

# Verificar base de datos
db_path = "nba_data.sqlite"
if os.path.exists(db_path):
    st.success(f"✅ Database found: {db_path}")
    st.write(f"Size: {os.path.getsize(db_path) / (1024*1024):.1f} MB")
    
    try:
        # Intentar conexión simple
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Listar tablas
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        st.success("✅ Database connection successful!")
        st.write("Tables in database:", [t[0] for t in tables])
        
        # Contar registros en play_by_play
        if 'play_by_play' in [t[0] for t in tables]:
            cursor.execute("SELECT COUNT(*) FROM play_by_play;")
            count = cursor.fetchone()[0]
            st.write(f"Records in play_by_play: {count:,}")
        
        conn.close()
        
    except Exception as e:
        st.error(f"❌ Database error: {str(e)}")
else:
    st.error(f"❌ Database NOT found: {db_path}")

# Test de Streamlit básico
st.subheader("🎯 Streamlit Test")
st.write("If you see this, Streamlit is working!")
st.button("Test Button")

st.success("🎉 Simple version loaded successfully!")