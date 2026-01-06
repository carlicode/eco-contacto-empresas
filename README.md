# 📊 Extractor de Datos - Directorio Empresarial ICAM 2025

Proyecto para extraer y organizar información de empresas del PDF del Directorio Empresarial ICAM 2025, convirtiendo los datos a formatos estructurados (JSON y Excel) con teléfonos y enlaces clasificados por tipo.

## ✨ Características

- ✅ Extrae información de **TODO el PDF** (657 empresas)
- ✅ **Captura enlaces/URLs** de los botones interactivos del PDF
- ✅ Extrae datos estructurados de cada empresa:
  - Nombre de la empresa
  - Sector económico
  - Descripción de actividades
  - Dirección física
  - Teléfonos de contacto (hasta 3 números separados)
  - Enlaces clasificados por tipo (Maps, Facebook, Instagram, Página Web)
  - Número de página en el PDF
- ✅ Exporta a **JSON** y **Excel** con formato profesional
- ✅ **Separación automática** de teléfonos y enlaces por tipo

## 📦 Instalación

1. Asegúrate de tener **Python 3.8+** instalado

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## 🚀 Uso

### 1. Extraer datos del PDF

Ejecuta el script de extracción:

```bash
python extract_grouped.py
```

Este script:
- Lee el PDF completo
- Extrae información de todas las empresas
- Genera archivos JSON y Excel base

### 2. Separar teléfonos y enlaces por tipo

Ejecuta el script de separación:

```bash
python separar_telefonos_enlaces.py
```

Este script:
- Lee el JSON generado
- Separa teléfonos en columnas individuales (Teléfono 1, 2, 3)
- Clasifica enlaces por tipo (Maps, Facebook, Instagram, Página Web)
- Actualiza el archivo Excel con las nuevas columnas

### 3. Visualizar datos

Para ver y buscar empresas en los datos extraídos:

```bash
python ver_datos.py
```

## 📄 Archivos Generados

### Archivos Principales:
- `empresas_icam_2025_completo.json` - Datos completos en formato JSON (657 empresas)
- `empresas_icam_2025_completo.xlsx` - Datos completos en formato Excel con columnas separadas

### Archivos de Referencia:
- `empresas_icam_2025.json` - Primeras 30 páginas (JSON)
- `empresas_icam_2025.xlsx` - Primeras 30 páginas (Excel)

## 📊 Estructura de Datos

### Estructura en JSON (antes de separación):

```json
{
  "nombre": "AVÍCOLA MODELO S.R.L.",
  "sector": "AGROINDUSTRIA",
  "descripcion": "Granja productora y comercializadora de huevos.",
  "direccion": "c. Buenos Aires (lado Vivero 4 Estaciones, km 1, 5)",
  "telefonos": ["4284890"],
  "enlaces": [
    "https://goo.gl/maps/jQ4UqjortJPQA2Yh6",
    "https://www.facebook.com/avicolamodelo"
  ],
  "pagina": 29
}
```

### Columnas en Excel (después de separación):

| Nombre | Sector | Descripción | Dirección | Teléfono 1 | Teléfono 2 | Teléfono 3 | Maps | Facebook | Instagram | Página Web | Página |
|--------|--------|-------------|-----------|------------|------------|------------|------|----------|-----------|------------|--------|

### Clasificación de Enlaces:

- **Maps**: Enlaces de Google Maps (goo.gl/maps, g.page, maps.google.com, etc.)
- **Facebook**: Enlaces de Facebook (facebook.com, fb.com)
- **Instagram**: Enlaces de Instagram (instagram.com)
- **Página Web**: Otros sitios web que no son redes sociales ni mapas

## 🔧 Tecnologías Utilizadas

- **PyMuPDF (fitz)**: Extracción de texto y enlaces/hipervínculos del PDF
- **pandas**: Manipulación de datos y generación de Excel
- **openpyxl**: Formato avanzado de archivos Excel
- **Expresiones regulares**: Parsing inteligente de datos
- **urllib.parse**: Análisis y clasificación de URLs

## 📝 Scripts del Proyecto

### `extract_grouped.py`
Script principal de extracción. Usa agrupación geométrica para identificar bloques de texto (tarjetas de empresas) y asigna enlaces por intersección de áreas.

**Uso**: `python extract_grouped.py`

### `separar_telefonos_enlaces.py`
Script para separar y clasificar teléfonos y enlaces. Lee el JSON generado y actualiza el Excel con columnas separadas.

**Uso**: `python separar_telefonos_enlaces.py`

### `ver_datos.py`
Herramienta interactiva para visualizar y buscar empresas en los datos extraídos.

**Uso**: `python ver_datos.py`

## 📋 Requisitos

- Python 3.8+
- PyMuPDF (fitz) 1.23.8
- pandas 2.1.4
- openpyxl 3.1.2

## 🎯 Casos de Uso

- Análisis de mercado empresarial en Cochabamba
- Base de datos de contactos comerciales
- Investigación de sectores económicos
- Directorios empresariales digitales
- Integración con CRM o sistemas de gestión
- Análisis de presencia digital (redes sociales, sitios web, mapas)

## 📝 Notas Técnicas

- Los **enlaces de los botones** del PDF se capturan automáticamente
- La extracción usa **agrupación geométrica** para identificar empresas
- Los datos se **limpian y validan** automáticamente
- El archivo Excel incluye **columnas auto-ajustadas**
- Compatible con **macOS, Linux y Windows**
- La clasificación de enlaces detecta automáticamente el tipo de URL

## 📊 Estadísticas

- **Total de empresas extraídas**: 657
- **Formato de salida**: JSON y Excel
- **Clasificación automática**: Maps, Facebook, Instagram, Página Web
- **Separación de teléfonos**: Hasta 3 números por empresa

---

**Versión**: 2.0  
**Última actualización**: 2025
