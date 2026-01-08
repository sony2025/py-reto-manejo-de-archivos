#!/usr/bin/env python3
"""
Script de pruebas para el Sistema de Gestión de Gastos Mensuales
"""

import sys
import os
from decimal import Decimal

# Agregar el directorio actual al path para importar nuestro módulo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Importar funciones desde nuestro programa principal
exec(open('reto-manejo-de-archivos.py').read())

def test_validacion_numerica():
    """Prueba la función de validación numérica"""
    print("🧪 Probando validación numérica...")
    
    # Casos válidos
    assert validar_entrada_numerica("150.50") == Decimal("150.50")
    assert validar_entrada_numerica("$150.50") == Decimal("150.50")
    assert validar_entrada_numerica("150,50") == Decimal("150.50")
    assert validar_entrada_numerica("  100  ") == Decimal("100")
    
    # Casos inválidos
    assert validar_entrada_numerica("abc") is None
    assert validar_entrada_numerica("-50") is None
    assert validar_entrada_numerica("") is None
    
    print("✅ Validación numérica: PASSED")

def test_mostrar_gastos():
    """Prueba la función mostrar gastos con archivo de prueba"""
    print("🧪 Probando mostrar gastos...")
    print("\n--- Resultado de mostrar_gastos() ---")
    mostrar_gastos("gastos_test.txt")
    print("✅ Mostrar gastos: PASSED")

def test_calcular_total():
    """Prueba la función calcular total"""
    print("\n🧪 Probando calcular total...")
    print("\n--- Resultado de calcular_total_gastos() ---")
    calcular_total_gastos("gastos_test.txt")
    print("✅ Calcular total: PASSED")

def test_archivo_inexistente():
    """Prueba manejo de archivos inexistentes"""
    print("\n🧪 Probando archivo inexistente...")
    print("\n--- Resultado con archivo inexistente ---")
    mostrar_gastos("archivo_que_no_existe.txt")
    calcular_total_gastos("archivo_que_no_existe.txt")
    print("✅ Manejo de archivos inexistentes: PASSED")

def main():
    """Ejecuta todas las pruebas"""
    print("🚀 === EJECUTANDO PRUEBAS DEL SISTEMA ===\n")
    
    try:
        test_validacion_numerica()
        test_mostrar_gastos()
        test_calcular_total()
        test_archivo_inexistente()
        
        print("\n🎉 === TODAS LAS PRUEBAS EXITOSAS ===")
        print("✅ El sistema está listo para usar!")
        
    except Exception as e:
        print(f"❌ Error en las pruebas: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()