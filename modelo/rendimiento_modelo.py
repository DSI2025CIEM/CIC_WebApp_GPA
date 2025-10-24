# modelo/rendimiento_modelo.py
import pandas as pd
import streamlit as st
from datetime import datetime
from .db_connection import DatabaseConnection


class RendimientoModelo:
    def __init__(self):
        self.db = DatabaseConnection()

    def obtener_venta_mensual_metrica(self, vendedor, mes, año):
        """
        Obtiene el total de ventas mensuales para un vendedor específico
        
        Args:
            vendedor (str): Nombre del vendedor
            mes (int): Número del mes (1-12)
            año (int): Año
        
        Returns:
            float: Total de ventas mensuales
        """
        try:
            conn = self.db.get_connection()
            
            query = """
            SELECT
                SUM(d.IngresosUSD) as Total_Venta_Mensual
            FROM dev_Detalle_Corregida d
            WHERE d.RepresentanteDeVentas = ?
            AND d.Clase != 'SERVICIOS ADMINISTRATIVOS'
            AND MONTH(d.Fecha) = ?
            AND YEAR(d.Fecha) = ?
            """
            
            df = pd.read_sql(query, conn, params=[vendedor, mes, año])
            conn.close()
            
            total_venta = df.iloc[0]['Total_Venta_Mensual'] if not df.empty else 0.0
            return float(total_venta) if total_venta is not None else 0.0
            
        except Exception as e:
            st.error(f"Error al obtener venta mensual: {e}")
            return 0.0

    def obtener_meta_mensual_metrica(self, vendedor, mes, año):
        """
        Obtiene la meta mensual para un vendedor específico
        
        Args:
            vendedor (str): Nombre del vendedor
            mes (str): Nombre del mes (ej: 'Julio')
            año (int): Año
        
        Returns:
            float: Valor de la meta mensual
        """
        try:
            conn = self.db.get_connection()
            
            query = """
            SELECT ValorMeta 
            FROM Metas
            WHERE NombreVendedor = ?
            AND MesMeta = ? 
            AND YEAR(FechaRegistro) = ?
            """
            
            df = pd.read_sql(query, conn, params=[vendedor, mes, año])
            conn.close()
            
            valor_meta = df.iloc[0]['ValorMeta'] if not df.empty else 0.0
            return float(valor_meta) if valor_meta is not None else 0.0
            
        except Exception as e:
            st.error(f"Error al obtener meta mensual: {e}")
            return 0.0
    
    def obtener_metricas_rendimiento(self, vendedores, fecha_inicio, fecha_fin):
        """
        Calcula las métricas de rendimiento para los vendedores seleccionados
        
        Estructura de retorno:
        NombreVendedor|Total_Venta_Mensual|ValorMeta|Diferencia|Diferencia2|Rendimiento
        
        Fórmulas:
        - Diferencia = Total_Venta_Mensual - ValorMeta
        - Diferencia2 = Total_Venta_Mensual / ValorMeta
        - Rendimiento = -1 - (-Diferencia2)
        """
        
        # Diccionario para mapear números de mes a nombres
        meses_dict = {
            1: 'Enero', 2: 'Febrero', 3: 'Marzo', 4: 'Abril',
            5: 'Mayo', 6: 'Junio', 7: 'Julio', 8: 'Agosto',
            9: 'Septiembre', 10: 'Octubre', 11: 'Noviembre', 12: 'Diciembre'
        }
        
        # Extraer mes y año de las fechas
        mes_num = fecha_inicio.month
        año = fecha_inicio.year
        mes_texto = meses_dict.get(mes_num, 'Enero')
        
        # Lista para almacenar las métricas de cada vendedor
        metricas_lista = []
        
        for vendedor in vendedores:
            # Obtener venta mensual
            venta_mensual = self.obtener_venta_mensual_metrica(vendedor, mes_num, año)
            
            # Obtener meta mensual
            meta_mensual = self.obtener_meta_mensual_metrica(vendedor, mes_texto, año)
            
            # Calcular métricas
            diferencia = venta_mensual - meta_mensual
            
            # Evitar división por cero
            if meta_mensual > 0:
                diferencia2 = venta_mensual / meta_mensual
            else:
                diferencia2 = 0
            
            # Fórmula: Rendimiento = -1 - (-Diferencia2)
            # Esto se simplifica a: Rendimiento = -1 + Diferencia2 = Diferencia2 - 1
            # Pero siguiendo tu fórmula exacta:
            rendimiento = -1 - (-diferencia2)  # = -1 + diferencia2 = diferencia2 - 1
            
            # Agregar a la lista
            metricas_lista.append({
                'NombreVendedor': vendedor,
                'Total_Venta_Mensual': venta_mensual,
                'ValorMeta': meta_mensual,
                'Diferencia': diferencia,
                # 'Diferencia2': diferencia2,
                'Rendimiento': rendimiento
            })
        
        # Crear DataFrame
        df_metricas = pd.DataFrame(metricas_lista)
        
        # Ordenar por rendimiento descendente
        df_metricas = df_metricas.sort_values('Rendimiento', ascending=False).reset_index(drop=True)
        
        return df_metricas
    




    def obtener_venta_rango_metrica(self, vendedor, fecha_inicio, fecha_fin):
        """
        Obtiene el total de ventas en un rango para un vendedor específico
        """
        try:
            conn = self.db.get_connection()
            
            query = """
            SELECT
                SUM(d.IngresosUSD) as Total_Venta_Rango
            FROM dev_Detalle_Corregida d
            WHERE d.RepresentanteDeVentas = ?
            AND d.Clase != 'SERVICIOS ADMINISTRATIVOS'
            AND d.Fecha >= ?
            AND d.Fecha <= ?
            """
            
            df = pd.read_sql(query, conn, params=[vendedor, fecha_inicio, fecha_fin])
            conn.close()
            
            total_venta = df.iloc[0]['Total_Venta_Rango'] if not df.empty else 0.0
            return float(total_venta) if total_venta is not None else 0.0
            
        except Exception as e:
            st.error(f"Error al obtener venta rango: {e}")
            return 0.0

    def obtener_meta_rango_metrica(self, vendedor, fecha_inicio, fecha_fin):
        """
        Obtiene la meta rango para un vendedor específico en un rango de fechas
        Suma todas las metas del vendedor cuyos meses caen dentro del rango de fechas
        
        Args:
            vendedor (str): Nombre del vendedor
            fecha_inicio (date): Fecha de inicio del rango
            fecha_fin (date): Fecha de fin del rango
        
        Returns:
            float: Suma total de metas cuyos meses están dentro del rango
        """
        try:
            conn = self.db.get_connection()
            
            # Diccionario para mapear nombres de meses a números
            meses_dict = {
                'Enero': 1, 'Febrero': 2, 'Marzo': 3, 'Abril': 4,
                'Mayo': 5, 'Junio': 6, 'Julio': 7, 'Agosto': 8,
                'Septiembre': 9, 'Octubre': 10, 'Noviembre': 11, 'Diciembre': 12
            }
            
            # Obtener mes y año del rango de fechas
            mes_inicio = fecha_inicio.month
            mes_fin = fecha_fin.month
            año_inicio = fecha_inicio.year
            año_fin = fecha_fin.year
            
            # Consulta para obtener metas dentro del rango
            query = """
            SELECT 
                m.NombreVendedor,
                m.ValorMeta,
                m.MesMeta,
                YEAR(m.FechaRegistro) as AñoRegistro
            FROM Metas m
            WHERE m.NombreVendedor = ?
            ORDER BY m.MesMeta
            """
            
            df_metas = pd.read_sql(query, conn, params=[vendedor])
            conn.close()
            
            suma_meta = 0.0
            registros_incluidos = []
            
            if not df_metas.empty:
                for _, fila in df_metas.iterrows():
                    mes_nombre = fila['MesMeta']
                    mes_numero = meses_dict.get(mes_nombre, 0)
                    
                    # Determinar el año de la meta (usar el año del FechaRegistro)
                    año_meta = fila['AñoRegistro']
                    
                    # Verificar si este mes está dentro del rango de fechas
                    fecha_meta = datetime(año_meta, mes_numero, 1).date() if mes_numero > 0 else None
                    
                    if fecha_meta and fecha_inicio <= fecha_meta <= fecha_fin:
                        suma_meta += float(fila['ValorMeta']) if fila['ValorMeta'] else 0.0
                        registros_incluidos.append({
                            'mes': mes_nombre,
                            'valor': fila['ValorMeta'],
                            'fecha_meta': fecha_meta
                        })
            
            # print(f"\n=== RESULTADO: Vendedor {vendedor} ===")
            # print(f"Rango buscado: {fecha_inicio} a {fecha_fin}")
            # print(f"Suma de metas: ${suma_meta}")
            # print(f"Registros incluidos: {len(registros_incluidos)}")
            if registros_incluidos:
                print("Meses incluidos:")
                for reg in registros_incluidos:
                    print(f"  - {reg['mes']}: ${reg['valor']}")
            
            return float(suma_meta) if suma_meta is not None else 0.0
            
        except Exception as e:
            # print(f"\n=== EXCEPCIÓN EN obtener_meta_rango_metrica ===")
            # print(f"Vendedor: {vendedor}")
            # print(f"Fecha inicio: {fecha_inicio}")
            # print(f"Fecha fin: {fecha_fin}")
            # print(f"Error: {e}")
            import traceback
            traceback.print_exc()
            st.error(f"Error al obtener total meta rango: {e}")
            return 0.0


    def obtener_metricas_rendimiento_rango(self, vendedores, fecha_inicio, fecha_fin):
        """
        Calcula las métricas de rendimiento para los vendedores seleccionados en un rango de fechas
        
        Estructura de retorno:
        NombreVendedor|Total_Venta_Rango|ValorMeta|Diferencia|Rendimiento
        
        Fórmulas:
        - Diferencia = Total_Venta_Rango - ValorMeta
        - Diferencia2 = Total_Venta_Rango / ValorMeta
        - Rendimiento = Diferencia2 - 1
        """
        
        # Lista para almacenar las métricas de cada vendedor
        metricas_lista = []
        
        # print(f"\n{'='*60}")
        # print(f"CALCULANDO MÉTRICAS PARA RANGO: {fecha_inicio} a {fecha_fin}")
        # print(f"{'='*60}")
        
        for vendedor in vendedores:
            # Obtener venta en el rango de fechas
            venta_rango = self.obtener_venta_rango_metrica(vendedor, fecha_inicio, fecha_fin)
            
            # Obtener meta en el rango de fechas
            meta_rango = self.obtener_meta_rango_metrica(vendedor, fecha_inicio, fecha_fin)
            
            # Calcular métricas
            diferencia = venta_rango - meta_rango
            
            # Evitar división por cero
            if meta_rango > 0:
                diferencia2 = venta_rango / meta_rango
            else:
                diferencia2 = 0
            
            # Rendimiento = Diferencia2 - 1
            rendimiento = diferencia2 - 1
            
            # print(f"\nVendedor: {vendedor}")
            # print(f"  Venta rango: ${venta_rango:,.2f}")
            # print(f"  Meta rango: ${meta_rango:,.2f}")
            # print(f"  Diferencia: ${diferencia:,.2f}")
            # print(f"  Rendimiento: {rendimiento*100:.1f}%")
            
            # Agregar a la lista
            metricas_lista.append({
                'NombreVendedor': vendedor,
                'Total_venta_rango': venta_rango,
                'ValorMeta': meta_rango,
                'Diferencia': diferencia,
                'Rendimiento': rendimiento
            })
        
        # Crear DataFrame
        df_metricas_rango = pd.DataFrame(metricas_lista)
        
        # Ordenar por rendimiento descendente
        df_metricas_rango = df_metricas_rango.sort_values('Rendimiento', ascending=False).reset_index(drop=True)
        
        return df_metricas_rango