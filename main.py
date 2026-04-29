from fastapi import FastAPI
import asyncio
from redis_client import redis_client
from producer import enviar_evento
from db import SessionLocal, Cita

app = FastAPI()

# -----------------------------
# CREAR CITA
# -----------------------------
@app.post("/crear_cita")
async def crear_cita(nombre_paciente: str, horario: str):

    # Lista de horarios permitidos
    horarios_validos = ["9am", "10am", "11am", "2pm", "3pm"]

    # Validar horario
    if horario not in horarios_validos:
        return {"error": "Horario no válido"}

    # Simular proceso lento
    await asyncio.sleep(1)

    # Validar duplicado
    if redis_client.get(horario):
        return {"error": "Horario ocupado"}

    # Guardar en Redis
    redis_client.set(horario, nombre_paciente)

    # Guardar en base de datos
    db = SessionLocal()
    nueva_cita = Cita(horario=horario, nombre=nombre_paciente)
    db.add(nueva_cita)
    db.commit()
    db.close()

    # Enviar evento
    enviar_evento({
        "nombre": nombre_paciente,
        "horario": horario
    })

    return {"mensaje": f"Cita creada para {horario}"}


# -----------------------------
# CANCELAR CITA
# -----------------------------
@app.delete("/cancelar_cita")
async def cancelar_cita(horario: str):

    # Verificar si existe en Redis
    if not redis_client.get(horario):
        return {"error": "No existe cita en ese horario"}

    # Eliminar de Redis
    redis_client.delete(horario)

    # Eliminar de base de datos
    db = SessionLocal()
    cita = db.query(Cita).filter(Cita.horario == horario).first()
    if cita:
        db.delete(cita)
        db.commit()
    db.close()

    return {"mensaje": f"Cita cancelada para {horario}"}