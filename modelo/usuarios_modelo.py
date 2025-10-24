# modelo/usuarios_modelo.py
import pandas as pd
import streamlit as st
from .db_connection import DatabaseConnection

class UsuariosModelo:
    def __init__(self):
        self.db = DatabaseConnection()
    
    def validar_usuario(self, correo, password):
        """Valida si existe un usuario con ese correo y password"""
        query = """
            SELECT IdUsuario, Nombre, Apellido, Cargo, Zona, Status
            FROM UsuariosCIC
            WHERE Correo = ? AND Password = ? AND Status = 1
        """
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(query, (correo, password))
        row = cursor.fetchone()
        conn.close()
        return row  # None si no existe
