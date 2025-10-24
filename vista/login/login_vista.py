# vista/login/login_vista.py
import streamlit as st
from modelo.usuarios_modelo import UsuariosModelo

class LoginVista:
    def __init__(self):
        self.modelo = UsuariosModelo()
        # Mapa de permisos por cargo
        self.permisos_por_cargo = {
            'CEO': {
                'comportamiento_vendedores': True,
                'vendedores': False,
                'exceles': False,
                'ventas_reales': True,
                'metas': False,
                'rendimiento': True,
                'kilometraje': False
            },
            'DIRECTOR DE PRODUCCION': {
                'comportamiento_vendedores': True,
                'vendedores': False,
                'exceles': False,
                'ventas_reales': True,
                'metas': False,
                'rendimiento': True,
                'kilometraje': False
            },
            'DIRECTOR COMERCIAL': {
                'comportamiento_vendedores': True,
                'vendedores': False,
                'exceles': False,
                'ventas_reales': True,
                'metas': False,
                'rendimiento': True,
                'kilometraje': False
            },
            'ANALISTA AFTER SALES': {
                'comportamiento_vendedores': False,
                'vendedores': False,
                'exceles': True,
                'ventas_reales': True,
                'metas': True,
                'rendimiento': True,
                'kilometraje': False
            },
            'COORDINADOR DE VENTAS': {
                'comportamiento_vendedores': True,
                'vendedores': False,
                'exceles': False,
                'ventas_reales': True,
                'metas': False,
                'rendimiento': True,
                'kilometraje': False
            },
            'COORDINADOR INTELIGENCIA COMERCIAL': {
                'comportamiento_vendedores': True,
                'vendedores': False,
                'exceles': False,
                'ventas_reales': False,
                'metas': False,
                'rendimiento': True,
                'kilometraje': True               
            }
        }        
        # self.usuarios = {
        #     "ERNESTO": "ERNESTO",
        #     "MIRIAM": "MIRIAM", 
        #     "RAFAEL": "RAFAEL",
        #     "OMAR": "OMAR",
        #     "LEON": "LEON",
        #     "MONCLOVA": "MONCLOVA",
        #     "GUADALAJARA": "GUADALAJARA",
        #     "MONTERREY": "MONTERREY"
        # }

        self.usuarios = {
            "JUAN": "JUAN"
        }


        self.passwords = {
            "Juan": "123"
        }

        # # Inicializar estados de sesión si no existen
        # if 'usuario_autenticado' not in st.session_state:
        #     st.session_state.usuario_autenticado = False
        
        # if 'usuario_actual' not in st.session_state:
        #     st.session_state.usuario_actual = None
            
        # if 'permisos_usuario' not in st.session_state:
        #     st.session_state.permisos_usuario = {
        #         'comportamiento_vendedores': False,
        #         'vendedores': False,
        #         'exceles': False,
        #         'ventas_reales': False
        #     }

        # Inicializar estados de sesión
        if 'usuario_autenticado' not in st.session_state:
            st.session_state.usuario_autenticado = False
        
        if 'usuario_actual' not in st.session_state:
            st.session_state.usuario_actual = None

        if 'cargo_actual' not in st.session_state:
            st.session_state.cargo_actual = None    

        if 'zona_actual' not in st.session_state:
            st.session_state.zona_actual = None    
            
        if 'permisos_usuario' not in st.session_state:
            st.session_state.permisos_usuario = {}


    def login_form(self):
        """Formulario de login"""
        st.markdown("### 🔐 Iniciar Sesión")
        # CSS para centrar el formulario
        st.markdown("""
            <style>
            /* Contenedor principal del formulario */
            div[data-testid="stForm"] {
                max-width: 315px;
                margin: 0 auto !important;
                padding: 20px;
                border-radius: 10px;
                box-shadow: 0 4px 8px rgba(0,0,0,0.1);
            }
            
            /* Estilo para las etiquetas - Tamaño 18px y semibold */
            label p {
                font-weight: 600 !important;
                font-size: 18px !important;  /* Tamaño aumentado a 18px */
                margin-bottom: 8px !important;
            }
            
            /* Estilo para los inputs */
            .stTextInput input {
                width: 100% !important;
                margin-bottom: 15px !important;
                font-size: 16px !important;  /* Tamaño opcional para el texto dentro del input */
            }
            
            /* Estilo para el botón */
            .stButton button {
                width: 100% !important;
                margin-top: 10px !important;
                font-size: 16px !important;  /* Tamaño opcional para el botón */
            }
        </style>
        """, unsafe_allow_html=True)

        #st.markdown("<h3 style='text-align: center;'>🔐 Iniciar Sesión</h3>", unsafe_allow_html=True)
        st.markdown("---")
        
        # with st.form("login_form"):
        #     usuario = st.text_input("Usuario", placeholder="Ingrese su usuario")
        #     password = st.text_input("Contraseña", type="password", placeholder="Ingrese su contraseña")
        #     submit_button = st.form_submit_button("Entrar", use_container_width=True)

        with st.form("login_form"):
            correo = st.text_input("Correo", placeholder="Ingrese su correo")
            password = st.text_input("Contraseña", type="password", placeholder="Ingrese su contraseña")
            submit_button = st.form_submit_button("Entrar", use_container_width=True)

            if submit_button:
                st.session_state.permisos_usuario = {
                'comportamiento_vendedores': False,
                'vendedores': False,
                'exceles': False,
                'ventas_reales': False,
                'metas': False,
                'rendimiento': False,
                'kilometraje': False
                }
                # self._validar_credenciales(usuario, password)
                self._validar_credenciales(correo, password)
                
                # from controlador.navegacion_controlador_login import NavegacionControladorLogin
                # NavegacionControladorLogin._mostrar_pantalla_inicio_autenticado()
                
    def _validar_credenciales(self, correo, password):
        """Valida contra la base de datos"""
        user = self.modelo.validar_usuario(correo, password)

        if user:
            st.session_state.usuario_autenticado = True
            st.session_state.usuario_actual = f"{user.Nombre}"
            st.session_state.cargo_actual = f"{user.Cargo}"
            st.session_state.zona_actual = f"{user.Zona}"

            # Permisos según el cargo
            cargo = user.Cargo.strip().upper()
            st.session_state.permisos_usuario = self.permisos_por_cargo.get(cargo, {
                'comportamiento_vendedores': False,
                'vendedores': False,
                'exceles': False,
                'ventas_reales': False,
                'metas': False,
                'rendimiento': False,
                'kilometraje': False
            })

            st.success(f"¡Bienvenido {user.Nombre}!")
            st.rerun()
        else:
            st.error("❌ Correo o contraseña incorrectos, o usuario inactivo.")


    

    # def _validar_credenciales(self, usuario, password):
    #     """Valida las credenciales y establece permisos"""
    #     # ERNESTO - Acceso completo (TODO)
    #     if usuario == self.usuarios["ERNESTO"] and password == self.passwords['Ernesto']:
    #         st.session_state.usuario_autenticado = True
    #         st.session_state.usuario_actual = "ERNESTO"
    #         st.session_state.permisos_usuario = {
    #             'comportamiento_vendedores': True,
    #             'vendedores': True,
    #             'exceles': False,
    #             'ventas_reales': True
    #         }
    #         st.success("¡Bienvenido ERNESTO! Tienes acceso completo a todos los módulos.")
    #         st.rerun()
            
    #     # MIRIAM - Solo módulo Vendedores
    #     elif usuario == self.usuarios["MIRIAM"] and password == self.passwords['Miriam']:
    #         st.session_state.usuario_autenticado = True
    #         st.session_state.usuario_actual = "MIRIAM"
    #         st.session_state.permisos_usuario = {
    #             'comportamiento_vendedores': False,
    #             'vendedores': True,
    #             'exceles': True,
    #             'ventas_reales': True
    #         }
    #         st.success("¡Bienvenida MIRIAM! Tienes acceso al módulo de Vendedores.")
    #         st.rerun()
            
    #     # RAFAEL - Solo módulo Comportamiento Vendedores
    #     elif usuario == self.usuarios["RAFAEL"] and password == self.passwords['Rafael']:
    #         st.session_state.usuario_autenticado = True
    #         st.session_state.usuario_actual = "RAFAEL"
    #         st.session_state.permisos_usuario = {
    #             'comportamiento_vendedores': True,
    #             'vendedores': False,
    #             'exceles': False,
    #             'ventas_reales': False
    #         }
    #         st.success("¡Bienvenido RAFAEL! Tienes acceso al módulo de Comportamiento de Vendedores.")
    #         st.rerun()

    #     # OMAR - Acceso completo
    #     elif usuario == self.usuarios["OMAR"] and password == self.passwords['Omar']:
    #         st.session_state.usuario_autenticado = True
    #         st.session_state.usuario_actual = "OMAR"
    #         st.session_state.permisos_usuario = {
    #             'comportamiento_vendedores': True,
    #             'vendedores': True,
    #             'exceles': False,
    #             'ventas_reales': True
    #         }
    #         st.success("¡Bienvenido OMAR! Tienes acceso completo a todos los módulos.")
    #         st.rerun()
        
    #     # LEON - Acceso completo a solo vendedores de zona Leon
    #     elif usuario == self.usuarios["LEON"] and password == self.passwords['Leon']:
    #         st.session_state.usuario_autenticado = True
    #         st.session_state.usuario_actual = "LEON"
    #         st.session_state.permisos_usuario = {
    #             'comportamiento_vendedores': True,
    #             'vendedores': True,
    #             'exceles': False,
    #             'ventas_reales': True
    #         }
    #         st.success("¡Bienvenido! Tienes acceso completo a todos los módulos para la zona de Leon.")
    #         st.rerun()

    #     # MONCLOVA - Acceso completo a solo vendedores de zona de Monclova
    #     elif usuario == self.usuarios["MONCLOVA"] and password == self.passwords['Monclova']:
    #         st.session_state.usuario_autenticado = True
    #         st.session_state.usuario_actual = "MONCLOVA"
    #         st.session_state.permisos_usuario = {
    #             'comportamiento_vendedores': True,
    #             'vendedores': True,
    #             'exceles': False,
    #             'ventas_reales': True
    #         }
    #         st.success("¡Bienvenido! Tienes acceso completo a todos los módulos para la zona de Monclova.")
    #         st.rerun()

    #     # GUADALAJARA - Acceso completo a solo vendedores de zona de Guadalajara
    #     elif usuario == self.usuarios["GUADALAJARA"] and password == self.passwords['Guadalajara']:
    #         st.session_state.usuario_autenticado = True
    #         st.session_state.usuario_actual = "GUADALAJARA"
    #         st.session_state.permisos_usuario = {
    #             'comportamiento_vendedores': True,
    #             'vendedores': True,
    #             'exceles': False,
    #             'ventas_reales': True
    #         }
    #         st.success("¡Bienvenido! Tienes acceso completo a todos los módulos para la zona de Guadalajara.")
    #         st.rerun()

    #     # MONTERREY - Acceso completo a solo vendedores de zona de Monterrey
    #     elif usuario == self.usuarios["MONTERREY"] and password == self.passwords['Monterrey']:
    #         st.session_state.usuario_autenticado = True
    #         st.session_state.usuario_actual = "MONTERREY"
    #         st.session_state.permisos_usuario = {
    #             'comportamiento_vendedores': True,
    #             'vendedores': True,
    #             'exceles': False,
    #             'ventas_reales': True
    #         }
    #         st.success("¡Bienvenido! Tienes acceso completo a todos los módulos para la zona de Monterrey.")
    #         st.rerun()
            
    #     else:
    #         st.error("❌ Usuario o contraseña incorrectos")
            
    def logout(self):
        """Función para cerrar sesión"""
        st.session_state.usuario_autenticado = False
        st.session_state.usuario_actual = None
        st.session_state.cargo_actual = None
        st.session_state.zona_actual = None
        st.session_state.permisos_usuario = {
            'comportamiento_vendedores': False,
            'vendedores': False,
            'exceles': False,
            'ventas_reales': False,
            'metas': False,
            'rendimiento': False,
            'kilometraje': False
        }
        # También resetear estados de navegación
        st.session_state.mostrar_comportamientos = False
        st.session_state.mostrar_perfiles = False
        st.session_state.mostrar_exceles = False
        st.session_state.mostrar_ventas_reales = False
        st.session_state.mostrar_metas = False
        st.session_state.mostrar_kilometraje = False

        st.rerun()

    def mostrar_info_usuario(self):
        """Muestra información del usuario logueado en el sidebar"""
        if st.session_state.usuario_autenticado:
            st.sidebar.markdown("---")
            # st.sidebar.markdown(f"**Cargo:** {st.session_state.cargo_actual}")
            st.sidebar.markdown(f"**Usuario:** {st.session_state.usuario_actual}")
            
            if st.sidebar.button("Cerrar Sesión", use_container_width=True):
                self.logout()

    def get_zona_de_sesion(self):
        try:
            get_zona = st.session_state.zona_actual
        except Exception as e:
            print(f"Error al obtener cargo actual: {e}")
        return get_zona

    def get_cargo_de_sesion(self):
        try:
            get_cargo = st.session_state.cargo_actual
        except Exception as e:
            print(f"Error al obtener cargo actual: {e}")
        return get_cargo

    def get_usuario_de_sesion(self):
        try:
            get_usuario = st.session_state.usuario_actual
        except Exception as e:
            print(f"Error al obtener usuario actual: {e}")
        return get_usuario