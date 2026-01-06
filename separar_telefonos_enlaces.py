#!/usr/bin/env python3
"""
Script para separar teléfonos y enlaces según su tipo (Maps, Facebook, Instagram, Página Web)
"""
import json
import pandas as pd
import re
from typing import List, Dict, Any
from urllib.parse import urlparse

def clasificar_enlace(url: str) -> str:
    """
    Clasifica un enlace según su tipo:
    - 'maps': Google Maps (goo.gl/maps, g.page, maps.google.com, etc.)
    - 'facebook': Facebook
    - 'instagram': Instagram
    - 'web': Otras páginas web
    """
    if not url:
        return ''
    
    url_lower = url.lower()
    domain = urlparse(url).netloc.lower()
    
    # Google Maps
    if any(indicator in url_lower for indicator in [
        'goo.gl/maps', 'g.page/', 'maps.google.com', 
        'google.com/maps', 'maps.app.goo.gl'
    ]):
        return 'maps'
    
    # Facebook
    if 'facebook.com' in domain or 'fb.com' in domain:
        return 'facebook'
    
    # Instagram
    if 'instagram.com' in domain:
        return 'instagram'
    
    # Por defecto, es página web
    return 'web'

def separar_datos(empresas: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Separa teléfonos y enlaces según su tipo
    """
    empresas_procesadas = []
    
    for empresa in empresas:
        telefonos = empresa.get('telefonos', [])
        enlaces = empresa.get('enlaces', [])
        
        # Separar teléfonos (máximo 3 columnas)
        telefono1 = telefonos[0] if len(telefonos) > 0 else ''
        telefono2 = telefonos[1] if len(telefonos) > 1 else ''
        telefono3 = telefonos[2] if len(telefonos) > 2 else ''
        
        # Clasificar enlaces
        maps_links = []
        facebook_links = []
        instagram_links = []
        web_links = []
        
        for enlace in enlaces:
            tipo = clasificar_enlace(enlace)
            if tipo == 'maps':
                maps_links.append(enlace)
            elif tipo == 'facebook':
                facebook_links.append(enlace)
            elif tipo == 'instagram':
                instagram_links.append(enlace)
            elif tipo == 'web':
                web_links.append(enlace)
        
        # Crear nueva estructura de datos
        empresa_procesada = {
            'Nombre': empresa.get('nombre', ''),
            'Sector': empresa.get('sector', ''),
            'Descripción': empresa.get('descripcion', ''),
            'Dirección': empresa.get('direccion', ''),
            'Teléfono 1': telefono1,
            'Teléfono 2': telefono2,
            'Teléfono 3': telefono3,
            'Maps': ', '.join(maps_links) if maps_links else '',
            'Facebook': ', '.join(facebook_links) if facebook_links else '',
            'Instagram': ', '.join(instagram_links) if instagram_links else '',
            'Página Web': ', '.join(web_links) if web_links else '',
            'Página': empresa.get('pagina', '')
        }
        
        empresas_procesadas.append(empresa_procesada)
    
    return empresas_procesadas

def main():
    # Leer JSON actual
    json_path = '/Users/carli.code/Desktop/eco-contacto-empresas/empresas_icam_2025_completo.json'
    excel_path = '/Users/carli.code/Desktop/eco-contacto-empresas/empresas_icam_2025_completo.xlsx'
    
    print("Leyendo datos del JSON...")
    with open(json_path, 'r', encoding='utf-8') as f:
        empresas = json.load(f)
    
    print(f"Procesando {len(empresas)} empresas...")
    
    # Separar teléfonos y enlaces
    empresas_procesadas = separar_datos(empresas)
    
    # Crear DataFrame
    df = pd.DataFrame(empresas_procesadas)
    
    # Guardar en Excel con formato
    print("Guardando en Excel...")
    with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Empresas', index=False)
        
        # Ajustar ancho de columnas
        worksheet = writer.sheets['Empresas']
        column_widths = {
            'A': 40,  # Nombre
            'B': 20,  # Sector
            'C': 50,  # Descripción
            'D': 50,  # Dirección
            'E': 15,  # Teléfono 1
            'F': 15,  # Teléfono 2
            'G': 15,  # Teléfono 3
            'H': 50,  # Maps
            'I': 50,  # Facebook
            'J': 50,  # Instagram
            'K': 50,  # Página Web
            'L': 10   # Página
        }
        
        for col, width in column_widths.items():
            worksheet.column_dimensions[col].width = width
    
    print(f"✓ Excel actualizado: {excel_path}")
    print(f"✓ Total de empresas procesadas: {len(empresas_procesadas)}")
    
    # Guardar también el JSON con la nueva estructura (opcional)
    json_output_path = '/Users/carli.code/Desktop/eco-contacto-empresas/empresas_icam_2025_completo_separado.json'
    with open(json_output_path, 'w', encoding='utf-8') as f:
        json.dump(empresas_procesadas, f, ensure_ascii=False, indent=2)
    print(f"✓ JSON con datos separados guardado: {json_output_path}")

if __name__ == '__main__':
    main()

