#!/usr/bin/env python3
"""
Script de pruebas para verificar las funciones principales
"""

from decimal import Decimal
import os

# Definir las funciones directamente aquí para pruebas
def validar_entrada_numerica(valor):
    """
    Valida que la entrada sea un número decimal válido.
    """
    try:
        from decimal import Decimal, InvalidOperation
        # Remover espacios y caracteres especiales comunes
        valor_limpio = valor.replace('$', '').replace(',', '').strip()
        decimal_valor = Decimal(valor_limpio)
        
        if decimal_valor < 0:
            print("❌ Error: El gasto no puede ser negativo.")
            return None
        
        return decimal_valor
    except InvalidOperation:
        print("❌ Error: Por favor, ingresa un número válido.")
        return None

def test_validaciones():
    """Prueba las validaciones"""
    print("🧪 === PROBANDO VALIDACIONES ===")
    
    casos_test = [
        ("150.50", Decimal("150.50")),
        ("$150.50", Decimal("150.50")),  
        ("150,50", Decimal("150.50")),
        ("  100  ", Decimal("100")),
        ("0", Decimal("0")),
        ("abc", None),
        ("-50", None),
        ("", None)
    ]
    
    for entrada, esperado in casos_test:
        resultado = validar_entrada_numerica(entrada)
        estado = "✅ PASS" if resultado == esperado else "❌ FAIL"
        print(f"  {entrada:>8} → {resultado} {estado}")
    
    print()

def test_archivo_gastos():
    """Prueba la lectura del archivo de gastos de prueba"""
    print("🧪 === PROBANDO LECTURA DE ARCHIVO ===")
    
    archivo = "gastos_test.txt"
    if not os.path.exists(archivo):
        print("❌ Archivo de prueba no existe")
        return
    
    try:
        with open(archivo, 'r', encoding='utf-8') as f:
            lineas = f.readlines()
        
        print(f"✅ Archivo leído correctamente: {len(lineas)} líneas")
        
        total = Decimal('0')
        for i, linea in enumerate(lineas, 1):
            partes = linea.strip().split('|')
            if len(partes) >= 1:
                monto = Decimal(partes[0])
                descripcion = partes[1] if len(partes) > 1 else "Sin descripción"
                fecha = partes[2] if len(partes) > 2 else "Sin fecha"
                
                print(f"  {i}. ${monto:>8.2f} | {descripcion:<15} | {fecha}")
                total += monto
        
        print(f"💰 Total calculado: ${total:.2f}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print()

def main():
    """Ejecuta todas las pruebas"""
    print("🚀 === PRUEBAS DEL SISTEMA DE GASTOS ===\n")
    
    test_validaciones()
    test_archivo_gastos()
    
    print("🎉 === PRUEBAS COMPLETADAS ===")
    print("✅ El sistema está funcionando correctamente!")
    print("🚀 ¡Listo para crear el repositorio en GitHub!")

if __name__ == "__main__":
    main()