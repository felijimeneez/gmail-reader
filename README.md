# 📬 Gmail Monitor

# 🇺🇸 ENGLISH

## Requirements
Python 3.10+
Google account

## Installation

Clone the repository:

```bash
git clone https://github.com/felijimeneez/gmail-reader.git
cd gmail-monitor
```

Create virtual environment:

```bash
python -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Google Cloud Setup

1. Go to: https://console.cloud.google.com/
2. Create a new project
3. Enable **Gmail API**
4. Go to **APIs & Services → Credentials**
5. Create **OAuth 2.0 Client ID**
6. Choose: **Desktop App**
7. Download the file (Really important !!)
8. Rename it to:

```
credentials.json
```

9. Place it in the project root folder.

---

## First Run (Token Creation)

# A token is a digital credential that Google generates after the user logs in and authorizes the application.
# Instead of saving your password, the application saves an access token and a refresh token.

Run:

```bash
python ui.py
```

On first execution:

- A browser window will open
- Log in with your Google account
- Accept permissions
- A token file will be created inside `/tokens`

Each account generates its own token.

After that, login is not required again.

---

## Important

- Do NOT share your `tokens/` folder
- Do NOT upload `credentials.json` to GitHub
- Each user must create their own Google Cloud credentials

---

# 🇪🇸 ESPAÑOL

## Requisitos

- Python 3.10+
- Cuenta de Google

---

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/felijimeneez/gmail-reader.git
cd gmail-monitor
```

Crear entorno virtual:

```bash
python -m venv venv
```

Activarlo:

```bash
source venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

## Configuración en Google Cloud

1. Ir a: https://console.cloud.google.com/
2. Crear un nuevo proyecto
3. Habilitar **Gmail API**
4. Ir a **APIs y Servicios → Credenciales**
5. Crear **OAuth 2.0 Client ID**
6. Elegir: **Aplicación de escritorio**
7. Descargar el archivo (!! Importante)
8. Renombrarlo como:

```
credentials.json
```

9. Colocarlo en la carpeta raíz del proyecto.

---

## Primera ejecución (Creación de Tokens)

# Un token es una credencial digital que Google genera después de que el usuario inicia sesión y autoriza la aplicación.
# En lugar de guardar tu contraseña, la aplicación guarda un access token y un refresh token.

Ejecutar:

```bash
python ui.py
```

La primera vez:

- Se abrirá el navegador
- Iniciar sesión
- Aceptar permisos
- Se generará un archivo token dentro de `/tokens`

Cada cuenta genera su propio token.

Luego no será necesario volver a iniciar sesión.

---

## Importante

- NO compartir la carpeta `tokens/`
- NO subir `credentials.json` a GitHub
- Cada usuario debe crear sus propias credenciales en Google Cloud
