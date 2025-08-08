Write-Host "🔁 Activando entorno virtual..."
. .\venv\Scripts\Activate.ps1

Write-Host "🧪 Ejecutando pruebas con Selenium..."
pytest tests/test_crud.py --html=docs/reporte.html --self-contained-html

Write-Host "✅ Pruebas completadas. Revisa:"
Write-Host "📄 Reporte: docs/reporte.html"
Write-Host "📸 Capturas: screenshots/"
