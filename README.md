# U-Emotion

Aplicación web académica de bienestar emocional para estudiantes. Incluye registro, inicio de sesión, seguimiento de emociones, historial de perfil y pantallas de autocuidado.

> No es una aplicación médica ni reemplaza orientación profesional.

## Tecnologías

- Python y Flask
- Firebase Admin SDK y Firestore
- HTML y CSS

## Aportaciones propias

Realicé cambios en rutas Flask, pantallas de la experiencia de usuario, sesiones, registro/inicio de sesión y persistencia de usuarios y emociones en Firestore.

## Ejecutar localmente

1. Crea y activa un entorno virtual.
2. Instala dependencias:

   ```bash
   pip install -r IHC_PIA/requirements.txt
   ```

3. Configura una credencial de Firebase de desarrollo en la variable `FIREBASE_KEY`.
4. Inicia la aplicación:

   ```bash
   python IHC_PIA/main.py
   ```

La aplicación queda disponible en `http://localhost:5005`.

## Seguridad

Este repositorio no incluye claves de Firebase. Nunca subas `firebase_key.json` ni credenciales reales.

## Estado

Proyecto académico de equipo, conservado como portafolio de desarrollo web con Flask y Firestore.
