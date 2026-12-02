#!/usr/bin/env python3
"""Crea en GitHub los Milestones, riesgos y actividades de los Pasos 5 y 6.

Por defecto SOLO SIMULA: muestra lo que haría y no escribe nada.

    python scripts/crear_issues_pasos_5_6.py                        # simular
    python scripts/crear_issues_pasos_5_6.py --aplicar              # crear
    python scripts/crear_issues_pasos_5_6.py --aplicar --solo RSG   # solo riesgos (o ACT)

Para --aplicar, define antes un token propio con permiso de Issues (lectura y
escritura) en la variable GITHUB_TOKEN. El token nunca se guarda en el archivo.
Es seguro repetirlo: no vuelve a crear los issues cuyo código ya existe.

Completa ASIGNADOS con el usuario de GitHub de cada rol (sin @) para que el
campo Assignee quede como responsable. Un rol vacío deja el issue sin asignar.
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

REPO = "Calidad-Software-UNAL-2026-2/entregas-1-2-grupo-05"
API = f"https://api.github.com/repos/{REPO}"
DATOS = Path(__file__).resolve().parent.parent / "docs" / "entrega-1" / "issues-pasos-5-6.json"

ASIGNADOS = {
    "DP": "AbrahaMD1010",  # Dirección de proyecto / Product Owner
    "AB": "Jolrueda",  # Arquitectura y backend
    "FU": "ssaldarriagas-crypto",  # Frontend y UX
    "QA": "saestradac-design",  # Aseguramiento de calidad
    "DS": "andresaris1",  # DevOps y seguridad
}


def llamar(metodo, ruta, token=None, cuerpo=None):
    datos = json.dumps(cuerpo).encode("utf-8") if cuerpo is not None else None
    pet = urllib.request.Request(API + ruta, data=datos, method=metodo)
    pet.add_header("Accept", "application/vnd.github+json")
    pet.add_header("User-Agent", "crear-issues")
    if token:
        pet.add_header("Authorization", f"Bearer {token}")
    if datos:
        pet.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(pet, timeout=60) as resp:
        return json.load(resp)


def listar(ruta, token):
    salida, pagina = [], 1
    while True:
        sep = "&" if "?" in ruta else "?"
        lote = llamar("GET", f"{ruta}{sep}state=all&per_page=100&page={pagina}", token)
        salida += lote
        if len(lote) < 100:
            return salida
        pagina += 1


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--solo", choices=["RSG", "ACT"])
    arg = ap.parse_args()
    token = os.environ.get("GITHUB_TOKEN")
    if arg.aplicar and not token:
        sys.exit("Falta la variable de entorno GITHUB_TOKEN.")

    datos = json.loads(DATOS.read_text(encoding="utf-8"))
    codigos = {}
    for i in listar("/issues", token):
        m = re.match(r"\[((?:RSG|ACT)-\d+)\]", i["title"])
        if m:
            codigos[m.group(1)] = i["number"]
    hitos = {m["title"]: m["number"] for m in listar("/milestones", token)}

    if arg.solo != "RSG":
        for m in datos["milestones"]:
            if m["title"] in hitos:
                print("ya existe   milestone", m["title"])
            elif arg.aplicar:
                hitos[m["title"]] = llamar("POST", "/milestones", token, m)["number"]
                print("creado      milestone", m["title"])
            else:
                print("se crearía  milestone", m["title"], m["due_on"][:10])

    for i in datos["issues"]:
        if arg.solo and not i["code"].startswith(arg.solo):
            continue
        if i["code"] in codigos:
            print(f"ya existe   #{codigos[i['code']]} {i['title']}")
            continue
        cuerpo = {"title": i["title"], "body": i["body"], "labels": i["labels"]}
        if ASIGNADOS.get(i["role"]):
            cuerpo["assignees"] = [ASIGNADOS[i["role"]]]
        if i["milestone"]:
            cuerpo["milestone"] = hitos.get(i["milestone"])
        if arg.aplicar:
            nuevo = llamar("POST", "/issues", token, cuerpo)
            print(f"creado      #{nuevo['number']} {i['title']}")
            time.sleep(1.5)  # evita el límite secundario de GitHub
        else:
            print("se crearía ", i["title"], i["labels"], "->", ASIGNADOS.get(i["role"]) or f"(sin asignar, rol {i['role']})")

    print("\nFalta a mano: agregar los issues al Project y poner Start date / Target date en las actividades.")


if __name__ == "__main__":
    try:
        main()
    except urllib.error.HTTPError as e:
        sys.exit(f"GitHub respondió {e.code}: {e.read().decode('utf-8', 'replace')[:400]}")
