#!/usr/bin/env bash
# Script de construcción para Render

set -o errexit  # Salir si un comando falla

# Instalar dependencias
pip install --upgrade pip
pip install -r requirements.txt
