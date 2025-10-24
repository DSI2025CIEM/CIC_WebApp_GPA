# controlador/reportes/kilometraje_controlador.py
import streamlit as st
from vista.base_vista import BaseVista
from vista.kilometraje_vista import KilometrajeVista
from modelo.kilometraje_modelo import KilometrajeModelo
import pandas as pd

class KilometrajeControlador(BaseVista):
    def __init__(self):
        self.kilometraje_vista = KilometrajeVista()
        self.kilometraje_modelo = KilometrajeModelo()

    def ejecutar_vista_kilometraje(self):
        self.mostrar_titulo("🚗 Registro del Kilometraje GPS")

        with st.form("Ingrese Kilometraje"):
            vendedor = self.kilometraje_vista.vendedores_real_selectbox()
            kilometros = self.kilometraje_vista.valor_kilometraje_input()
            descripcion = self.kilometraje_vista.descripcion_input()
            fecha_movilidad = self.kilometraje_vista.fechaKilometraje_input()

            submit_button = st.form_submit_button("Guardar Kilometraje", use_container_width=True)

            if submit_button:

                if kilometros is None:
                    st.warning("Ingrese Kilometros Validos")
                else:
                    self.kilometraje_modelo.insertar_kilometraje(
                        vendedor=vendedor,
                        kilometros=kilometros,
                        descripcion=descripcion,
                        fecha_movilidad=fecha_movilidad
                    )
        
        # Mostrar tabla de registros
        st.markdown("---")  # Separador visual
        st.subheader("📋 Registros de Kilometraje")
        
        # Opción para seleccionar cuántos registros mostrar
        col1, col2 = st.columns([3, 1])
        with col2:
            # --- En tu interfaz Streamlit ---
            limite = st.selectbox(
                "Mostrar últimos:",
                options=["Todos", 10, 25, 50, 100],
                index=2  # por defecto 25
            )

        
        # Obtener y mostrar los datos
        df_registros = self.kilometraje_modelo.obtener_registros_kilometraje(limite)
        
        if df_registros is not None and not df_registros.empty:
            # Formatear las columnas para mejor visualización
            df_display = df_registros.copy()
            
            # Formatear fechas
            if 'Fecha_Movilidad' in df_display.columns:
                df_display['Fecha_Movilidad'] = pd.to_datetime(df_display['Fecha_Movilidad']).dt.strftime('%d/%m/%Y')
            
            if 'Fecha_Registro' in df_display.columns:
                df_display['Fecha_Registro'] = pd.to_datetime(df_display['Fecha_Registro']).dt.strftime('%d/%m/%Y %H:%M')
            
            # Formatear kilómetros con comas
            if 'Kilometros' in df_display.columns:
                df_display['Kilometros'] = df_display['Kilometros'].apply(lambda x: f"{x:,.2f}")
            
            # Renombrar columnas para mejor presentación
            df_display.columns = ['Vendedor', 'Kilómetros', 'Descripción', 'Fecha Movilidad', 'Fecha Registro']
            
            # Mostrar la tabla
            st.dataframe(
                df_display,
                use_container_width=True,
                hide_index=True
            )
            
            # # Mostrar resumen estadístico
            # st.markdown("---")
            # col1, col2, col3 = st.columns(3)
            
            # with col1:
            #     total_km = df_registros['Kilometros'].sum()
            #     st.metric("Total Kilómetros", f"{total_km:,.2f} km")
            
            # with col2:
            #     promedio_km = df_registros['Kilometros'].mean()
            #     st.metric("Promedio", f"{promedio_km:,.2f} km")
            
            # with col3:
            #     total_registros = len(df_registros)
            #     st.metric("Total Registros", total_registros)
        
        else:
            st.info("No hay registros de kilometraje disponibles.")