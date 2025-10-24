# controlador/ventasReales/clases_cantidad_controlador.py
from datetime import timedelta
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from vista.base_vista import BaseVista
from modelo.ventas_reales_modelo import VentasRealesModelo
from vista.ventasRealesVista.clases_cantidad_vista import ClasesCantidadVista
from vista.componentes.sidebar_ventas_real import SideBarVentaReal
from vista.componentes.info_filtros import InfoFiltros

class ClasesCantidadControlador(BaseVista):
    def __init__(self):
        self.modelo = VentasRealesModelo()
        self.vista = ClasesCantidadVista()
        self.vista_componente = SideBarVentaReal()
        self.info_filtros = InfoFiltros() 

    def ejecutar_vista_ventas(self):
        """
        Ejecuta la vista completa de cantidad de clases con filtros
        """
        # Mostrar título
        self.mostrar_titulo("📊 Cantidad de Clases Vendidas")
        
        # Mostrar sidebar con filtros
        vendedores_seleccionados, fecha_inicio, fecha_fin = self.vista_componente.mostrar_sidebar_ventasReales(self.modelo)

        # Extraer año seleccionado de las fechas
        año_seleccionado = fecha_inicio.year if fecha_inicio else None

        # Verificar que se haya seleccionado al menos un vendedor
        if not vendedores_seleccionados:
            st.warning("Por favor, selecciona al menos un vendedor para mostrar los datos.")
            return

        # Obtener datos según los filtros seleccionados
        with st.spinner("Cargando datos de cantidad de clases..."):
            df_clases = self.obtener_datos_filtrados(vendedores_seleccionados, fecha_inicio, fecha_fin)
        
        if not df_clases.empty:
            # Mostrar información del filtro aplicado
            self.info_filtros.mostrar_info_filtro(vendedores_seleccionados, fecha_inicio, fecha_fin)

            # Dividir la pantalla en dos columnas
            col1, col2 = st.columns([2, 1])
            
            with col1:
                # Preparar datos para gráfica de pastel
                df_grafica = self.vista.preparar_datos_grafica_pastel(df_clases)
                
                # Crear y mostrar gráfica de pastel
                fig = self.vista.crear_grafica_pastel(df_grafica, vendedores_seleccionados)
                if fig:
                    st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                # Mostrar top 5 clases por cantidad como resumen
                st.subheader("🏆 Top 5 Cantidad de Clases Vendidas")
                
                # Agrupar por clase en caso de múltiples fechas
                df_top = df_clases.groupby(['Clase']).agg({
                    'clases_fact': 'sum'
                }).reset_index().sort_values('clases_fact', ascending=False)
                
                top_5 = df_top.head(5)
                for idx, row in top_5.iterrows():
                    st.write(f"**{row['Clase']}**")
                    st.write(f"{int(row['clases_fact'])}")
                    st.write("---")
            
            st.markdown("---")
            # Gráfica de líneas
            st.subheader("📈 Tendencia de Cantidad Vendida Mensual")
            self.vista.generar_grafica_lineas_cantidad_mensuales(df_clases, vendedores_seleccionados, año_seleccionado)

            st.markdown("---")
            
            # Mostrar tabla completa
            self.vista.mostrar_tabla_clases(df_clases, vendedores_seleccionados)

        else:
            st.error("No se pudieron cargar los datos de cantidad de clases para los filtros seleccionados")

    def obtener_datos_filtrados(self, vendedores_lista, fecha_inicio=None, fecha_fin=None):
        """
        Obtiene los datos según los filtros aplicados (ahora acepta una lista de vendedores)
        """
        # Combinar datos de todos los vendedores seleccionados
        df_total = pd.DataFrame()
        
        for vendedor in vendedores_lista:
            if vendedor == "Piso":
                df_temp = self.modelo.obtener_clases_cantidad_piso(fecha_inicio, fecha_fin)
            else:
                df_temp = self.modelo.obtener_clases_cantidad_vendedor(vendedor, fecha_inicio, fecha_fin)
            
            # Agregar columna con el nombre del vendedor para identificación
            if not df_temp.empty:
                df_temp['Vendedor'] = vendedor
                df_total = pd.concat([df_total, df_temp], ignore_index=True)
        
        return df_total
    
