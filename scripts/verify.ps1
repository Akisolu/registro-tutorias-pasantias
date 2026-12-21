<#
.SYNOPSIS
    Ejecuta la verificacion local del repositorio (lint, formato, pruebas y tipos).

.DESCRIPTION
    Corre en orden:
      1. ruff check .
      2. ruff format .  (o --check con -CheckFormat)
      3. pytest
      4. ty check .
      5. git status -s  (opcional con -GitStatus)

    Se detiene en el primer error y usa `uv run` si `uv` esta en PATH;
    en caso contrario, invoca los ejecutables del entorno virtual activo.

.PARAMETER GitStatus
    Si se indica, ejecuta `git status -s` al finalizar.

.PARAMETER CheckFormat
    Si se indica, valida el formato con `ruff format --check .` sin modificar archivos.

.EXAMPLE
    .\scripts\verify.ps1
    Formatea y ejecuta todas las verificaciones.

.EXAMPLE
    .\scripts\verify.ps1 -CheckFormat -GitStatus
    Verifica formato sin editar, corre pruebas/tipos y muestra el estado de git.
#>
[CmdletBinding()]
param(
    [switch]$GitStatus,
    [switch]$CheckFormat
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

# Fuerza salida UTF-8 en la consola para evitar mojibake al mostrar acentos
# (compatible con Windows PowerShell 5.1 y PowerShell 7+).
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
$OutputEncoding = [Console]::OutputEncoding

function Invoke-Step {
    param(
        [string]$Name,
        [string[]]$Command
    )

    Write-Host "==> $Name" -ForegroundColor Cyan
    & $Command[0] $Command[1..($Command.Length - 1)]
    if ($LASTEXITCODE -ne 0) {
        throw "Fallo en '$Name' (codigo de salida: $LASTEXITCODE)."
    }
}

# Usa `uv run` si esta disponible; de lo contrario, usa el venv/PATH activo.
$useUv = $null -ne (Get-Command uv -ErrorAction SilentlyContinue)
$prefix = if ($useUv) { @("uv", "run") } else { @() }

Invoke-Step "ruff check ." ($prefix + @("ruff", "check", "."))

if ($CheckFormat) {
    Invoke-Step "ruff format --check ." ($prefix + @("ruff", "format", "--check", "."))
} else {
    Invoke-Step "ruff format ." ($prefix + @("ruff", "format", "."))
}

Invoke-Step "pytest"     ($prefix + @("pytest"))
Invoke-Step "ty check ." ($prefix + @("ty", "check", "."))

if ($GitStatus) {
    Invoke-Step "git status -s" @("git", "status", "-s")
}

Write-Host "Verificacion completada." -ForegroundColor Green