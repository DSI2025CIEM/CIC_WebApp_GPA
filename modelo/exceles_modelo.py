import pandas as pd
import requests
import streamlit as st
from .db_connection import DatabaseConnection

BANXICO_TOKEN = "6d5410d542b929c42e175adf1f71e0a492168fd467d3e577fa9f68b9ce53a7c8"
SERIE = "SF43718"  # Tipo de cambio FIX (Banxico)

def obtener_tipo_cambio(fecha: str, cache: dict) -> float:
    """
    Consulta el tipo de cambio FIX de Banxico para una fecha dada (YYYY-MM-DD).
    Usa un diccionario cache para no repetir consultas.
    """
    if fecha in cache:
        return cache[fecha]

    url = f"https://www.banxico.org.mx/SieAPIRest/service/v1/series/{SERIE}/datos/{fecha}/{fecha}?token={BANXICO_TOKEN}"
    try:
        resp = requests.get(url).json()
        valor = float(resp["bmx"]["series"][0]["datos"][0]["dato"])
        cache[fecha] = valor
        return valor
    except Exception as e:
        print(f"Error obteniendo tipo de cambio para {fecha}: {e}")
        cache[fecha] = None
        return None

class ExcelesModelo:
    def __init__(self):
        self.db = DatabaseConnection()
        
        # Mapeo de columnas Excel a columnas de base de datos
        self.mapeo_columnas = {
            "Cliente/Trabajo: Nombre (agrupado)": "NombreCliente",
            "Clase: Nombre (agrupado)": "Clase",
            "Descripción": "Descripcion",
            "Artículo": "Articulo",
            "Tipo": "Tipo",
            "Número de documento": "NumeroDeDocumento",
            "Fecha": "Fecha",
            "Cant. vendida": "CantidadVendida",
            "Precio de venta": "PrecioDeVenta",
            "Ingresos": "Ingresos",
            "Números de serie": "NumerosDeSerie",
            "Representante de ventas principal: Nombre": "RepresentanteDeVentas",
            "Cliente/proyecto: ID_Cliente_FM": "Id_Cliente_FM",
            "Cliente/proyecto: RFC": "Cliente_RFC",
            "Moneda: Símbolo de moneda": "Moneda",
            "Importe (moneda extranjera)": "Importe",
            "Tipo de cambio": "TipoDeCambio",
            "Precio unitario de cambio": "PrecioUnitario",
            "Representante de ventas principal: ID_Vendedor_FM": "Id_Vendedor_FM",
            "Estado de la transacción: Descripción": "EstadoTransaccion"
        }

    def mapear_columnas(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Mapea las columnas del Excel a los nombres de columnas de la base de datos
        """
        try:
            # Crear copia del DataFrame
            df_mapeado = df.copy()
            
            # Renombrar columnas según el mapeo
            df_mapeado.rename(columns=self.mapeo_columnas, inplace=True)
            
            # Verificar qué columnas del mapeo están presentes
            columnas_encontradas = [col_bd for col_excel, col_bd in self.mapeo_columnas.items() 
                                   if col_excel in df.columns]
            
            columnas_faltantes = [col_bd for col_excel, col_bd in self.mapeo_columnas.items() 
                                 if col_excel not in df.columns]
            
            if columnas_faltantes:
                st.info(f"ℹ️ Columnas no encontradas en el Excel: {', '.join(columnas_faltantes)}")
            
            if columnas_encontradas:
                st.success(f"✅ Columnas mapeadas correctamente: {len(columnas_encontradas)}")
            
            return df_mapeado
            
        except Exception as e:
            st.error(f"Error al mapear columnas: {e}")
            return df

    def obtener_meses_años_existentes(self):
        """Obtiene los meses y años que ya existen en la base de datos"""
        query = """
        SELECT DISTINCT 
            YEAR(Fecha) AS Año, 
            MONTH(Fecha) AS Mes
        FROM dev_Detalle_Corregida
        WHERE Fecha IS NOT NULL
        ORDER BY Año DESC, Mes DESC
        """
        try:
            conn = self.db.get_connection()
            df_existentes = pd.read_sql_query(query, conn)
            conn.close()
            
            # Verificar que el DataFrame tenga las columnas esperadas
            if df_existentes.empty:
                return pd.DataFrame(columns=['Año', 'Mes'])
            
            # Asegurar que las columnas sean del tipo correcto
            df_existentes['Año'] = df_existentes['Año'].astype(int)
            df_existentes['Mes'] = df_existentes['Mes'].astype(int)
            
            return df_existentes
            
        except Exception as e:
            st.error(f"Error al consultar fechas existentes: {e}")
            return pd.DataFrame(columns=['Año', 'Mes'])

    def validar_fechas_duplicadas(self, df_excel):
        """
        Valida si las fechas del Excel ya existen en la base de datos (por mes y año)
        """
        try:
            # Verificar que el DataFrame no esté vacío
            if df_excel.empty:
                st.error("El archivo Excel está vacío")
                return True, pd.DataFrame(), pd.DataFrame()
            
            # Verificar que existe la columna Fecha
            if 'Fecha' not in df_excel.columns:
                st.error("El archivo Excel no contiene la columna 'Fecha'")
                return True, pd.DataFrame(), pd.DataFrame()
            
            # Crear copia para no modificar el original
            df_trabajo = df_excel.copy()
            
            # Convertir fechas del Excel
            df_trabajo['Fecha'] = pd.to_datetime(df_trabajo['Fecha'], errors='coerce')
            
            # Verificar si hay fechas válidas después de la conversión
            fechas_invalidas = df_trabajo['Fecha'].isnull().sum()
            if fechas_invalidas > 0:
                st.warning(f"Se encontraron {fechas_invalidas} fechas inválidas que serán ignoradas")
            
            # Filtrar solo fechas válidas
            df_trabajo = df_trabajo[df_trabajo['Fecha'].notna()]
            
            if df_trabajo.empty:
                st.error("No se encontraron fechas válidas en el archivo")
                return True, pd.DataFrame(), pd.DataFrame()
            
            # Extraer mes y año del Excel
            df_trabajo['Año'] = df_trabajo['Fecha'].dt.year
            df_trabajo['Mes'] = df_trabajo['Fecha'].dt.month
            
            # Obtener meses y años únicos del Excel
            meses_años_excel = df_trabajo[['Año', 'Mes']].drop_duplicates()
            meses_años_excel['Año'] = meses_años_excel['Año'].astype(int)
            meses_años_excel['Mes'] = meses_años_excel['Mes'].astype(int)
            
            # Obtener meses y años existentes en la BD
            meses_años_existentes = self.obtener_meses_años_existentes()
            
            if meses_años_existentes.empty:
                return False, pd.DataFrame(), meses_años_excel
            
            # Encontrar duplicados
            duplicados = pd.merge(
                meses_años_excel, 
                meses_años_existentes, 
                on=['Año', 'Mes'], 
                how='inner'
            )
            
            hay_duplicados = not duplicados.empty
            
            return hay_duplicados, duplicados, meses_años_excel
            
        except Exception as e:
            st.error(f"Error al validar fechas duplicadas: {e}")
            import traceback
            st.error(f"Detalle del error: {traceback.format_exc()}")
            return True, pd.DataFrame(), pd.DataFrame()

    def insertar_detalles(self, df: pd.DataFrame):
        """Inserta los valores del DataFrame en la tabla dev_Detalle_Corregida"""
        
        try:
            # Verificaciones iniciales
            if df.empty:
                st.error("❌ El archivo está vacío")
                return
            
            # PASO 1: Mapear columnas del Excel a nombres de BD
            st.info("🔄 Mapeando columnas del Excel...")
            df_mapeado = self.mapear_columnas(df)
            
            # Verificar columnas requeridas después del mapeo
            columnas_requeridas = ['Fecha', 'NombreCliente', 'RepresentanteDeVentas']
            columnas_faltantes = [col for col in columnas_requeridas if col not in df_mapeado.columns]
            if columnas_faltantes:
                st.error(f"❌ Faltan columnas requeridas: {', '.join(columnas_faltantes)}")
                return
            
            st.info("🔍 Iniciando validación de fechas...")
            
            # SEGUNDA VALIDACIÓN: Verificar duplicados
            hay_duplicados, duplicados, meses_años_excel = self.validar_fechas_duplicadas(df_mapeado)
            
            if hay_duplicados:
                st.error("❌ **No se puede procesar el archivo**")
                st.error("**Motivo:** Ya existen datos en la base de datos para los siguientes meses y años:")
                
                if not duplicados.empty:
                    # Mostrar tabla de duplicados
                    duplicados_display = duplicados.copy()
                    duplicados_display['Mes_Nombre'] = duplicados_display['Mes'].map({
                        1: 'Enero', 2: 'Febrero', 3: 'Marzo', 4: 'Abril',
                        5: 'Mayo', 6: 'Junio', 7: 'Julio', 8: 'Agosto',
                        9: 'Septiembre', 10: 'Octubre', 11: 'Noviembre', 12: 'Diciembre'
                    })
                    
                    # Ordenar antes de seleccionar las columnas para mostrar
                    duplicados_ordenados = duplicados_display.sort_values(['Año', 'Mes'])
                    st.dataframe(
                        duplicados_ordenados[['Mes_Nombre', 'Año']],
                        column_config={
                            'Mes_Nombre': 'Mes',
                            'Año': 'Año'
                        },
                        hide_index=True
                    )
                
                st.info("💡 **Solución:** Para cargar estos datos, primero debe eliminar los registros existentes para estos meses y años, o utilizar un archivo que contenga únicamente meses/años nuevos.")
                return  # Salir sin insertar
            
            # Si no hay duplicados, continuar con el proceso normal
            st.success("✅ **Validación exitosa:** No se detectaron fechas duplicadas. Procediendo con la carga...")
            
            # Mostrar información de los meses que se van a cargar
            if not meses_años_excel.empty:
                meses_años_display = meses_años_excel.copy()
                meses_años_display['Mes_Nombre'] = meses_años_display['Mes'].map({
                    1: 'Enero', 2: 'Febrero', 3: 'Marzo', 4: 'Abril',
                    5: 'Mayo', 6: 'Junio', 7: 'Julio', 8: 'Agosto',
                    9: 'Septiembre', 10: 'Octubre', 11: 'Noviembre', 12: 'Diciembre'
                })
                
                st.info("📅 **Períodos que se cargarán:**")
                # Ordenar por Año y Mes (columna original), luego mostrar solo Mes_Nombre y Año
                meses_ordenados = meses_años_display.sort_values(['Año', 'Mes'])
                st.dataframe(
                    meses_ordenados[['Mes_Nombre', 'Año']],
                    column_config={
                        'Mes_Nombre': 'Mes',
                        'Año': 'Año'
                    },
                    hide_index=True
                )
            
            # Crear copia del DataFrame para trabajar (ya mapeado)
            df_trabajo = df_mapeado.copy()
            
            st.info("🔧 Procesando columnas numéricas...")
            
            # Convertir columnas numéricas (con manejo de errores mejorado)
            columnas_numericas = {
                "CantidadVendida": 0,
                "PrecioDeVenta": 0,
                "Ingresos": 0,
                "Importe": 0,
                "Id_Cliente_FM": 0,
                "TipoDeCambio": 1,
                "PrecioUnitario": 0,
                "Id_Vendedor_FM": 0
            }
            
            for columna, valor_defecto in columnas_numericas.items():
                if columna in df_trabajo.columns:
                    df_trabajo[columna] = pd.to_numeric(df_trabajo[columna], errors="coerce").fillna(valor_defecto)
                else:
                    df_trabajo[columna] = valor_defecto
            
            st.info("📅 Procesando fechas...")
            # Procesar fechas
            df_trabajo["Fecha"] = pd.to_datetime(df_trabajo["Fecha"], errors='coerce')
            df_trabajo = df_trabajo[df_trabajo["Fecha"].notna()]  # Filtrar fechas válidas
            df_trabajo["Fecha"] = df_trabajo["Fecha"].dt.strftime("%Y-%m-%d")
            
            # Inicializar columnas de tipo de cambio USD
            df_trabajo["TipoDeCambioUSD"] = None
            df_trabajo["IngresosUSD"] = None

            cache_tc = {}  # cache de tipos de cambio por fecha
            total_rows = len(df_trabajo)
            
            if total_rows == 0:
                st.error("❌ No hay registros válidos para procesar")
                return

            st.info(f"💱 Procesando tipos de cambio para {total_rows:,} registros...")
            
            # Mostrar progreso
            progress_bar = st.progress(0)
            progress_text = st.empty()
            
            for i, row in df_trabajo.iterrows():
                # Actualizar barra de progreso cada 100 registros para mejor rendimiento
                if i % 100 == 0 or i == total_rows - 1:
                    progress = (i + 1) / total_rows
                    progress_bar.progress(progress)
                    progress_text.text(f"Procesando tipos de cambio... {i+1:,}/{total_rows:,}")
                
                if pd.isna(row.get("Moneda")):
                    continue
                    
                if str(row["Moneda"]).upper() == "MXN":
                    # Buscar FIX de Banxico
                    tc = obtener_tipo_cambio(row["Fecha"], cache_tc)
                    if tc:
                        df_trabajo.at[i, "TipoDeCambioUSD"] = tc
                        if pd.notna(row["Ingresos"]) and row["Ingresos"] != 0:
                            df_trabajo.at[i, "IngresosUSD"] = row["Ingresos"] / tc
                elif str(row["Moneda"]).upper() == "USD":
                    # Usar el Importe directamente como IngresosUSD
                    df_trabajo.at[i, "IngresosUSD"] = row.get("Importe", 0)

            progress_bar.empty()
            progress_text.empty()
            st.success("✅ Tipos de cambio procesados correctamente")

            st.info("💾 Insertando registros en la base de datos...")

            # Insertar en base de datos
            conn = self.db.get_connection()
            cursor = conn.cursor()

            # Mostrar progreso de inserción
            progress_bar_insert = st.progress(0)
            progress_text_insert = st.empty()
            registros_insertados = 0

            for idx, row in df_trabajo.iterrows():
                try:
                    # Actualizar barra de progreso cada 50 registros
                    if idx % 50 == 0 or idx == len(df_trabajo) - 1:
                        progress = (idx + 1) / total_rows
                        progress_bar_insert.progress(progress)
                        progress_text_insert.text(f"Insertando registros... {idx+1:,}/{total_rows:,}")
                    
                    # Convertir NaN a None
                    row_clean = row.where(pd.notnull(row), None)

                    cursor.execute("""
                        INSERT INTO dev_Detalle_Corregida (
                            NombreCliente, Clase, Descripcion, Articulo, Tipo,
                            NumeroDeDocumento, Fecha, CantidadVendida,
                            PrecioDeVenta, Ingresos, NumerosDeSerie, RepresentanteDeVentas,
                            Id_Cliente_FM, Cliente_RFC, Moneda, Importe, TipoDeCambio, PrecioUnitario,
                            Id_Vendedor_FM, TipoDeCambioUSD, IngresosUSD, EstadoTransaccion
                        )
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        row_clean.get("NombreCliente"),
                        row_clean.get("Clase"),
                        row_clean.get("Descripcion"),
                        row_clean.get("Articulo"),
                        row_clean.get("Tipo"),
                        row_clean.get("NumeroDeDocumento"),
                        row_clean.get("Fecha"),
                        float(row_clean["CantidadVendida"]) if row_clean["CantidadVendida"] is not None else None,
                        float(row_clean["PrecioDeVenta"]) if row_clean["PrecioDeVenta"] is not None else None,
                        float(row_clean["Ingresos"]) if row_clean["Ingresos"] is not None else None,
                        row_clean.get("NumerosDeSerie"),
                        row_clean.get("RepresentanteDeVentas"),
                        float(row_clean["Id_Cliente_FM"]) if row_clean["Id_Cliente_FM"] is not None else None,
                        row_clean.get("Cliente_RFC"),
                        row_clean.get("Moneda"),
                        float(row_clean["Importe"]) if row_clean["Importe"] is not None else None,
                        float(row_clean["TipoDeCambio"]) if row_clean["TipoDeCambio"] is not None else None,
                        float(row_clean["PrecioUnitario"]) if row_clean["PrecioUnitario"] is not None else None,
                        float(row_clean["Id_Vendedor_FM"]) if row_clean["Id_Vendedor_FM"] is not None else None,
                        float(row_clean["TipoDeCambioUSD"]) if row_clean["TipoDeCambioUSD"] is not None else None,
                        float(row_clean["IngresosUSD"]) if row_clean["IngresosUSD"] is not None else None,
                        row_clean.get("EstadoTransaccion")
                    ))
                    registros_insertados += 1
                    
                except Exception as e:
                    st.warning(f"Error al insertar registro {idx}: {e}")
                    continue

            progress_bar_insert.empty()
            progress_text_insert.empty()

            conn.commit()
            conn.close()
            
            st.success(f"✅ **¡Proceso completado exitosamente!**")
            st.success(f"📊 **Registros insertados:** {registros_insertados:,} de {total_rows:,}")
            
            if registros_insertados < total_rows:
                st.warning(f"⚠️ Se omitieron {total_rows - registros_insertados:,} registros debido a errores")

        except Exception as e:
            st.error(f"❌ Error general en el proceso: {e}")
            import traceback
            st.error(f"Detalle del error: {traceback.format_exc()}")

    def obtener_correos_validos(self):
        """Obtiene los correos válidos de usuarios activos"""
        query = """
        SELECT Correo FROM dbo.UsuariosCIC WHERE Correo IS NOT NULL AND Status = 1
        """
        try:
            conn = self.db.get_connection()
            df_existentes = pd.read_sql_query(query, conn)
            conn.close()
            return df_existentes
        except Exception as e:
            st.error(f"Error al obtener correos válidos: {e}")
            return pd.DataFrame()