"""Clave de ElevenLabs. En el ordenador de Albert se lee de la variable de Windows ELEVENLABS_API_KEY;
en la nube no hay variable y el proxy del entorno la pone solo. NUNCA escribir la clave en el código."""
import os
import sys


def clave():
    k = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if k:
        return k
    if os.name == "nt":
        sys.exit("Falta la clave de ElevenLabs: guárdala en Windows como ELEVENLABS_API_KEY y vuelve a abrir Claude.")
    return "proxy-injected"


def cabecera():
    """Para curl con "-H", "@-": la clave va por la entrada y no se ve en la lista de programas abiertos."""
    return f"xi-api-key: {clave()}\n"
