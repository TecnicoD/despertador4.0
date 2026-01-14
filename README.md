# ⏰ Despertador 4.0 en Python

Proyecto personal de **despertador automatizado en Python** que, al llegar la hora configurada:

* 🔊 Reproduce un sonido de alarma
* 📻 Abre automáticamente una radio online en el navegador
* 📧 Puede enviar un correo de notificación

El objetivo del proyecto es **automatizar el inicio del día** y servir como práctica real de Python, modularización y automatización.

---

## 🧩 Estructura del proyecto

```
despertador4.0/
│
├── despertador.py   # Lógica principal del despertador
├── radio.py         # Apertura automática de la radio online
├── correo.py        # Envío de correo de notificación
├── musica1.mp3      # Sonido de la alarma
├── .env             # Variables de entorno (credenciales)
└── __pycache__/     # Archivos generados por Python (no subir)
```

---

## 📦 Dependencias

Este proyecto utiliza principalmente **librerías estándar de Python**, más una librería externa para el sonido.

### ✅ Librerías estándar (NO requieren instalación)

Estas vienen incluidas con Python:

* `time`
* `datetime`
* `os`
* `smtplib`
* `email.message`
* `webbrowser`
* `dotenv` (solo para cargar variables del `.env`)

---

### 🎵 Librerías externas (requieren instalación)

La única dependencia obligatoria es:

```bash
pip install pygame
```

`pygame` se utiliza para reproducir el sonido de la alarma (`musica1.mp3`).

Si en el futuro se agregan más funciones, podrían requerirse nuevas dependencias.

---

## 🔐 Configuración del correo y verificación en dos pasos

Para enviar correos, se recomienda usar **Gmail con verificación en dos pasos**.

### 1️⃣ Activar verificación en dos pasos

1. Ingresá a tu cuenta de Google
2. Seguridad → Verificación en dos pasos
3. Activala

---

### 2️⃣ Crear contraseña de aplicación

1. En Seguridad → Contraseñas de aplicaciones
2. Elegí:

   * Aplicación: *Correo*
   * Dispositivo: *Windows* (o el que prefieras)
3. Google te dará una **contraseña de 16 caracteres**

⚠️ Esa contraseña **NO es tu contraseña normal**

---

### 3️⃣ Crear archivo `.env`

En la raíz del proyecto, creá un archivo llamado `.env` con este contenido:

```
EMAIL_USER=tu_correo@gmail.com
EMAIL_PASS=contraseña_de_aplicacion
EMAIL_DESTINO=correo_destino@gmail.com
```

📌 **Importante:**

* No subas el archivo `.env` a GitHub
* Agregalo al `.gitignore`

---

## ⏱️ Lógica real del despertador (cómo funciona internamente)

⚠️ **Importante:** este despertador **NO compara la hora del sistema**. Funciona como un **temporizador / cuenta regresiva**.

La lógica es la siguiente:

1. Se definen manualmente las variables de tiempo:

   * `Horas`
   * `Minutos`
   * `segundos`

2. El programa inicia una **cuenta regresiva** usando bucles `while`.

3. Cada segundo:

   * Se imprime el tiempo restante
   * Se espera 1 segundo (`time.sleep(1)`)
   * Se decrementa el valor de `segundos`

4. Cuando `segundos` llega a 0:

   * Se reinicia a 59
   * Se resta 1 minuto

5. Cuando `Minutos` llega a 0:

   * Se reinicia a 59
   * Se resta 1 hora

6. Cuando la cuenta llega a **0:0:0**:

   * Finaliza el temporizador
   * Se envía el correo (`correo.run()`)
   * Se abre la radio (`radio.run()`)
   * Se reproduce la alarma sonora (`empezar1()`)

Este enfoque simula un despertador basado en **tiempo restante**, no en reloj real del sistema.

---

### 🕒 Configurar el tiempo de espera (alarma)

La configuración se realiza **directamente en el código**, dentro de la función `empezar2()`.

Ejemplo real del proyecto:

```python
Horas = 0
Minutos = 0
segundos = 3
```

Esto significa:

* El despertador sonará luego de **3 segundos**
* Para 1 minuto:

```python
Horas = 0
Minutos = 1
segundos = 0
```

* Para 1 hora y 30 minutos:

```python
Horas = 1
Minutos = 30
segundos = 0
```

📌 El programa **no valida valores negativos**, por lo que se recomienda usar siempre números positivos.

---

## ▶️ Cómo ejecutar el proyecto

1. Clonar el repositorio
2. Instalar dependencias:

```bash
pip install pygame
```

3. Crear el archivo `.env`
4. Ejecutar:

```bash
python despertador.py
```

---

## 🚀 Posibles mejoras futuras

* Interfaz gráfica (GUI)
* Selección de radios
* Detección de fin de semana
* Configuración desde archivo `.json`
* Logs de ejecución

---

## 👤 Autor

**Dante Nicolás Rodríguez**
Proyecto personal de práctica y automatización en Python.

GitHub: [https://github.com/TecnicoD](https://github.com/TecnicoD)
