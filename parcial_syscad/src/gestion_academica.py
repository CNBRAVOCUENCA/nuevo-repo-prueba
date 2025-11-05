import json
from typing import List, Dict

class Alumno:
    def __init__(self, nombre: str, especialidad: str, facultad: str):
        self.nombre = nombre
        self.especialidad = especialidad
        self.facultad = facultad

class GestionAcademica:
    def __init__(self):
        # Datos simulados (en un sistema real, provendrían de una BD)
        self.alumnos = [
            Alumno("Juan Pérez", "Ingeniería en Sistemas", "Facultad de Ingeniería"),
            Alumno("María Gómez", "Ingeniería en Sistemas", "Facultad de Ingeniería"),
            Alumno("Ana Ruiz", "Arquitectura", "Facultad de Diseño"),
        ]

    def alumnos_por_especialidad(self, especialidad: str) -> str:
        """Retorna en formato JSON los alumnos de una especialidad y la facultad correspondiente."""
        filtrados = [a for a in self.alumnos if a.especialidad == especialidad]
        if not filtrados:
            return json.dumps({"error": "No se encontraron alumnos en esa especialidad"}, ensure_ascii=False, indent=2)
        
        facultad = filtrados[0].facultad
        data = {
            "facultad": facultad,
            "especialidad": especialidad,
            "alumnos": [a.nombre for a in filtrados]
        }
        return json.dumps(data, ensure_ascii=False, indent=2)
