# DevSecOps Semgrep Lab

## Descripción

Proyecto de análisis estático de código (SAST) usando Semgrep integrado con GitHub Actions.

## Herramientas utilizadas

- Python
- Semgrep
- GitHub Actions
- GitHub

## Funcionamiento

Cada vez que se realiza un push al repositorio, GitHub Actions ejecuta automáticamente Semgrep para detectar vulnerabilidades en el código.

## Vulnerabilidad detectada

Semgrep identifica usos inseguros de ejecución de comandos como:

subprocess.run(shell=True)

## Objetivo

Implementar una práctica DevSecOps donde la seguridad se integra dentro del pipeline CI/CD.## Semgrep funcionando# DevSecOps Semgrep Lab

Este proyecto demuestra cómo integrar Semgrep con GitHub Actions para realizar análisis estático de seguridad (SAST) automáticamente en cada push al repositorio.
