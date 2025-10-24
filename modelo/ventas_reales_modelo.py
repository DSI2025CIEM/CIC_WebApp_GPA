# modelo/ventas_reales_modelo.py
import pandas as pd
import streamlit as st
from datetime import datetime, timedelta
from .db_connection import DatabaseConnection

class VentasRealesModelo:
    def __init__(self):
        self.db = DatabaseConnection()

    # def obtener_clientes_ingresos_multiples_vendedores(self, vendedores_lista, fecha_inicio=None, fecha_fin=None):
    #     """
    #     Obtiene los ingresos por cliente para múltiples vendedores
    #     """
    #     # Construir filtros de fecha si se proporcionan
    #     filtro_fecha = ""
    #     if fecha_inicio and fecha_fin:
    #         filtro_fecha = f"AND d.Fecha BETWEEN '{fecha_inicio}' AND '{fecha_fin}'"
        
    #     # Construir condición WHERE para múltiples vendedores
    #     condiciones_vendedores = []
    #     for vendedor in vendedores_lista:
    #         if vendedor == "Piso":
    #             condiciones_vendedores.append("d.RepresentanteDeVentas LIKE 'Piso%'")
    #         else:
    #             condiciones_vendedores.append(f"d.RepresentanteDeVentas = '{vendedor}'")
        
    #     where_vendedores = " OR ".join(condiciones_vendedores)
        
    #     query = f"""
    #     SELECT
    #         d.NombreCliente,
    #         d.NumeroDeDocumento,
    #         SUM(d.IngresosUSD) as ingresos_fact,
    #         d.Fecha as FechaReal,
    #         CASE 
    #             WHEN d.RepresentanteDeVentas LIKE 'Piso%' THEN 'Piso'
    #             ELSE d.RepresentanteDeVentas
    #         END AS Vendedor
    #     FROM dev_Detalle_Corregida d
    #     WHERE ({where_vendedores})
    #     {filtro_fecha}
    #     GROUP BY d.NumeroDeDocumento, d.NombreCliente, d.Fecha, 
    #              CASE 
    #                  WHEN d.RepresentanteDeVentas LIKE 'Piso%' THEN 'Piso'
    #                  ELSE d.RepresentanteDeVentas
    #              END
    #     ORDER BY SUM(d.IngresosUSD) DESC
    #     """
        
    #     try:
    #         df = pd.read_sql_query(query, self.db.get_connection())
    #         return df
    #     except Exception as e:
    #         st.error(f"Error al obtener datos de múltiples vendedores: {str(e)}")
    #         return pd.DataFrame()
        

    # def obtener_clases_ingresos_multiples_vendedores(self, vendedores_lista, fecha_inicio=None, fecha_fin=None):
    #     """
    #     Obtiene los ingresos por clase para múltiples vendedores
    #     """
    #     # Construir filtros de fecha si se proporcionan
    #     filtro_fecha = ""
    #     if fecha_inicio and fecha_fin:
    #         filtro_fecha = f"AND d.Fecha BETWEEN '{fecha_inicio}' AND '{fecha_fin}'"
        
    #     # Construir condición WHERE para múltiples vendedores
    #     condiciones_vendedores = []
    #     for vendedor in vendedores_lista:
    #         if vendedor == "Piso":
    #             condiciones_vendedores.append("d.RepresentanteDeVentas LIKE 'Piso%'")
    #         else:
    #             condiciones_vendedores.append(f"d.RepresentanteDeVentas = '{vendedor}'")
        
    #     where_vendedores = " OR ".join(condiciones_vendedores)
        
    #     query = f"""
    #     SELECT
    #         d.Clase,
    #         d.NumeroDeDocumento,
    #         SUM(d.IngresosUSD) as ingresos_fact,
    #         d.Fecha as FechaReal,
    #         CASE 
    #             WHEN d.RepresentanteDeVentas LIKE 'Piso%' THEN 'Piso'
    #             ELSE d.RepresentanteDeVentas
    #         END AS Vendedor
    #     FROM dev_Detalle_Corregida d
    #     WHERE ({where_vendedores})
    #     {filtro_fecha}
    #     GROUP BY d.NumeroDeDocumento, d.Clase, d.Fecha, 
    #              CASE 
    #                  WHEN d.RepresentanteDeVentas LIKE 'Piso%' THEN 'Piso'
    #                  ELSE d.RepresentanteDeVentas
    #              END
    #     ORDER BY SUM(d.IngresosUSD) DESC
    #     """
        
    #     try:
    #         df = pd.read_sql_query(query, self.db.get_connection())
    #         return df
    #     except Exception as e:
    #         st.error(f"Error al obtener datos de múltiples vendedores: {str(e)}")
    #         return pd.DataFrame()
        

    # def obtener_clases_cantidad_multiples_vendedores(self, vendedores_lista, fecha_inicio=None, fecha_fin=None):
    #     """
    #     Obtiene la cantidad de clases para múltiples vendedores
    #     """
    #     # Construir filtros de fecha si se proporcionan
    #     filtro_fecha = ""
    #     if fecha_inicio and fecha_fin:
    #         filtro_fecha = f"AND d.Fecha BETWEEN '{fecha_inicio}' AND '{fecha_fin}'"
        
    #     # Construir condición WHERE para múltiples vendedores
    #     condiciones_vendedores = []
    #     for vendedor in vendedores_lista:
    #         if vendedor == "Piso":
    #             condiciones_vendedores.append("d.RepresentanteDeVentas LIKE 'Piso%'")
    #         else:
    #             condiciones_vendedores.append(f"d.RepresentanteDeVentas = '{vendedor}'")
        
    #     where_vendedores = " OR ".join(condiciones_vendedores)
        
    #     query = f"""
    #     SELECT
    #         d.Clase,
    #         d.NumeroDeDocumento,
    #         SUM(d.CantidadVendida) as ingresos_fact,
    #         d.Fecha as FechaReal,
    #         CASE 
    #             WHEN d.RepresentanteDeVentas LIKE 'Piso%' THEN 'Piso'
    #             ELSE d.RepresentanteDeVentas
    #         END AS Vendedor
    #     FROM dev_Detalle_Corregida d
    #     WHERE ({where_vendedores})
    #     {filtro_fecha}
    #     GROUP BY d.NumeroDeDocumento, d.Clase, d.Fecha, 
    #              CASE 
    #                  WHEN d.RepresentanteDeVentas LIKE 'Piso%' THEN 'Piso'
    #                  ELSE d.RepresentanteDeVentas
    #              END
    #     ORDER BY SUM(d.CantidadVendida) DESC
    #     """
        
    #     try:
    #         df = pd.read_sql_query(query, self.db.get_connection())
    #         return df
    #     except Exception as e:
    #         st.error(f"Error al obtener datos de múltiples vendedores: {str(e)}")
    #         return pd.DataFrame()
        

    # def obtener_meses_años_disponibles_multiples(self, vendedores_lista):
    #     """
    #     Obtiene los meses y años disponibles para múltiples vendedores
    #     """
    #     # Construir condición WHERE para múltiples vendedores
    #     condiciones_vendedores = []
    #     for vendedor in vendedores_lista:
    #         if vendedor == "Piso":
    #             condiciones_vendedores.append("d.RepresentanteDeVentas LIKE 'Piso%'")
    #         else:
    #             condiciones_vendedores.append(f"d.RepresentanteDeVentas = '{vendedor}'")
        
    #     where_vendedores = " OR ".join(condiciones_vendedores)
        
    #     query = f"""
    #     SELECT 
    #         YEAR(d.Fecha) AS Año,
    #         MONTH(d.Fecha) AS Mes
    #     FROM dev_Detalle_Corregida d
    #     WHERE ({where_vendedores})
    #     GROUP BY YEAR(d.Fecha), MONTH(d.Fecha)
    #     ORDER BY Año DESC, Mes DESC
    #     """
        
    #     try:
    #         df = pd.read_sql_query(query, self.db.get_connection())
    #         return df
    #     except Exception as e:
    #         st.error(f"Error al obtener meses y años para múltiples vendedores: {str(e)}")
    #         return pd.DataFrame()




    """
    Consultas para obtener filtro de nombres y fechas 
    Se usa en modelo/vendedores_registrados.py
    """
    # Mantener todos los métodos existentes:
    def obtener_vendedores_ventas_reales(self):
        """
        Obtiene los representantes de ventas reales para filtro
        """
        query = """
        SELECT DISTINCT
            CASE 
                WHEN d.RepresentanteDeVentas LIKE 'Piso%' THEN 'Piso'
                ELSE d.RepresentanteDeVentas
            END AS RealRepSales
        FROM dev_Detalle_Corregida d
        WHERE d.RepresentanteDeVentas IS NOT NULL
        ORDER BY RealRepSales
        """
        
        try:
            df = pd.read_sql_query(query, self.db.get_connection())
            return df['RealRepSales'].tolist()
        except Exception as e:
            st.error(f"Error al obtener vendedores: {str(e)}")
            return []
    
    def obtener_meses_años_disponibles(self, vendedor=None):
        """
        Obtiene los meses y años disponibles basado en Fecha de dev_Detalles
        Se usa en vista/componentes/sidebar_ventas_real.py
        """
        if vendedor and vendedor != "General":
            if vendedor == "Piso":
                where_clause = "WHERE d.RepresentanteDeVentas LIKE 'Piso%'"
            else:
                where_clause = f"WHERE d.RepresentanteDeVentas = '{vendedor}'"
        else:
            where_clause = ""
            
        query = f"""
        SELECT 
            YEAR(d.Fecha) AS Año,
            MONTH(d.Fecha) AS Mes
        FROM dev_Detalle_Corregida d
        {where_clause}
        GROUP BY YEAR(d.Fecha), MONTH(d.Fecha)
        ORDER BY Año DESC, Mes DESC
        """
        
        try:
            df = pd.read_sql_query(query, self.db.get_connection())
            return df
        except Exception as e:
            st.error(f"Error al obtener meses y años: {str(e)}")
            return pd.DataFrame()







    """
    Consultas para obtener datos de los ingresos de las clases
    """
    def obtener_clases_ingresos_general(self, fecha_inicio=None, fecha_fin=None):
        """
        Obtiene los ingresos por clase desde la base de datos (todos los vendedores)
        """
        # Construir filtros de fecha si se proporcionan
        filtro_fecha = ""
        if fecha_inicio and fecha_fin:
            filtro_fecha = f"WHERE d.Fecha BETWEEN '{fecha_inicio}' AND '{fecha_fin}'"
        
        query = f"""
        SELECT
            d.Clase,
            d.NumeroDeDocumento,
            SUM(d.IngresosUSD) as ingresos_fact,
            d.Fecha as FechaReal
        FROM dev_Detalle_Corregida d
        {filtro_fecha}
        GROUP BY d.NumeroDeDocumento, d.Clase, d.Fecha
        ORDER BY SUM(d.IngresosUSD) DESC
        """
        
        try:
            df = pd.read_sql_query(query, self.db.get_connection())
            return df
        except Exception as e:
            st.error(f"Error al obtener datos: {str(e)}")
            return pd.DataFrame()
        
    def obtener_clases_ingresos_vendedor(self, vendedor, fecha_inicio=None, fecha_fin=None):
        """
        Obtiene ingresos de clase para un representante de venta individual
        """
        # Construir filtros de fecha si se proporcionan
        filtro_fecha = ""
        if fecha_inicio and fecha_fin:
            filtro_fecha = f"AND d.Fecha BETWEEN '{fecha_inicio}' AND '{fecha_fin}'"
        
        query = f"""
        SELECT
            d.Clase,
            d.NumeroDeDocumento,
            SUM(d.IngresosUSD) as ingresos_fact,
            d.Fecha as FechaReal
        FROM dev_Detalle_Corregida d
        WHERE d.RepresentanteDeVentas = '{vendedor}'
        AND d.Clase != 'SERVICIOS ADMINISTRATIVOS'
        {filtro_fecha}
        GROUP BY d.NumeroDeDocumento, d.Clase, d.Fecha
        ORDER BY SUM(d.IngresosUSD) DESC
        """
        
        try:
            df = pd.read_sql_query(query, self.db.get_connection())
            return df
        except Exception as e:
            st.error(f"Error al obtener datos del vendedor: {str(e)}")
            return pd.DataFrame()

    def obtener_clases_ingresos_piso(self, fecha_inicio=None, fecha_fin=None):
        """
        Obtiene ingresos de clase cuando el representante de venta es piso
        """
        # Construir filtros de fecha si se proporcionan
        filtro_fecha = ""
        if fecha_inicio and fecha_fin:
            filtro_fecha = f"AND d.Fecha BETWEEN '{fecha_inicio}' AND '{fecha_fin}'"
            
        query = f"""
        SELECT
            d.Clase,
            d.NumeroDeDocumento,
            SUM(d.IngresosUSD) as ingresos_fact,
            d.Fecha as FechaReal
        FROM dev_Detalle_Corregida d
        WHERE d.RepresentanteDeVentas LIKE 'Piso%' 
        AND d.Clase != 'SERVICIOS ADMINISTRATIVOS'
        {filtro_fecha}
        GROUP BY d.NumeroDeDocumento, d.Clase, d.Fecha
        ORDER BY SUM(d.IngresosUSD) DESC
        """
        
        try:
            df = pd.read_sql_query(query, self.db.get_connection())
            return df
        except Exception as e:
            st.error(f"Error al obtener datos de piso: {str(e)}")
            return pd.DataFrame()
        
    
    






    

    """
    Consultas para obtener datos de cantidad de las clases
    """
    def obtener_clases_cantidad_general(self, fecha_inicio=None, fecha_fin=None):
        """
        Obtiene la cantidad por clase desde la base de datos (todos los vendedores)
        """
        # Construir filtros de fecha si se proporcionan
        filtro_fecha = ""
        if fecha_inicio and fecha_fin:
            filtro_fecha = f"WHERE d.Fecha BETWEEN '{fecha_inicio}' AND '{fecha_fin}'"
        
        query = f"""
        SELECT
            d.Clase,
            d.NumeroDeDocumento,
            SUM(d.CantidadVendida) as clases_fact,
            d.Fecha as FechaReal
        FROM dev_Detalle_Corregida d
        GROUP BY d.NumeroDeDocumento, d.Clase, d.Fecha
        ORDER BY SUM(d.CantidadVendida) DESC
        """
        
        try:
            df = pd.read_sql_query(query, self.db.get_connection())
            return df
        except Exception as e:
            st.error(f"Error al obtener datos: {str(e)}")
            return pd.DataFrame()
        
    def obtener_clases_cantidad_vendedor(self, vendedor, fecha_inicio=None, fecha_fin=None):
        """
        Obtiene cantidad de clase para un representante de venta individual
        """
        # Construir filtros de fecha si se proporcionan
        filtro_fecha = ""
        if fecha_inicio and fecha_fin:
            filtro_fecha = f"AND d.Fecha BETWEEN '{fecha_inicio}' AND '{fecha_fin}'"
        
        query = f"""
        SELECT
            d.Clase,
            d.NumeroDeDocumento,
            SUM(d.CantidadVendida) as clases_fact,
            d.Fecha as FechaReal
        FROM dev_Detalle_Corregida d
        WHERE d.RepresentanteDeVentas = '{vendedor}'
        AND d.Clase != 'SERVICIOS ADMINISTRATIVOS'
        {filtro_fecha}
        GROUP BY d.NumeroDeDocumento, d.Clase, d.Fecha
        ORDER BY SUM(d.CantidadVendida) DESC
        """
        
        try:
            df = pd.read_sql_query(query, self.db.get_connection())
            return df
        except Exception as e:
            st.error(f"Error al obtener datos del vendedor: {str(e)}")
            return pd.DataFrame()

    def obtener_clases_cantidad_piso(self, fecha_inicio=None, fecha_fin=None):
        """
        Obtiene cantidad de clase cuando el representante de venta es piso
        """
        # Construir filtros de fecha si se proporcionan
        filtro_fecha = ""
        if fecha_inicio and fecha_fin:
            filtro_fecha = f"AND d.Fecha BETWEEN '{fecha_inicio}' AND '{fecha_fin}'"
            
        query = f"""
        SELECT
            d.Clase,
            d.NumeroDeDocumento,
            SUM(d.CantidadVendida) as clases_fact,
            d.Fecha as FechaReal
        FROM dev_Detalle_Corregida d
        WHERE d.RepresentanteDeVentas LIKE 'Piso%' 
        AND d.Clase != 'SERVICIOS ADMINISTRATIVOS'
        {filtro_fecha}
        GROUP BY d.NumeroDeDocumento, d.Clase, d.Fecha
        ORDER BY SUM(d.CantidadVendida) DESC
        """
        
        try:
            df = pd.read_sql_query(query, self.db.get_connection())
            return df
        except Exception as e:
            st.error(f"Error al obtener datos de piso: {str(e)}")
            return pd.DataFrame()
        
        
    







    """
    Consultas para obtener datos de los ingresos de los clientes 
    """
    def obtener_clientes_ingresos_general(self, fecha_inicio=None, fecha_fin=None):
        """
        Obtiene los ingresos por cliente desde la base de datos (todos los vendedores)
        """
        # Construir filtros de fecha si se proporcionan
        filtro_fecha = ""
        if fecha_inicio and fecha_fin:
            filtro_fecha = f"WHERE d.Fecha BETWEEN '{fecha_inicio}' AND '{fecha_fin}'"
        
        query = f"""
        SELECT
            d.NombreCliente,
            d.NumeroDeDocumento,
            SUM(d.IngresosUSD) as ingresos_fact,
            d.Fecha as FechaReal
        FROM dev_Detalle_Corregida d
        {filtro_fecha}
        GROUP BY d.NumeroDeDocumento, d.NombreCliente, d.Fecha
        ORDER BY SUM(d.IngresosUSD) DESC
        """
        
        try:
            df = pd.read_sql_query(query, self.db.get_connection())
            return df
        except Exception as e:
            st.error(f"Error al obtener datos: {str(e)}")
            return pd.DataFrame()
        
    def obtener_clientes_ingresos_vendedor(self, vendedor, fecha_inicio=None, fecha_fin=None):
        """
        Obtiene ingresos de cliente para un representante de venta individual
        """
        # Construir filtros de fecha si se proporcionan
        filtro_fecha = ""
        if fecha_inicio and fecha_fin:
            filtro_fecha = f"AND d.Fecha BETWEEN '{fecha_inicio}' AND '{fecha_fin}'"
        
        query = f"""
        SELECT
            d.NombreCliente,
            d.NumeroDeDocumento,
            SUM(d.IngresosUSD) as ingresos_fact,
            d.Fecha as FechaReal
        FROM dev_Detalle_Corregida d
        WHERE d.RepresentanteDeVentas = '{vendedor}'
        AND d.Clase != 'SERVICIOS ADMINISTRATIVOS'
        {filtro_fecha}
        GROUP BY d.NumeroDeDocumento, d.NombreCliente, d.Fecha
        ORDER BY SUM(d.IngresosUSD) DESC
        """
        
        try:
            df = pd.read_sql_query(query, self.db.get_connection())
            return df
        except Exception as e:
            st.error(f"Error al obtener datos del vendedor: {str(e)}")
            return pd.DataFrame()

    def obtener_clientes_ingresos_piso(self, fecha_inicio=None, fecha_fin=None):
        """
        Obtiene ingresos de cliente cuando el representante de venta es piso
        """
        # Construir filtros de fecha si se proporcionan
        filtro_fecha = ""
        if fecha_inicio and fecha_fin:
            filtro_fecha = f"AND d.Fecha BETWEEN '{fecha_inicio}' AND '{fecha_fin}'"
            
        query = f"""
        SELECT
            d.NombreCliente,
            d.NumeroDeDocumento,
            SUM(d.IngresosUSD) as ingresos_fact,
            d.Fecha as FechaReal
        FROM dev_Detalle_Corregida d
        WHERE d.RepresentanteDeVentas LIKE 'Piso%' 
        AND d.Clase != 'SERVICIOS ADMINISTRATIVOS'
        {filtro_fecha}
        GROUP BY d.NumeroDeDocumento, d.NombreCliente, d.Fecha
        ORDER BY SUM(d.IngresosUSD) DESC
        """
        
        try:
            df = pd.read_sql_query(query, self.db.get_connection())
            return df
        except Exception as e:
            st.error(f"Error al obtener datos de piso: {str(e)}")
            return pd.DataFrame()
        


    def obtener_categoria_ingresos_vendedor(self, vendedor, fecha_inicio=None, fecha_fin=None):
        """
        Obtiene cantidad de clase para un representante de venta individual agrupado por categorías
        """
        # Aseguramos que las fechas estén en formato string correcto
        if fecha_inicio is None:
            fecha_inicio = "1900-01-01"
        if fecha_fin is None:
            fecha_fin = datetime.today().strftime("%Y-%m-%d")

        # Convertimos vendedor a string para SQL
        if isinstance(vendedor, list):
            vendedor_str = ",".join([f"'{v}'" for v in vendedor])
        else:
            vendedor_str = f"'{vendedor}'"

        query = f"""
        SELECT 
            RepresentanteDeVentas,


            CASE 
                WHEN Clase IN ('COMPONENTES DIRECTOS:BALEROS Y RODAMIENTOS',
                                'COMPONENTES DIRECTOS:ELECTRICO',
                                'HERRAMIENTA/HERRAMENTALES:HERRAMIENTA',
                                'REFACCIONES:COMPONENTES Y ACCSESORIOS'
                                ) 
                    THEN 'COMPONENTES'
                WHEN Clase IN ('CONSUMIBLES:MANUALES:PLASMA',
                                'CONSUMIBLES:MANUALES:PLASMA SYNC'
                                ) 
                    THEN 'CONSUMIBLES MANUALES'
                WHEN Clase = 'CONSUMIBLES:MECANIZADOS:LASER' 
                    THEN 'CONSUMIBLES MECANIZADOS LASER'
                WHEN Clase = 'CONSUMIBLES:MECANIZADOS:OXICORTE' 
                    THEN 'CONSUMIBLES MECANIZADOS OXICORTE'
                WHEN Clase IN ('CONSUMIBLES:MECANIZADOS:PLASMA', 
                                'CONSUMIBLES:MECANIZADOS:PLASMA SMART', 
                                'CONSUMIBLES:MECANIZADOS:PLASMA XPR') 
                    THEN 'CONSUMIBLES MECANIZADOS PLASMA'
                WHEN Clase = 'CONSUMIBLES:MECANIZADOS:WATER'
                    THEN 'CONSUMIBLES MECANIZADOS WATER'
                WHEN Clase = 'MAQUINAS MECANIZADAS:MAQUINAS MECANIZADAS PLASMA'
                    THEN 'MAQUINAS MECANIZADAS'
                WHEN Clase IN ('CAPACITACION', 
                                'PAQUETERIAS COBRADAS AL CLIENTE', 
                                'SERVICIO TECNICO') 
                    THEN 'OTROS'
                WHEN Clase IN ('MAQUINAS MANUALES:MAQUINA MANUAL PLASMA',
                                'MAQUINAS MANUALES:MAQUINA MANUAL PLASMA SYNC')
                    THEN 'POWERMAX'
                WHEN Clase IN ('REFACCIONES:REFACCIONES LASER',
                                'REFACCIONES:REFACCIONES PLASMA',
                                'REFACCIONES:REFACCIONES PLASMA XPR',
                                'REFACCIONES:REFACCIONES PLASMA SYNC',
                                'REFACCIONES:REFACCIONES WATER',
                                'REFACCIONES:SOFTWARE') 
                    THEN 'REFACCIONES'
                WHEN Clase = 'SISTEMAS DE CORTE:SISTEMAS DE CORTE LASER'
                    THEN 'SISTEMAS DE CORTE LASER'
                WHEN Clase = 'SISTEMAS DE CORTE:SISTEMAS DE CORTE PLASMA'
                    THEN 'SISTEMAS DE CORTE PLASMA'


                ELSE 'No Categorizado'
            END AS Categoria,
            SUM(IngresosUSD) AS TotalIngresosUSD
        FROM vw_CategoriaIngresos
        WHERE FechaReal >= '{fecha_inicio}'
          AND FechaReal <= '{fecha_fin}'
          AND RepresentanteDeVentas IN ({vendedor_str})
        GROUP BY 
            RepresentanteDeVentas,


            CASE 
                WHEN Clase IN ('COMPONENTES DIRECTOS:BALEROS Y RODAMIENTOS',
                                'COMPONENTES DIRECTOS:ELECTRICO',
                                'HERRAMIENTA/HERRAMENTALES:HERRAMIENTA',
                                'REFACCIONES:COMPONENTES Y ACCSESORIOS'
                                ) 
                    THEN 'COMPONENTES'
                WHEN Clase IN ('CONSUMIBLES:MANUALES:PLASMA',
                                'CONSUMIBLES:MANUALES:PLASMA SYNC'
                                ) 
                    THEN 'CONSUMIBLES MANUALES'
                WHEN Clase = 'CONSUMIBLES:MECANIZADOS:LASER' 
                    THEN 'CONSUMIBLES MECANIZADOS LASER'
                WHEN Clase = 'CONSUMIBLES:MECANIZADOS:OXICORTE' 
                    THEN 'CONSUMIBLES MECANIZADOS OXICORTE'
                WHEN Clase IN ('CONSUMIBLES:MECANIZADOS:PLASMA', 
                                'CONSUMIBLES:MECANIZADOS:PLASMA SMART', 
                                'CONSUMIBLES:MECANIZADOS:PLASMA XPR') 
                    THEN 'CONSUMIBLES MECANIZADOS PLASMA'
                WHEN Clase = 'CONSUMIBLES:MECANIZADOS:WATER'
                    THEN 'CONSUMIBLES MECANIZADOS WATER'
                WHEN Clase = 'MAQUINAS MECANIZADAS:MAQUINAS MECANIZADAS PLASMA'
                    THEN 'MAQUINAS MECANIZADAS'
                WHEN Clase IN ('CAPACITACION', 
                                'PAQUETERIAS COBRADAS AL CLIENTE', 
                                'SERVICIO TECNICO') 
                    THEN 'OTROS'
                WHEN Clase IN ('MAQUINAS MANUALES:MAQUINA MANUAL PLASMA',
                                'MAQUINAS MANUALES:MAQUINA MANUAL PLASMA SYNC')
                    THEN 'POWERMAX'
                WHEN Clase IN ('REFACCIONES:REFACCIONES LASER',
                                'REFACCIONES:REFACCIONES PLASMA',
                                'REFACCIONES:REFACCIONES PLASMA XPR',
                                'REFACCIONES:REFACCIONES PLASMA SYNC',
                                'REFACCIONES:REFACCIONES WATER',
                                'REFACCIONES:SOFTWARE') 
                    THEN 'REFACCIONES'
                WHEN Clase = 'SISTEMAS DE CORTE:SISTEMAS DE CORTE LASER'
                    THEN 'SISTEMAS DE CORTE LASER'
                WHEN Clase = 'SISTEMAS DE CORTE:SISTEMAS DE CORTE PLASMA'
                    THEN 'SISTEMAS DE CORTE PLASMA'


                ELSE 'No Categorizado'
            END
        ORDER BY RepresentanteDeVentas, Categoria;
        """
        try:
            df = pd.read_sql_query(query, self.db.get_connection())
            return df
        except Exception as e:
            st.error(f"Error al obtener datos del vendedor: {str(e)}")
            return pd.DataFrame()

    def obtener_categoria_ingresos_piso(self, fecha_inicio=None, fecha_fin=None):
        """
        Obtiene cantidad de clase cuando el representante de venta es piso agrupado por categorías
        """
        if fecha_inicio is None:
            fecha_inicio = "1900-01-01"
        if fecha_fin is None:
            fecha_fin = datetime.today().strftime("%Y-%m-%d")

        query = f"""
        SELECT 
            RepresentanteDeVentas,


            CASE 
                WHEN Clase IN ('COMPONENTES DIRECTOS:BALEROS Y RODAMIENTOS',
                                'COMPONENTES DIRECTOS:ELECTRICO',
                                'HERRAMIENTA/HERRAMENTALES:HERRAMIENTA',
                                'REFACCIONES:COMPONENTES Y ACCSESORIOS'
                                ) 
                    THEN 'COMPONENTES'
                WHEN Clase IN ('CONSUMIBLES:MANUALES:PLASMA',
                                'CONSUMIBLES:MANUALES:PLASMA SYNC'
                                ) 
                    THEN 'CONSUMIBLES MANUALES'
                WHEN Clase = 'CONSUMIBLES:MECANIZADOS:LASER' 
                    THEN 'CONSUMIBLES MECANIZADOS LASER'
                WHEN Clase = 'CONSUMIBLES:MECANIZADOS:OXICORTE' 
                    THEN 'CONSUMIBLES MECANIZADOS OXICORTE'
                WHEN Clase IN ('CONSUMIBLES:MECANIZADOS:PLASMA', 
                                'CONSUMIBLES:MECANIZADOS:PLASMA SMART', 
                                'CONSUMIBLES:MECANIZADOS:PLASMA XPR') 
                    THEN 'CONSUMIBLES MECANIZADOS PLASMA'
                WHEN Clase = 'CONSUMIBLES:MECANIZADOS:WATER'
                    THEN 'CONSUMIBLES MECANIZADOS WATER'
                WHEN Clase = 'MAQUINAS MECANIZADAS:MAQUINAS MECANIZADAS PLASMA'
                    THEN 'MAQUINAS MECANIZADAS'
                WHEN Clase IN ('CAPACITACION', 
                                'PAQUETERIAS COBRADAS AL CLIENTE', 
                                'SERVICIO TECNICO') 
                    THEN 'OTROS'
                WHEN Clase IN ('MAQUINAS MANUALES:MAQUINA MANUAL PLASMA',
                                'MAQUINAS MANUALES:MAQUINA MANUAL PLASMA SYNC')
                    THEN 'POWERMAX'
                WHEN Clase IN ('REFACCIONES:REFACCIONES LASER',
                                'REFACCIONES:REFACCIONES PLASMA',
                                'REFACCIONES:REFACCIONES PLASMA XPR',
                                'REFACCIONES:REFACCIONES PLASMA SYNC',
                                'REFACCIONES:REFACCIONES WATER',
                                'REFACCIONES:SOFTWARE') 
                    THEN 'REFACCIONES'
                WHEN Clase = 'SISTEMAS DE CORTE:SISTEMAS DE CORTE LASER'
                    THEN 'SISTEMAS DE CORTE LASER'
                WHEN Clase = 'SISTEMAS DE CORTE:SISTEMAS DE CORTE PLASMA'
                    THEN 'SISTEMAS DE CORTE PLASMA'


                ELSE 'No Categorizado'
            END AS Categoria,
            SUM(IngresosUSD) AS TotalIngresosUSD
        FROM vw_CategoriaIngresos
        WHERE FechaReal >= '{fecha_inicio}'
          AND FechaReal <= '{fecha_fin}'
          AND RepresentanteDeVentas LIKE 'Piso%'
        GROUP BY 
            RepresentanteDeVentas,


            CASE 
                WHEN Clase IN ('COMPONENTES DIRECTOS:BALEROS Y RODAMIENTOS',
                                'COMPONENTES DIRECTOS:ELECTRICO',
                                'HERRAMIENTA/HERRAMENTALES:HERRAMIENTA',
                                'REFACCIONES:COMPONENTES Y ACCSESORIOS'
                                ) 
                    THEN 'COMPONENTES'
                WHEN Clase IN ('CONSUMIBLES:MANUALES:PLASMA',
                                'CONSUMIBLES:MANUALES:PLASMA SYNC'
                                ) 
                    THEN 'CONSUMIBLES MANUALES'
                WHEN Clase = 'CONSUMIBLES:MECANIZADOS:LASER' 
                    THEN 'CONSUMIBLES MECANIZADOS LASER'
                WHEN Clase = 'CONSUMIBLES:MECANIZADOS:OXICORTE' 
                    THEN 'CONSUMIBLES MECANIZADOS OXICORTE'
                WHEN Clase IN ('CONSUMIBLES:MECANIZADOS:PLASMA', 
                                'CONSUMIBLES:MECANIZADOS:PLASMA SMART', 
                                'CONSUMIBLES:MECANIZADOS:PLASMA XPR') 
                    THEN 'CONSUMIBLES MECANIZADOS PLASMA'
                WHEN Clase = 'CONSUMIBLES:MECANIZADOS:WATER'
                    THEN 'CONSUMIBLES MECANIZADOS WATER'
                WHEN Clase = 'MAQUINAS MECANIZADAS:MAQUINAS MECANIZADAS PLASMA'
                    THEN 'MAQUINAS MECANIZADAS'
                WHEN Clase IN ('CAPACITACION', 
                                'PAQUETERIAS COBRADAS AL CLIENTE', 
                                'SERVICIO TECNICO') 
                    THEN 'OTROS'
                WHEN Clase IN ('MAQUINAS MANUALES:MAQUINA MANUAL PLASMA',
                                'MAQUINAS MANUALES:MAQUINA MANUAL PLASMA SYNC')
                    THEN 'POWERMAX'
                WHEN Clase IN ('REFACCIONES:REFACCIONES LASER',
                                'REFACCIONES:REFACCIONES PLASMA',
                                'REFACCIONES:REFACCIONES PLASMA XPR',
                                'REFACCIONES:REFACCIONES PLASMA SYNC',
                                'REFACCIONES:REFACCIONES WATER',
                                'REFACCIONES:SOFTWARE') 
                    THEN 'REFACCIONES'
                WHEN Clase = 'SISTEMAS DE CORTE:SISTEMAS DE CORTE LASER'
                    THEN 'SISTEMAS DE CORTE LASER'
                WHEN Clase = 'SISTEMAS DE CORTE:SISTEMAS DE CORTE PLASMA'
                    THEN 'SISTEMAS DE CORTE PLASMA'


                ELSE 'No Categorizado'
            END
        ORDER BY RepresentanteDeVentas, Categoria;       
        """
        try:
            df = pd.read_sql_query(query, self.db.get_connection())
            return df
        except Exception as e:
            st.error(f"Error al obtener datos de piso: {str(e)}")
            return pd.DataFrame()