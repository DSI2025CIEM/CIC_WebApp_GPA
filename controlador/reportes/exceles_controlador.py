import streamlit as st
from vista.base_vista import BaseVista
from vista.exceles_vista import ExcelesVista
from modelo.exceles_modelo import ExcelesModelo
import smtplib
from email.message import EmailMessage
import os

class ExcelesControlador(BaseVista):
    def __init__(self):
        self.excel_vista = ExcelesVista()
        self.excel_modelo = ExcelesModelo()
        
    def ejecutar_vista_exceles(self):
        self.mostrar_titulo("📊 Generador de Reportes")

        st.markdown("---")

        # Mostrar información sobre períodos existentes
        with st.expander("📅 Ver períodos ya cargados en la base de datos"):
            try:
                meses_existentes = self.excel_modelo.obtener_meses_años_existentes()
                if not meses_existentes.empty:
                    meses_display = meses_existentes.copy()
                    
                    if 'Mes' in meses_display.columns:
                        meses_display['Mes_Nombre'] = meses_display['Mes'].map({
                            1: 'Enero', 2: 'Febrero', 3: 'Marzo', 4: 'Abril',
                            5: 'Mayo', 6: 'Junio', 7: 'Julio', 8: 'Agosto',
                            9: 'Septiembre', 10: 'Octubre', 11: 'Noviembre', 12: 'Diciembre'
                        })
                        
                        st.dataframe(
                            meses_display[['Mes_Nombre', 'Año']],
                            column_config={
                                'Mes_Nombre': 'Mes',
                                'Año': 'Año'
                            },
                            hide_index=True,
                            use_container_width=True
                        )
                    else:
                        st.error("Error: No se pudo obtener la información de meses")
                else:
                    st.info("No hay datos cargados en la base de datos.")
            except Exception as e:
                st.error(f"Error al obtener períodos existentes: {e}")

        # --- DETALLES ---
        st.markdown("### 📂 Inserte archivo Excel de Detalles")        
        
        # Campo para arrastrar archivo excel
        self.excel_vista.arrastrar_archivo_excel(
            uploader_key="uploader_detalles",
            df_key="df_detalles"
        )

        # Campo para arrastrar PDF
        st.markdown("### 📎 Adjuntar archivo PDF")
        archivo_pdf = self.excel_vista.arrastrar_archivo_pdf()

        col1, col2, col3 = st.columns(3)
        with col2:
            if "df_detalles" in st.session_state:
                if st.button("⬆️ Guardar en Base de Datos y Notificar", use_container_width=True):
                    df = st.session_state["df_detalles"]

                    try:
                        with st.spinner("Validando y procesando datos..."):
                            # Inserta los datos del Excel
                            self.excel_modelo.insertar_detalles(df)

                            # ---- Envío de correos ----
                            st.info("📧 Enviando notificación a usuarios...")

                            correos_validos = self.excel_modelo.obtener_correos_validos()

                            if correos_validos.empty:
                                st.warning("⚠️ No se encontraron correos válidos en la base de datos.")
                                return

                            # Configurar remitente
                            remitente = "cic.gpa.correos@gmail.com"   # <-- Cambiar por el tuyo
                            contraseña_app = "sfbp ksgf bvma nbpd"               # <-- Contraseña de aplicación

                            # Crear carpeta destino
                            carpeta_destino = r"C:\FirmaVentas"
                            os.makedirs(carpeta_destino, exist_ok=True)

                            adjunto = None
                            nombre_pdf = None
                            if archivo_pdf is not None:
                                nombre_pdf = archivo_pdf.name
                                ruta_pdf = os.path.join(carpeta_destino, nombre_pdf)
                                with open(ruta_pdf, "wb") as f:
                                    f.write(archivo_pdf.getbuffer())
                                adjunto = archivo_pdf.getvalue()

                            # Preparar correo base
                            asunto = "CIC Ventas Actualizadas"
                            mensaje = "Estimado usuario,\n\nSe ha cargado un nuevo mes de reportes de las ventas de los vendedores.\n\nSaludos."

                            enviados = 0
                            with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
                                smtp.starttls()
                                smtp.login(remitente, contraseña_app) 

                                for correo in correos_validos["Correo"].dropna():
                                    if "@" not in correo:
                                        continue

                                    email = EmailMessage()
                                    email["From"] = remitente
                                    email["To"] = correo
                                    email["Subject"] = asunto
                                    email.set_content(mensaje)

                                    if adjunto:
                                        email.add_attachment(
                                            adjunto,
                                            maintype="application",
                                            subtype="pdf",
                                            filename=nombre_pdf
                                        )

                                    smtp.send_message(email)
                                    enviados += 1

                            st.success(f"✅ Datos registrados y correos enviados a {enviados} destinatarios.")
                            if archivo_pdf:
                                st.info(f"📄 PDF guardado en {carpeta_destino}")

                    except Exception as e:
                        st.error(f"❌ Error en el proceso: {e}")
                        import traceback
                        st.error(traceback.format_exc())
