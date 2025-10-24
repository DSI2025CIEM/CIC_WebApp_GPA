# vista/componentes/logotipos.py
import streamlit as st
import os
from typing import Optional

class LogosApp:
    # Definir como constante de clase
    LOGOTIPO_PRINCIPAL: str = "vista/images/logo_GPA.png"

    def __init__(self):
        pass

    def logotipo_principal(
            self,
            image: Optional[str] = None, 
            use_container_width: bool = True, 
            output_format: str = "PNG"
        ):
        """
        Muestra el logotipo principal en el sidebar
        
        Args:
            image: Ruta de la imagen (si es None, usa la por defecto)
            use_container_width: Si debe usar el ancho completo del contenedor
            output_format: Formato de salida de la imagen
        
        Returns:
            El componente de imagen de Streamlit
        """
        # Usar imagen por defecto si no se proporciona una
        if image is None:
            image = self.LOGOTIPO_PRINCIPAL
        
        # Verificar si el archivo existe
        if not os.path.exists(image):
            st.sidebar.error(f"⚠️ Logo no encontrado: {image}")
            return None
        
        return st.sidebar.image(
            image=image,  
            use_container_width=use_container_width,
            output_format=output_format  
        )
