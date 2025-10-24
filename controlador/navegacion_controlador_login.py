#controlador/navegacion_controlador_login.py
import streamlit as st
from controlador.cuadrantesGartner.vendedores_controlador import VendedoresControlador
from controlador.cuadrantesGartner.visitas_movilidad_controlador import VisitaMovilidadControlador
from controlador.cuadrantesGartner.visitas_general_movilidad_controlador import VisitaGeneralMovilidadControlador
from controlador.cuadrantesGartner.visitas_ventas_controlador import VisitaVentasControlador
from controlador.cuadrantesGartner.tareas_actividades_controlador import TareaActividadControlador
from controlador.cuadrantesGartner.actividades_movilidad_controlador import ActividadMovilidadControlador
from controlador.cuadrantesGartner.tiempos_visitas_controlador import TiemposVisitasControlador
from controlador.cuadrantesGartner.tiempos_visitas_promedio_controlador import TiemposPromedioVisitasControlador
from controlador.perfilesGraficas.ventas_mensuales_controlador import VentasMensualesControlador
from controlador.perfilesGraficas.status_cliente_controlador import StatusClienteControlador
from controlador.perfilesGraficas.nuevos_activos_controlador import NuevosActivosControlador
from vista.login.login_vista import LoginVista
from vista.componentes.botones import BotonesApp
from vista.componentes.logotipos import LogosApp
from controlador.reportes.exceles_controlador import ExcelesControlador
from controlador.ventasReales.clientes_ingresos_controlador import ClientesIngresosControlador
from controlador.ventasReales.clases_ingresos_controlador import ClasesIngresosControlador
from controlador.ventasReales.clases_cantidad_controlador import ClasesCantidadControlador
from controlador.ventasReales.categoria_ingresos_controlador import CategoriaIngresosControlador
from controlador.reportes.metas_controlador import MetasControlador
from controlador.rendimiento.rendimiento_controlador import RendimientoControlador
from controlador.reportes.kilometraje_controlador import KilometrajeControlador
from controlador.cuadrantesGartner.ventas_gps_controlador import VentasGpsControlador
# from controlador.cuadrantesGartner.ventas_reales_gps_controlador import VentasRealesGpsControlador

class NavegacionControladorLogin:
    def __init__(self):
        self.botonVendedor = BotonesApp()
        self.logotipos = LogosApp()
        self.reportes_excel = ExcelesControlador()
        self.reportes_metas = MetasControlador()
        self.rendimiento = RendimientoControlador()
        self.kilometraje = KilometrajeControlador()

        self.comportamientos_dic = {
            "Ventas vs GPS": VentasGpsControlador(),
            "Ventas vs Movilidad": VendedoresControlador(),
            "Visitas vs Ventas": VisitaVentasControlador(),
            "Visitas Generales vs Movilidad": VisitaGeneralMovilidadControlador(),
            "Visitas vs Movilidad": VisitaMovilidadControlador(),
            "Tareas vs Actividades": TareaActividadControlador(),
            "Actividades vs Movilidad": ActividadMovilidadControlador(),
            "Tiempos vs Visitas": TiemposVisitasControlador(),
            "Tiempos Promedio vs Visitas": TiemposPromedioVisitasControlador(),
        }

        self.estimaciones_dic = {
            "Ventas Mensuales": VentasMensualesControlador(),
            "Status Clientes": StatusClienteControlador(),
            "Clientes Nuevos y Activos": NuevosActivosControlador(),
        }

        self.ventas_dic = {
            "Ventas por Categoria": CategoriaIngresosControlador(),
            "Ventas por Cliente": ClientesIngresosControlador(),
            "Ventas por Clases": ClasesIngresosControlador(),
            "Cantidad Clases Vendida": ClasesCantidadControlador(),
        }
        
        # Inicializar la vista de login
        self.login_vista = LoginVista()
        
        # Estados para controlar la navegación
        if 'mostrar_comportamientos' not in st.session_state:
            st.session_state.mostrar_comportamientos = False
        
        if 'mostrar_perfiles' not in st.session_state:
            st.session_state.mostrar_perfiles = False

        if 'mostrar_exceles' not in st.session_state:
            st.session_state.mostrar_exceles = False
        
        if 'mostrar_metas' not in st.session_state:
            st.session_state.mostrar_metas = False

        if 'mostrar_rendimiento' not in st.session_state:
            st.session_state.mostrar_rendimiento = False

        if 'mostrar_kilometraje' not in st.session_state:
            st.session_state.mostrar_kilometraje = False

        if 'mostrar_ventas_reales' not in st.session_state:
            st.session_state.mostrar_ventas_reales = False

        if 'pagina_seleccionada' not in st.session_state:
            st.session_state.pagina_seleccionada = "Ventas vs GPS"
        
        if 'perfil_seleccionado' not in st.session_state:
            st.session_state.perfil_seleccionado = "Ventas Mensuales"

        if 'venta_seleccionada' not in st.session_state:
            st.session_state.venta_seleccionada = "Ventas por Categoria"

    def ejecutar_barra_principal(self):
        """Controla la navegación entre páginas"""
        self.logotipos.logotipo_principal()
        st.sidebar.title("Centro Inteligencia Comercial")
        st.sidebar.markdown("<div style='margin-top:10px;'></div>", unsafe_allow_html=True)

        # Verificar si el usuario está autenticado
        if not st.session_state.get('usuario_autenticado', False):
            # Si no está autenticado, mostrar solo la pantalla de login
            self._mostrar_pantalla_login()
            return

        # Si está autenticado, mostrar información del usuario
        self.login_vista.mostrar_info_usuario()
        # self._mostrar_pantalla_inicio_autenticado()

        # Mostrar botones según permisos del usuario
        self._mostrar_botones_navegacion()

        # Lógica de visualización según el estado
        if st.session_state.mostrar_comportamientos:
            self._mostrar_cuadrantes()
        elif st.session_state.mostrar_ventas_reales:
            self._mostrar_ventas_reales()
        elif st.session_state.mostrar_perfiles:
            self._mostrar_perfiles()
        elif st.session_state.mostrar_exceles:
            self._mostrar_exceles()
        elif st.session_state.mostrar_metas:
            self._mostrar_metas()
        elif st.session_state.mostrar_rendimiento:
            self._mostrar_rendimiento()
        elif st.session_state.mostrar_kilometraje:
            self._mostrar_kilometraje()
        else:
            self._mostrar_pantalla_inicio_autenticado()

    def  _mostrar_botones_navegacion(self):
        """Muestra los botones de navegación según los permisos del usuario"""
        permisos = st.session_state.get('permisos_usuario', {})
        
        # Botón "Comportamiento Vendedores" - Solo si tiene permisos
        if permisos.get('comportamiento_vendedores', False):
            if self.botonVendedor.boton_vendedor(
                "Comportamiento Vendedores",
                "primary" if st.session_state.mostrar_comportamientos else "primary",
                True
            ):    
                st.session_state.mostrar_comportamientos = not st.session_state.mostrar_comportamientos
                # Desactivar el otro modo si se activa este
                if st.session_state.mostrar_comportamientos:
                    st.session_state.mostrar_perfiles = False
                    st.session_state.mostrar_exceles = False
                    st.session_state.mostrar_ventas_reales = False
                    st.session_state.mostrar_metas = False
                    st.session_state.mostrar_rendimiento = False
                    st.session_state.mostrar_kilometraje = False
        else:
            None

        # Boton Ventas Reales
        if permisos.get('ventas_reales', False):
            if self.botonVendedor.boton_vendedor(
                "Ventas",
                "primary" if st.session_state.mostrar_ventas_reales else "primary",
                True
            ):    
                st.session_state.mostrar_ventas_reales = not st.session_state.mostrar_ventas_reales
                # Desactivar el otro modo si se activa este
                if st.session_state.mostrar_ventas_reales:
                    st.session_state.mostrar_comportamientos = False
                    st.session_state.mostrar_perfiles = False
                    st.session_state.mostrar_exceles = False
                    st.session_state.mostrar_metas = False
                    st.session_state.mostrar_rendimiento = False
                    st.session_state.mostrar_kilometraje = False
        else:
            None

        # Botón "Vendedores" - Solo si tiene permisos
        if permisos.get('vendedores', False):
            if self.botonVendedor.boton_vendedor(
                "Ventas Estimadas",
                "primary" if st.session_state.mostrar_perfiles else "primary", 
                True
            ):
                st.session_state.mostrar_perfiles = not st.session_state.mostrar_perfiles
                # Desactivar el otro modo si se activa este
                if st.session_state.mostrar_perfiles:
                    st.session_state.mostrar_comportamientos = False
                    st.session_state.mostrar_exceles = False
                    st.session_state.mostrar_ventas_reales = False
                    st.session_state.mostrar_metas = False
                    st.session_state.mostrar_rendimiento = False
                    st.session_state.mostrar_kilometraje = False
        else:
            None

        # Botón "Excel" - Solo si tiene permisos
        if permisos.get('exceles', False):
            if self.botonVendedor.boton_vendedor(
                "Cargar Ultimo Mes",
                "primary" if st.session_state.mostrar_exceles else "primary", 
                True
            ):
                st.session_state.mostrar_exceles = not st.session_state.mostrar_exceles
                # Desactivar el otro modo si se activa este
                if st.session_state.mostrar_exceles:
                    st.session_state.mostrar_comportamientos = False
                    st.session_state.mostrar_perfiles = False
                    st.session_state.mostrar_ventas_reales = False
                    st.session_state.mostrar_metas = False
                    st.session_state.mostrar_rendimiento = False
                    st.session_state.mostrar_kilometraje = False
        else:
            None

        # Botón "Metas" - Solo si tiene permisos
        if permisos.get('metas', False):
            if self.botonVendedor.boton_vendedor(
                "Cargar Metas",
                "primary" if st.session_state.mostrar_exceles else "primary", 
                True
            ):
                st.session_state.mostrar_metas = not st.session_state.mostrar_metas
                # Desactivar el otro modo si se activa este
                if st.session_state.mostrar_metas:
                    st.session_state.mostrar_comportamientos = False
                    st.session_state.mostrar_perfiles = False
                    st.session_state.mostrar_ventas_reales = False
                    st.session_state.mostrar_exceles = False
                    st.session_state.mostrar_rendimiento = False
                    st.session_state.mostrar_kilometraje = False
        else:
            None

        # Botón "Rendimiento" - Solo si tiene permisos
        if permisos.get('rendimiento', False):
            if self.botonVendedor.boton_vendedor(
                "Rendimiento de Vendedores",
                "primary" if st.session_state.mostrar_rendimiento else "primary", 
                True
            ):
                st.session_state.mostrar_rendimiento = not st.session_state.mostrar_rendimiento
                # Desactivar el otro modo si se activa este
                if st.session_state.mostrar_rendimiento:
                    st.session_state.mostrar_comportamientos = False
                    st.session_state.mostrar_perfiles = False
                    st.session_state.mostrar_ventas_reales = False
                    st.session_state.mostrar_exceles = False
                    st.session_state.mostrar_metas = False
                    st.session_state.mostrar_kilometraje = False
        else:
            None

        # Botón "Kilometraje" - Solo si tiene permisos
        if permisos.get('kilometraje', False):
            if self.botonVendedor.boton_vendedor(
                "Registrar Kilometraje",
                "primary" if st.session_state.mostrar_kilometraje else "primary", 
                True
            ):
                st.session_state.mostrar_kilometraje = not st.session_state.mostrar_kilometraje
                # Desactivar el otro modo si se activa este
                if st.session_state.mostrar_kilometraje:
                    st.session_state.mostrar_comportamientos = False
                    st.session_state.mostrar_perfiles = False
                    st.session_state.mostrar_ventas_reales = False
                    st.session_state.mostrar_exceles = False
                    st.session_state.mostrar_metas = False
                    st.session_state.mostrar_rendimiento = False
        else:
            None


    def _mostrar_cuadrantes(self):
        """Muestra los controladores de comportamiento de vendedores"""
        if not st.session_state.get('permisos_usuario', {}).get('comportamiento_vendedores', False):
            st.error("❌ No tienes permisos para acceder a este módulo")
            return
            
        st.sidebar.subheader("📊 Tipo de Análisis")     
        pagina = st.sidebar.selectbox(
            "Seleccione tipo de análisis:",
            list(self.comportamientos_dic.keys()),
            key="pagina_selectbox"
        )
        st.session_state.pagina_seleccionada = pagina
        self.comportamientos_dic[st.session_state.pagina_seleccionada].ejecutar_vista_cuadrante()

    def _mostrar_perfiles(self):
        """Muestra los controladores de perfiles"""
        if not st.session_state.get('permisos_usuario', {}).get('vendedores', False):
            st.error("❌ No tienes permisos para acceder a este módulo")
            return
        
        st.sidebar.subheader("Tipo de Análisis")    
        perfil = st.sidebar.selectbox(
            "Seleccione tipo de análisis:",
            list(self.estimaciones_dic.keys()),
            key="perfil_selectbox"
        )
        st.session_state.perfil_seleccionado = perfil
        self.estimaciones_dic[st.session_state.perfil_seleccionado].ejecutar_vista_perfiles()

    def _mostrar_exceles(self):
        """Muestra los controladores de exceles"""
        if not st.session_state.get('permisos_usuario', {}).get('exceles', False):
            st.error("❌ No tienes permisos para acceder a este módulo")
            return
        
        self.reportes_excel.ejecutar_vista_exceles()

    def _mostrar_metas(self):
        """Muestra los controladores de metas"""
        if not st.session_state.get('permisos_usuario', {}).get('metas', False):
            st.error("❌ No tienes permisos para acceder a este módulo")
            return
        
        self.reportes_metas.ejecutar_vista_metas()

    def _mostrar_kilometraje(self):
        """Muestra los controladores del registro del kilometraje"""
        if not st.session_state.get('permisos_usuario', {}).get('kilometraje', False):
            st.error("❌ No tienes permisos para acceder a este módulo")
            return
        
        self.kilometraje.ejecutar_vista_kilometraje()

    def _mostrar_rendimiento(self):
        """Muestra los controladores de rendimiento"""
        if not st.session_state.get('permisos_usuario', {}).get('rendimiento', False):
            st.error("❌ No tienes permisos para acceder a este módulo")
            return
        
        self.rendimiento.ejecutar_vista_rendimiento()

    def _mostrar_ventas_reales(self):
        """Muestra los controladores de las ventas reales"""
        if not st.session_state.get('permisos_usuario', {}).get('ventas_reales', False):
            st.error("❌ No tienes permisos para acceder a este módulo")
            return
        
        """SelectBox para seleccionar tipo de analisis de ventas reales
        """
        st.sidebar.subheader("Tipo de Análisis") 
        ventas = st.sidebar.selectbox(
            "Seleccione tipo de análisis:",
            list(self.ventas_dic.keys()),
            key="venta_selectbox"
        )
        st.session_state.venta_seleccionada = ventas
        self.ventas_dic[st.session_state.venta_seleccionada].ejecutar_vista_ventas()


    def _mostrar_pantalla_login(self):
        """Muestra la pantalla de login cuando no está autenticado"""
        st.title(" Proyecto CIC")
        st.markdown("---")
    
        # Mostrar el formulario de login
        self.login_vista.login_form()

    def _mostrar_pantalla_inicio_autenticado(self):
        """Muestra la pantalla de inicio cuando está autenticado pero no ha seleccionado ningún módulo"""
        # usuario_actual = st.session_state.get('usuario_actual', 'Usuario')
        usuario_cargo = st.session_state.get('cargo_actual', 'Cargo')
        usuario_zona = st.session_state.get('zona_actual', 'Zona')

        if usuario_cargo == 'CEO':
            self.descripcion_privilegios_completos("Ernesto")
            
        elif usuario_cargo == 'DIRECTOR DE PRODUCCION':
            self.descripcion_privilegios_completos("Omar")

        elif usuario_cargo == 'DIRECTOR COMERCIAL':
            self.descripcion_privilegios_completos("Silvino")
            
        elif usuario_cargo == 'ANALISTA AFTER SALES':
            self.descripcion_analista_aftersales("Miriam")
            
        elif usuario_cargo == 'COORDINADOR INTELIGENCIA COMERCIAL':
            self.descripcion_coordinador_inteligencia_comercial("Rafael")

        elif usuario_cargo == 'COORDINADOR DE VENTAS' and usuario_zona == 'LEON':
            self.descripcion_coordinador_ventas("León")

        elif usuario_cargo == 'COORDINADOR DE VENTAS' and usuario_zona == 'MONCLOVA':
            self.descripcion_coordinador_ventas("Monclova") 

        elif usuario_cargo == 'COORDINADOR DE VENTAS' and usuario_zona == 'GUADALAJARA':
            self.descripcion_coordinador_ventas("Guadalajara")

        elif usuario_cargo == 'COORDINADOR DE VENTAS' and usuario_zona == 'MONTERREY':
            self.descripcion_coordinador_ventas("Monterrey")

        elif usuario_cargo == 'COORDINADOR DE VENTAS' and usuario_zona == 'NORTE':
            self.descripcion_coordinador_ventas("Norte")

        elif usuario_cargo == 'COORDINADOR DE VENTAS' and usuario_zona == 'BAJIO':
            self.descripcion_coordinador_ventas("Bajio")

    def descripcion_coordinador_ventas(self, zona):
        st.title(f"Bienvenido a Zona de {zona}")
        st.markdown("---") 
        st.markdown("### 🎯 Selecciona un módulo para comenzar")
        st.markdown("---") 
        st.markdown("#### Acceso completo a todos los módulos")
        st.markdown("""
        - **Comportamiento Vendedores**: Módulo para analizar movimientos de los vendedores en un rango de fechas. 
        """)
        st.markdown("---") 
        st.markdown("""
        - **Ventas**: Gráficas para análizar ventas totales de cada mes por vendedor o general.
                    
        **Tipos de Análisis**   
        - **Ventas por Categoria**: Categorias principales de las clases vendidas.   
        - **Ventas por Cliente**: Clientes que más compran.  
        - **Ventas por Clases**: Productos que más ingresos generan.  
        - **Cantidad de Clases Vendidas**: Productos que más se venden en cantidad.  
        """) 
        st.markdown("---") 
        st.markdown("""
        - **Rendimiento de vendedores**: Gráficas que comparan las metas vs el total vendido por los vendedores seleccionando mes y año.
        """) 

    def descripcion_coordinador_inteligencia_comercial(self, nombre):
        st.title(f"Bienvenido {nombre}")
        st.markdown("---") 
        st.markdown("### 🎯 Selecciona un módulo para comenzar")
        st.markdown("---") 
        st.markdown("#### En la barra lateral izquierda tendrás acceso al módulo 'COMPORTAMIENTO VENDEDORES' en el cual puedes utilizar los siguientes filtros:")
        st.markdown("---") 
        st.markdown("""
        - **Tipo de análisis**:  Sirve para seleccionar un cuadrante principal para observar el comportamiento de los vendedores. 
        """)
        st.markdown("Puedes usar los siguientes filtros:") 
        st.markdown("""
        - **Fecha**:  Sirve para seleccionar un rango de 2 fechas y obtener los datos de los cuadrantes en ese rango de fechas. 
        """)
        st.markdown("""
        - **Seleccionar vendedores**:  Sirve para seleccionar los vendedores por separado o juntos. 
        """)
        st.markdown("""
        - **Comparación de cuadrantes**:  Sirve para seleccionar un cuadrante y ponerlo de lado derecho del cuadrante principal de tal modo que se acomodan para observar y comparar los dos cuadrantes. 
        """)
        st.markdown("---") 
        st.markdown("""
        - **Rendimiento de vendedores**: Gráficas que comparan las metas vs el total vendido por los vendedores seleccionando mes y año.
        """) 

    def descripcion_analista_aftersales(self, nombre):
        st.title(f"Bienvenida {nombre}")
        st.markdown("---") 
        st.markdown("### 🎯 Selecciona un módulo para comenzar")
        st.markdown("---") 

        st.markdown("#### Acceso a todos los modulos de ventas")
        st.markdown("""
        - **Ventas**: Gráficas para análizar ventas totales de cada mes por vendedor o general.
                    
        **Tipos de Análisis**   
        - **Ventas por Categoria**: Categorias principales de las clases vendidas.   
        - **Ventas por Cliente**: Clientes que más compran.  
        - **Ventas por Clases**: Productos que más ingresos generan.  
        - **Cantidad de Clases Vendidas**: Productos que más se venden en cantidad.  
        """) 
        st.markdown("---") 

        st.markdown("""
        - **Cargar Ultimo Mes**: Te permite arrastrar el archivo excel para cargar los datos de las ventas reales de cada mes en la base de datos.
        """)
        st.markdown("---")
        st.markdown("""
        - **Cargar Metas**: Permite asignarle una meta para vender a cada vendedor mensualmente.
        """)             
        st.markdown("---")  
        st.markdown("""
        - **Rendimiento de vendedores**: Gráficas que comparan las metas vs el total vendido por los vendedores seleccionando mes y año.
        """) 

    def descripcion_privilegios_completos(self, nombre):
        st.title(f"Bienvenido {nombre}")
        st.markdown("---") 
        st.markdown("### 🎯 Selecciona un módulo para comenzar")
        st.markdown("---") 
        st.markdown("#### Acceso completo a todos los módulos")
        st.markdown("""
        - **Comportamiento Vendedores**: Módulo para analizar movimientos de los vendedores en un rango de fechas. 
        """)
        st.markdown("---") 
        st.markdown("""
        - **Ventas**: Gráficas para análizar ventas totales de cada mes por vendedor o general.
                    
        **Tipos de Análisis**   
        - **Ventas por Categoria**: Categorias principales de las clases vendidas.   
        - **Ventas por Cliente**: Clientes que más compran.  
        - **Ventas por Clases**: Productos que más ingresos generan.  
        - **Cantidad de Clases Vendidas**: Productos que más se venden en cantidad.  
        """) 
        # st.markdown("---") 
        # st.markdown("""
        # - **Ventas Estimadas**: Gráficas de ventas estimadas de cada mes que los vendedores planifican usando Force Manager.
        # """) 
        st.markdown("---") 
        st.markdown("""
        - **Rendimiento de vendedores**: Gráficas que comparan las metas vs el total vendido por los vendedores seleccionando mes y año.
        """) 