# controlador/ventasReales/categoria_ingresos_controlador.py
from datetime import timedelta
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from vista.base_vista import BaseVista
from modelo.ventas_reales_modelo import VentasRealesModelo
from vista.ventasRealesVista.categoria_ingresos_vista import CategoriaIngresosVista
from vista.ventasRealesVista.clases_ingresos_vista import ClasesIngresosVista
from vista.componentes.sidebar_ventas_real import SideBarVentaReal
from .clases_ingresos_controlador import ClasesIngresosControlador
from vista.componentes.info_filtros import InfoFiltros

class CategoriaIngresosControlador(BaseVista):
    def __init__(self):
        self.modelo = VentasRealesModelo()
        self.vista_componente = SideBarVentaReal()
        self.vista = CategoriaIngresosVista()
        self.vista_clases = ClasesIngresosVista()
        self.controlador_clases = ClasesIngresosControlador()
        self.info_filtros = InfoFiltros()


    def ejecutar_vista_ventas(self):
        """
        Ejecuta la vista completa de categorías e ingresos con filtros
        """
        # Mostrar título
        self.mostrar_titulo("📈 Ventas por Categoría")
        
        # Mostrar sidebar con filtros
        vendedores_seleccionados, fecha_inicio, fecha_fin = self.vista_componente.mostrar_sidebar_ventasReales(self.modelo)

        # Extraer año seleccionado de las fechas
        año_seleccionado = fecha_inicio.year if fecha_inicio else None

        # Verificar que se haya seleccionado al menos un vendedor
        if not vendedores_seleccionados:
            st.warning("Por favor, selecciona al menos un vendedor para mostrar los datos.")
            return

        # Obtener datos según los filtros seleccionados
        with st.spinner("Cargando datos de categorías..."):
            df_categorias = self.obtener_datos_filtrados(vendedores_seleccionados, fecha_inicio, fecha_fin)
            df_clases = self.controlador_clases.obtener_datos_filtrados(vendedores_seleccionados, fecha_inicio, fecha_fin)


        if not df_categorias.empty:
            # Mostrar información del filtro aplicado
            self.info_filtros.mostrar_info_filtro(vendedores_seleccionados, fecha_inicio, fecha_fin)

            # Dividir la pantalla en dos columnas
            col1, col2 = st.columns([2, 1])
            
            with col1:
                # Preparar datos para gráfica de pastel
                df_grafica = self.vista.preparar_datos_grafica_pastel(df_categorias)
                
                # Crear y mostrar gráfica de pastel
                if not df_grafica.empty:
                    fig = self.vista.crear_grafica_pastel(df_grafica, vendedores_seleccionados)
                    if fig:
                        st.plotly_chart(fig, use_container_width=True)
                else:
                    st.warning("No hay datos suficientes para generar la gráfica de pastel")
            
            with col2:
                # Mostrar top 7 categorías como resumen
                self.vista.mostrar_top_categorias(df_categorias, 9)
            
            st.markdown("---")
            
            # Gráfica de líneas mensuales
            if año_seleccionado:
                st.subheader("📈 Tendencia de Ventas Mensuales")
                self.vista_clases.generar_grafica_lineas_ingresos_mensuales(df_clases, vendedores_seleccionados, año_seleccionado)
                st.markdown("---")

            # Mostrar tabla completa
            self.vista.mostrar_tabla_categorias(df_categorias)

        else:
            st.error("No se pudieron cargar los datos de categorías para los filtros seleccionados")
            st.info("Verifica que:")
            st.write("- Los vendedores seleccionados tengan datos en el período")
            st.write("- El rango de fechas contenga información")
            st.write("- La conexión a la base de datos esté funcionando")

    def obtener_datos_filtrados(self, vendedores_lista, fecha_inicio=None, fecha_fin=None):
        """
        Obtiene los datos según los filtros aplicados para múltiples vendedores
        """
        df_total = pd.DataFrame()
        
        try:
            for vendedor in vendedores_lista:
                if vendedor == "Piso":
                    df_temp = self.modelo.obtener_categoria_ingresos_piso(fecha_inicio, fecha_fin)
                else:
                    df_temp = self.modelo.obtener_categoria_ingresos_vendedor(vendedor, fecha_inicio, fecha_fin)
                
                # Agregar columna con el nombre del vendedor para identificación
                if not df_temp.empty:
                    df_temp['Vendedor'] = vendedor
                    df_total = pd.concat([df_total, df_temp], ignore_index=True)
                else:
                    st.info(f"No se encontraron datos para {vendedor} en el período seleccionado")
            
            # Verificar si tenemos datos agregados
            if df_total.empty:
                st.warning("No se encontraron datos para ninguno de los vendedores seleccionados")
                return pd.DataFrame()
            
            # Validar estructura de datos
            columnas_requeridas = ['Categoria', 'TotalIngresosUSD']
            columnas_faltantes = [col for col in columnas_requeridas if col not in df_total.columns]
            
            if columnas_faltantes:
                st.error(f"Faltan columnas requeridas en los datos: {columnas_faltantes}")
                st.write("Columnas disponibles:", df_total.columns.tolist())
                return pd.DataFrame()
            
            # # Si necesitamos FechaReal para gráficas mensuales, verificar que existe
            # if 'FechaReal' not in df_total.columns and fecha_inicio and fecha_fin:
            #     st.warning("La columna 'FechaReal' no está disponible. Las gráficas mensuales no se mostrarán.")
            
            return df_total
            
        except Exception as e:
            st.error(f"Error al obtener datos filtrados: {str(e)}")
            return pd.DataFrame()
        

    def validar_datos(self, df):
        """
        Valida que los datos tienen la estructura correcta
        """
        if df.empty:
            return False, "DataFrame vacío"
        
        columnas_requeridas = ['Categoria', 'TotalIngresosUSD']
        columnas_faltantes = [col for col in columnas_requeridas if col not in df.columns]
        
        if columnas_faltantes:
            return False, f"Faltan columnas: {columnas_faltantes}"
        
        # Verificar que TotalIngresosUSD es numérico
        if not pd.api.types.is_numeric_dtype(df['TotalIngresosUSD']):
            return False, "La columna TotalIngresosUSD debe ser numérica"
        
        return True, "Datos válidos"