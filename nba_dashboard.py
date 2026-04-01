"""
🏀 NBA Analysis Dashboard: San Antonio Spurs vs League (1990s-2020s)
Streamlit Dashboard with Cross-Data Analysis - LIGHT VERSION (42MB)
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sqlite3
import os

# Configuración página
st.set_page_config(
    page_title="NBA Analysis Dashboard",
    page_icon="🏀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Título principal
st.title("🏀 NBA Analysis: San Antonio Spurs vs League (1990s-2020s)")
st.markdown("### Interactive Dashboard with Cross-Data Analysis - Light Version (42MB)")

# Conexión a base de datos SQLite LIGERA
@st.cache_resource
def get_db_connection():
    # Primero intentar con base de datos ligera
    db_path = "nba_data.sqlite"
    if os.path.exists(db_path):
        st.sidebar.success("✅ Using light database (42MB)")
        return sqlite3.connect(db_path)
    else:
        # Fallback a muestra completa si existe
        db_path = "nba_sample.sqlite"
        if os.path.exists(db_path):
            st.sidebar.warning("⚠️ Using full database (2.2GB - may be slow)")
            return sqlite3.connect(db_path)
        else:
            st.error("❌ Database not found. Please ensure nba_data.sqlite is in the same directory.")
            return None

conn = get_db_connection()
if conn is None:
    st.stop()

# [REST OF THE CODE REMAINS THE SAME AS ORIGINAL nba_dashboard.py]
# ... todo el código original después de la conexión a la base de datos

# Cargar datos pre-procesados
@st.cache_data
def load_team_stats():
    query = """
    WITH team_stats AS (
        SELECT 
            p.player1_team_abbreviation as team_abbr,
            COUNT(DISTINCT p.player1_name) as total_players,
            SUM(
                CASE 
                    WHEN p.homedescription LIKE '%(% PTS%' OR p.visitordescription LIKE '%(% PTS%' THEN
                        CAST(SUBSTR(
                            COALESCE(p.homedescription, p.visitordescription),
                            INSTR(COALESCE(p.homedescription, p.visitordescription), '(') + 1,
                            2
                        ) AS INTEGER)
                    ELSE 0
                END
            ) as all_time_points,
            SUM(
                CASE 
                    WHEN p.homedescription LIKE '%(% BLK%' OR p.visitordescription LIKE '%(% BLK%' THEN
                        CAST(SUBSTR(
                            COALESCE(p.homedescription, p.visitordescription),
                            INSTR(COALESCE(p.homedescription, p.visitordescription), '(') + 1,
                            1
                        ) AS INTEGER)
                    ELSE 0
                END
            ) as all_time_blocks,
            COUNT(DISTINCT p.game_id) as estimated_games
        FROM play_by_play p
        JOIN game g ON p.game_id = g.game_id
        WHERE p.player1_team_abbreviation IN (
            'SAS', 'LAL', 'DAL', 'MIA', 'NYK'
        )
        AND g.game_date IS NOT NULL
        GROUP BY p.player1_team_abbreviation
    )
    SELECT 
        team_abbr,
        total_players,
        all_time_points,
        all_time_blocks,
        estimated_games,
        ROUND(CAST(all_time_points AS REAL) / estimated_games, 2) as ppg,
        ROUND(CAST(all_time_blocks AS REAL) / estimated_games, 2) as bpg
    FROM team_stats
    WHERE estimated_games >= 10
    ORDER BY all_time_points DESC
    """
    return pd.read_sql_query(query, conn)

# [CONTINUAR CON EL RESTO DEL CÓDIGO ORIGINAL...]
