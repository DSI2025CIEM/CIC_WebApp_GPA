# ==============================
# Fase 1: Builder
# ==============================
FROM python:3.11-slim as builder

ENV DEBIAN_FRONTEND=noninteractive

# Instalar utilidades base y dependencias para pyodbc
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        curl \
        apt-transport-https \
        gnupg \
        unixodbc \
        unixodbc-dev \
        g++ \
        libpq-dev \
        libffi-dev && \
    rm -rf /var/lib/apt/lists/*

# Clave y repositorio de Microsoft
RUN curl -sSL https://packages.microsoft.com/keys/microsoft.asc | gpg --dearmor > /etc/apt/trusted.gpg.d/microsoft.gpg
RUN echo "deb [arch=amd64] https://packages.microsoft.com/debian/12/prod bookworm main" > /etc/apt/sources.list.d/mssql-release.list

# Instalar ODBC Driver 17 + herramientas SQL Server
RUN apt-get update && \
    ACCEPT_EULA=Y apt-get install -y msodbcsql17 mssql-tools18 && \
    rm -rf /var/lib/apt/lists/*

# ==============================
# Fase 2: Producción
# ==============================
FROM python:3.11-slim

ENV DEBIAN_FRONTEND=noninteractive

# Instalar dependencias mínimas necesarias para ODBC
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        curl \
        unixodbc && \
    rm -rf /var/lib/apt/lists/*

# Copiar librerías, drivers y herramientas desde el builder
COPY --from=builder /usr/lib/x86_64-linux-gnu/ /usr/lib/x86_64-linux-gnu/
COPY --from=builder /usr/share/ca-certificates /usr/share/ca-certificates
COPY --from=builder /opt/microsoft/msodbcsql17 /opt/microsoft/msodbcsql17
COPY --from=builder /opt/mssql-tools18 /opt/mssql-tools18
COPY --from=builder /etc/odbc* /etc/

# Añadir herramientas de SQL Server al PATH
ENV PATH="$PATH:/opt/mssql-tools18/bin"

# Directorio de trabajo
WORKDIR /app

# Instalar dependencias Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código
COPY . .

# Copiar carpeta de imágenes (si no está ya incluida)
COPY vista/images/ vista/images/

# Puerto Streamlit
EXPOSE 8501

# Configuración Streamlit
ENV STREAMLIT_BROWSER_GATHER_USAGE_STATS=false

CMD ["streamlit", "run", "main.py", "--server.address=0.0.0.0"]
