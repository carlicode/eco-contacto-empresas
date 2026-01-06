#!/usr/bin/env python3
"""
Script para visualizar y buscar empresas extraídas del PDF
"""

import json
import sys

def cargar_empresas(archivo='empresas_icam_2025_completo.json'):
    """Carga las empresas desde el archivo JSON"""
    try:
        with open(archivo, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"❌ Error: No se encontró el archivo {archivo}")
        sys.exit(1)

def mostrar_menu():
    """Muestra el menú principal"""
    print("\n" + "="*70)
    print("🔍 VISOR DE EMPRESAS - Directorio ICAM 2025")
    print("="*70)
    print("\nOpciones:")
    print("  1. Ver todas las empresas")
    print("  2. Buscar empresa por nombre")
    print("  3. Filtrar por sector")
    print("  4. Ver estadísticas")
    print("  5. Buscar por página")
    print("  0. Salir")
    print("-"*70)

def mostrar_empresa(empresa, numero=None):
    """Muestra los detalles de una empresa"""
    if numero:
        print(f"\n{'='*70}")
        print(f"📌 EMPRESA #{numero}")
    print(f"{'='*70}")
    print(f"🏢 Nombre: {empresa['nombre']}")
    print(f"📁 Sector: {empresa['sector']}")
    print(f"📝 Descripción: {empresa['descripcion'][:150]}{'...' if len(empresa['descripcion']) > 150 else ''}")
    print(f"📍 Dirección: {empresa['direccion']}")
    
    if empresa['telefonos']:
        print(f"📞 Teléfonos: {', '.join(empresa['telefonos'])}")
    
    if empresa['enlaces']:
        print(f"🔗 Enlaces ({len(empresa['enlaces'])}):")
        for i, enlace in enumerate(empresa['enlaces'][:3], 1):
            print(f"   {i}. {enlace}")
        if len(empresa['enlaces']) > 3:
            print(f"   ... y {len(empresa['enlaces']) - 3} más")
    
    print(f"📄 Página: {empresa['pagina']}")

def listar_empresas(empresas):
    """Lista todas las empresas"""
    print(f"\n📋 Total de empresas: {len(empresas)}\n")
    
    for i, empresa in enumerate(empresas, 1):
        print(f"{i:3d}. {empresa['nombre'][:50]:<50} | Pág. {empresa['pagina']}")
        
        if i % 20 == 0 and i < len(empresas):
            respuesta = input("\n[Enter] para continuar, [q] para volver: ")
            if respuesta.lower() == 'q':
                break

def buscar_por_nombre(empresas):
    """Busca empresas por nombre"""
    termino = input("\n🔍 Ingrese el nombre a buscar: ").strip().lower()
    
    resultados = [emp for emp in empresas if termino in emp['nombre'].lower()]
    
    if not resultados:
        print(f"\n❌ No se encontraron empresas con '{termino}'")
        return
    
    print(f"\n✅ Se encontraron {len(resultados)} empresa(s):\n")
    
    for i, empresa in enumerate(resultados, 1):
        mostrar_empresa(empresa, i)
        
        if i < len(resultados):
            input("\n[Enter] para ver siguiente empresa...")

def filtrar_por_sector(empresas):
    """Filtra empresas por sector"""
    # Obtener sectores únicos
    sectores = sorted(set(emp['sector'] for emp in empresas if emp['sector']))
    
    print("\n📁 Sectores disponibles:\n")
    for i, sector in enumerate(sectores, 1):
        count = sum(1 for emp in empresas if emp['sector'] == sector)
        print(f"{i:2d}. {sector[:55]:<55} ({count} empresas)")
    
    try:
        opcion = int(input("\nSeleccione un sector (número): "))
        if 1 <= opcion <= len(sectores):
            sector_seleccionado = sectores[opcion - 1]
            resultados = [emp for emp in empresas if emp['sector'] == sector_seleccionado]
            
            print(f"\n✅ Empresas en '{sector_seleccionado}': {len(resultados)}\n")
            
            for i, empresa in enumerate(resultados, 1):
                print(f"{i:3d}. {empresa['nombre']}")
                
                if i % 15 == 0 and i < len(resultados):
                    respuesta = input("\n[Enter] continuar, [q] volver, [número] ver detalle: ")
                    if respuesta.lower() == 'q':
                        break
                    elif respuesta.isdigit():
                        idx = int(respuesta) - 1
                        if 0 <= idx < len(resultados):
                            mostrar_empresa(resultados[idx])
                            input("\n[Enter] para continuar...")
        else:
            print("❌ Opción inválida")
    except ValueError:
        print("❌ Debe ingresar un número")

def mostrar_estadisticas(empresas):
    """Muestra estadísticas generales"""
    print("\n" + "="*70)
    print("📊 ESTADÍSTICAS GENERALES")
    print("="*70)
    
    print(f"\n📈 Totales:")
    print(f"   • Total de empresas: {len(empresas)}")
    print(f"   • Empresas con teléfonos: {sum(1 for e in empresas if e.get('telefonos'))}")
    print(f"   • Empresas con direcciones: {sum(1 for e in empresas if e.get('direccion'))}")
    print(f"   • Empresas con enlaces: {sum(1 for e in empresas if e.get('enlaces'))}")
    print(f"   • Total de enlaces: {sum(len(e.get('enlaces', [])) for e in empresas)}")
    
    # Sectores
    sectores = {}
    for emp in empresas:
        sector = emp.get('sector', 'Sin sector')
        sectores[sector] = sectores.get(sector, 0) + 1
    
    print(f"\n🏢 Top 10 Sectores:")
    for i, (sector, count) in enumerate(sorted(sectores.items(), key=lambda x: x[1], reverse=True)[:10], 1):
        print(f"   {i:2d}. {sector[:50]:<50} {count:3d} empresas")
    
    # Páginas con más empresas
    paginas = {}
    for emp in empresas:
        pag = emp.get('pagina', 0)
        paginas[pag] = paginas.get(pag, 0) + 1
    
    print(f"\n📄 Páginas con más empresas:")
    for i, (pag, count) in enumerate(sorted(paginas.items(), key=lambda x: x[1], reverse=True)[:5], 1):
        print(f"   {i}. Página {pag}: {count} empresas")

def buscar_por_pagina(empresas):
    """Busca empresas por número de página"""
    try:
        pagina = int(input("\n📄 Ingrese el número de página: "))
        resultados = [emp for emp in empresas if emp.get('pagina') == pagina]
        
        if not resultados:
            print(f"\n❌ No se encontraron empresas en la página {pagina}")
            return
        
        print(f"\n✅ Empresas en la página {pagina}: {len(resultados)}\n")
        
        for i, empresa in enumerate(resultados, 1):
            mostrar_empresa(empresa, i)
            
            if i < len(resultados):
                input("\n[Enter] para ver siguiente empresa...")
    except ValueError:
        print("❌ Debe ingresar un número válido")

def main():
    """Función principal"""
    empresas = cargar_empresas()
    
    while True:
        mostrar_menu()
        
        try:
            opcion = input("\nSeleccione una opción: ").strip()
            
            if opcion == '0':
                print("\n👋 ¡Hasta luego!")
                break
            elif opcion == '1':
                listar_empresas(empresas)
            elif opcion == '2':
                buscar_por_nombre(empresas)
            elif opcion == '3':
                filtrar_por_sector(empresas)
            elif opcion == '4':
                mostrar_estadisticas(empresas)
            elif opcion == '5':
                buscar_por_pagina(empresas)
            else:
                print("\n❌ Opción inválida")
        
        except KeyboardInterrupt:
            print("\n\n👋 ¡Hasta luego!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()

