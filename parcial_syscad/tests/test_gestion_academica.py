from src.gestion_academica import GestionAcademica
import json

def test_alumnos_por_especialidad_existente():
    gestion = GestionAcademica()
    resultado_json = gestion.alumnos_por_especialidad("Ingeniería en Sistemas")
    resultado = json.loads(resultado_json)
    assert resultado["facultad"] == "Facultad de Ingeniería"
    assert resultado["especialidad"] == "Ingeniería en Sistemas"
    assert "Juan Pérez" in resultado["alumnos"]
    assert "María Gómez" in resultado["alumnos"]

def test_alumnos_por_especialidad_inexistente():
    gestion = GestionAcademica()
    resultado_json = gestion.alumnos_por_especialidad("Medicina")
    resultado = json.loads(resultado_json)
    assert "error" in resultado
