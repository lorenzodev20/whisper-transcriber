# Transcriptor AI

Herramienta interactiva para transcribir videos a texto usando OpenAI Whisper.

## 📋 Descripción

Este proyecto permite transcribir archivos de video automáticamente a texto en español utilizando el modelo de reconocimiento de voz Whisper de OpenAI. Puedes seleccionar entre procesar con CPU (más lento) o GPU/CUDA (más rápido).

**Características:**
- ✅ Selección interactiva de videos
- ✅ Múltiples modelos disponibles (tiny, small, medium)
- ✅ Soporte para CPU y GPU/CUDA
- ✅ Reconocimiento en español
- ✅ Múltiples formatos de salida (txt, vtt, srt, json)

## 🔧 Requisitos Previos

- **Python 3.8+** instalado
- **FFmpeg** instalado y en el PATH
- (Opcional) **NVIDIA GPU** con CUDA para procesamiento más rápido

### Instalar FFmpeg

**Windows:**
```bash
# Opción 1: Scoop
scoop install ffmpeg

# Opción 2: Descargar manualmente desde
https://ffmpeg.org/download.html
```

**Mac:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt-get install ffmpeg
```

## 🚀 Instalación

### Paso 1: Clonar o descargar el repositorio
```bash
git clone <tu-repositorio>
cd transcriptor-ai
```

### Paso 2: Ejecutar el script de inicialización

**Windows (PowerShell):**
```powershell
.\setup.ps1
```

**Windows (CMD):**
```cmd
setup.bat
```

**Linux/Mac:**
```bash
python -m venv venv
source venv/bin/activate  # En Mac/Linux
pip install -r requirements.txt
```

El script de inicialización:
1. Verifica que Python esté instalado
2. Crea un entorno virtual
3. Instala todas las dependencias necesarias

## 💻 Uso

Después de la instalación, simplemente ejecuta:

```bash
python main.py
```

### Flujo de uso interactivo:

```
¿Con qué dispositivo deseas transcribir?
1. CPU (más lento, siempre funciona)
2. GPU/CUDA (más rápido, requiere NVIDIA)
```

Si eliges GPU, se te pedirá seleccionar la precisión:
```
A) Usar float16 (más estable, recomendado)
B) Usar float32 (puede fallar con NaN)
```

```
¿Qué modelo deseas usar?
1. tiny (muy rápido, menos preciso)
2. small (recomendado, buen balance)
3. medium (más preciso, más lento)
```

```
Videos disponibles:
1. video1.mp4 (150.00 MB)
2. video2.avi (200.00 MB)

Selecciona el número del video (o escribe la ruta completa):
```

### Resultado

La transcripción se guarda automáticamente como:
- `nombre_video.txt` - Texto plano
- `nombre_video.vtt` - Subtítulos VTT
- `nombre_video.srt` - Subtítulos SRT
- `nombre_video.json` - Formato JSON

## 📊 Comparativa de Modelos

| Modelo | Velocidad | Precisión | VRAM |
|--------|-----------|-----------|------|
| `tiny` | ⚡⚡⚡ Muy rápido | ⭐⭐ Baja | 1 GB |
| `small` | ⚡⚡ Rápido | ⭐⭐⭐ Media | 2 GB |
| `medium` | ⚡ Lento | ⭐⭐⭐⭐ Alta | 5 GB |

**Recomendación:** Usa `small` para un buen balance entre velocidad y precisión.

## 🐛 Solución de Problemas

### Error: "ffmpeg not found"
**Solución:** Instala FFmpeg y añádelo al PATH.

```bash
# Verifica que ffmpeg esté instalado
ffmpeg -version
```

### Error: "Whisper no está instalado"
**Solución:** Ejecuta el script setup nuevamente o instala manualmente:
```bash
pip install openai-whisper
```

### Error: "CUDA NaN values"
**Solución:**
1. Selecciona **float16** cuando se te pregunta sobre precisión
2. O usa **CPU** en su lugar
3. O actualiza PyTorch:
```bash
pip install --upgrade torch
```

### Error: "No videos found"
**Solución:** Asegúrate de que hay archivos de video en el directorio donde ejecutas el script.

Formatos soportados: `.mp4`, `.avi`, `.mov`, `.mkv`, `.webm`, `.flv`, `.wmv`

## 📝 Estructura del Proyecto

```
transcriptor-ai/
├── main.py                 # Script principal
├── requirements.txt        # Dependencias Python
├── setup.ps1              # Setup para PowerShell
├── setup.bat              # Setup para CMD
├── .gitignore             # Archivos a ignorar en Git
└── README.md              # Este archivo
```

## 🔐 Privacidad

- **Los videos NO se envían a internet**
- El procesamiento es 100% local en tu máquina
- Whisper descarga el modelo la primera vez (300 MB-2 GB según el modelo)

## ⚙️ Configuración Avanzada

### Cambiar la ruta de FFmpeg (si no está en PATH)

Edita `main.py` y modifica:
```python
FFMPEG_PATH = r"D:\ffmpeg\bin"  # Cambia a tu ruta
```

### Usar modelos descargados previamente

Si ya tienes descargados los modelos de Whisper:
```bash
export WHISPER_MODELDIR="/ruta/a/modelos"  # Linux/Mac
set WHISPER_MODELDIR=C:\ruta\a\modelos     # Windows
```

## 📚 Más Información

- [OpenAI Whisper GitHub](https://github.com/openai/whisper)
- [Documentación de Whisper](https://github.com/openai/whisper/blob/main/README.md)

## 📄 Licencia

Este proyecto utiliza OpenAI Whisper, que está bajo licencia MIT.

## 💡 Consejos

1. **Primera ejecución:** La primera vez descargará el modelo (~300 MB-2 GB). Ten paciencia.
2. **Vídeos largos:** Los vídeos largos pueden tardar mucho tiempo. Usa CPU solo si es necesario.
3. **GPU es más rápido:** Si tienes NVIDIA GPU, usa GPU/CUDA para procesamiento 5-10x más rápido.
4. **Modelos más pequeños:** Usa `tiny` para pruebas rápidas, `small` para uso general.

---

¿Problemas o sugerencias? Abre un issue en el repositorio.
