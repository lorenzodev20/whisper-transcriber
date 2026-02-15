#!/usr/bin/env python3
# Transcribir video con OpenAI Whisper

import subprocess
import os
import sys
from pathlib import Path

# Configura la ruta de ffmpeg
FFMPEG_PATH = r"D:\ffmpeg\bin"
if FFMPEG_PATH and os.path.exists(FFMPEG_PATH):
    os.environ['PATH'] = FFMPEG_PATH + os.pathsep + os.environ['PATH']

def get_video_files(directory="."):
    """Busca archivos de video en el directorio especificado"""
    video_extensions = ('.mp4', '.avi', '.mov', '.mkv', '.webm', '.flv', '.wmv')
    video_files = []

    for file in Path(directory).glob('*'):
        if file.is_file() and file.suffix.lower() in video_extensions:
            video_files.append(file)

    return sorted(video_files)

def select_model():
    """Permite al usuario seleccionar el modelo de Whisper"""
    print("\n¿Qué modelo deseas usar?")
    print("1. tiny (muy rápido, menos preciso)")
    print("2. small (recomendado, buen balance)")
    print("3. medium (más preciso, más lento)")

    while True:
        choice = input("\nElige (1, 2 o 3): ").strip()
        if choice == "1":
            return "tiny"
        elif choice == "2":
            return "small"
        elif choice == "3":
            return "medium"
        else:
            print("Opción inválida. Intenta de nuevo.")

def select_device():
    """Permite al usuario seleccionar CPU o GPU"""
    print("\n¿Con qué dispositivo deseas transcribir?")
    print("1. CPU (más lento, siempre funciona)")
    print("2. GPU/CUDA (más rápido, requiere NVIDIA)")

    while True:
        choice = input("\nElige (1 o 2): ").strip()
        if choice == "1":
            return "cpu"
        elif choice == "2":
            print("\n⚠️ CUDA puede tener problemas de compatibilidad.")
            print("Opciones:")
            print("  A) Usar float16 (más estable, recomendado)")
            print("  B) Usar float32 (puede fallar con NaN)")
            precision_choice = input("\nElige (A o B): ").strip().lower()

            if precision_choice == "a":
                return "cuda", "float16"
            elif precision_choice == "b":
                return "cuda", "float32"
            else:
                print("Opción inválida. Usando float16 por defecto.")
                return "cuda", "float16"
        else:
            print("Opción inválida. Intenta de nuevo.")

def select_video():
    """Permite al usuario seleccionar un video"""
    print("\n=== Transcriptor de Video ===\n")

    # Obtener videos disponibles
    videos = get_video_files()

    if not videos:
        print("No se encontraron archivos de video en el directorio actual.")
        print("Extensiones soportadas: .mp4, .avi, .mov, .mkv, .webm, .flv, .wmv")
        return None

    print("Videos disponibles:")
    for i, video in enumerate(videos, 1):
        size_mb = video.stat().st_size / (1024 * 1024)
        print(f"{i}. {video.name} ({size_mb:.2f} MB)")

    while True:
        try:
            choice = input("\nSelecciona el número del video (o escribe la ruta completa): ").strip()

            if choice.isdigit():
                idx = int(choice) - 1
                if 0 <= idx < len(videos):
                    return videos[idx]
                else:
                    print("Opción inválida. Intenta de nuevo.")
            else:
                # Si es una ruta completa
                if os.path.exists(choice):
                    return Path(choice)
                else:
                    print("Archivo no encontrado. Intenta de nuevo.")
        except ValueError:
            print("Entrada inválida. Intenta de nuevo.")

def transcribe_video(video_path, device="cpu", model="small", precision=None):
    """Transcribe el video usando Whisper"""
    video_path = Path(video_path)

    print(f"\nTranscribiendo: {video_path.name}")
    print(f"Dispositivo: {device.upper()}")
    print(f"Modelo: {model}")
    if precision:
        print(f"Precisión: {precision}")
    print("Por favor espera, esto puede tomar un tiempo...\n")

    # Comando para ejecutar whisper
    cmd = [
        "whisper",
        str(video_path),
        "--language", "Spanish",
        "--model", model,
        "--device", device
    ]

    # Agregar precisión si se especifica
    if precision and device == "cuda":
        if precision == "float16":
            cmd.append("--fp16")

    try:
        subprocess.run(cmd, check=True, capture_output=False)

        # El archivo transcrito se guarda automáticamente
        transcription_file = video_path.with_suffix('.txt')

        if transcription_file.exists():
            print(f"\n✓ Transcripción completada correctamente.")
            print(f"Archivo guardado: {transcription_file}")
        else:
            print(f"\n✓ Transcripción completada.")

    except FileNotFoundError:
        print("Error: Whisper no está instalado.")
        print("Instálalo con: pip install openai-whisper")
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print(f"Error durante la transcripción: {e}")
        sys.exit(1)

def main():
    device_result = select_device()

    # select_device puede retornar un string o una tupla
    if isinstance(device_result, tuple):
        device, precision = device_result
    else:
        device = device_result
        precision = None

    model = select_model()
    video_path = select_video()

    if video_path:
        transcribe_video(video_path, device=device, model=model, precision=precision)
    else:
        print("No se seleccionó ningún video.")
        sys.exit(1)

if __name__ == "__main__":
    main()
