"""
Reto: Manejo de Archivos - Sistema de Gestión de Gastos Mensuales
===============================================================

Este programa permite realizar un registro mensual de gastos en un archivo .txt
con las siguientes funcionalidades:
- Registrar gastos con validación numérica
- Mostrar todos los gastos registrados
- Calcular el total de gastos
- Eliminar gastos específicos
- Buscar gastos por rango de valores

Mejoras implementadas:
- Validación de entrada numérica
- Uso de Decimal para precisión monetaria
- Manejo robusto de errores
- Formato consistente de datos
- Funcionalidades adicionales

Autor: [Tu nombre]
Fecha: Enero 2026
"""

from decimal import Decimal, InvalidOperation
from datetime import datetime
import os

def validar_entrada_numerica(valor):
    """
    Valida que la entrada sea un número decimal válido.
    
    Args:
        valor (str): Valor a validar
        
    Returns:
        Decimal: Valor decimal válido
        None: Si el valor no es válido
    """
    try:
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

def registrar_gasto(archivo, descripcion=None):
    """
    Registra un nuevo gasto en el archivo con validación.
    
    Args:
        archivo (str): Nombre del archivo
        descripcion (str, optional): Descripción opcional del gasto
    """
    while True:
        gasto_input = input("💰 Ingresa el monto del gasto (ej: 150.50): $")
        gasto_decimal = validar_entrada_numerica(gasto_input)
        
        if gasto_decimal is not None:
            break
        print("⚠️  Inténtalo de nuevo.")
    
    # Solicitar descripción opcional
    if descripcion is None:
        descripcion = input("📝 Descripción del gasto (opcional): ").strip()
    
    # Crear timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Formato: monto|descripcion|fecha
    linea = f"{gasto_decimal}"
    if descripcion:
        linea += f"|{descripcion}"
    linea += f"|{timestamp}\n"
    
    try:
        with open(archivo, 'a', encoding='utf-8') as f:
            f.write(linea)
        print(f"✅ Gasto de ${gasto_decimal} registrado exitosamente.")
    except IOError as e:
        print(f"❌ Error al escribir en el archivo: {e}")

def mostrar_gastos(archivo):
    """
    Muestra todos los gastos registrados con formato mejorado.
    
    Args:
        archivo (str): Nombre del archivo
    """
    try:
        if not os.path.exists(archivo):
            print("📂 No hay gastos registrados aún.")
            return
            
        with open(archivo, 'r', encoding='utf-8') as f:
            lineas = f.readlines()
            
        if not lineas:
            print("📂 No hay gastos registrados.")
            return
        
        print("\n📊 === GASTOS REGISTRADOS ===")
        print("-" * 60)
        
        total = Decimal('0')
        for i, linea in enumerate(lineas, 1):
            partes = linea.strip().split('|')
            monto = Decimal(partes[0])
            descripcion = partes[1] if len(partes) > 1 and partes[1] else "Sin descripción"
            fecha = partes[2] if len(partes) > 2 else "Fecha no disponible"
            
            print(f"{i:2d}. ${monto:>8.2f} | {descripcion:<20} | {fecha}")
            total += monto
        
        print("-" * 60)
        print(f"💰 TOTAL: ${total:.2f}")
        
    except FileNotFoundError:
        print("📂 No se encontró el archivo de gastos.")
    except Exception as e:
        print(f"❌ Error al leer el archivo: {e}")

def calcular_total_gastos(archivo):
    """
    Calcula y muestra el total de gastos con estadísticas adicionales.
    
    Args:
        archivo (str): Nombre del archivo
    """
    try:
        if not os.path.exists(archivo):
            print("📂 No hay gastos registrados para calcular.")
            return
            
        with open(archivo, 'r', encoding='utf-8') as f:
            lineas = f.readlines()
        
        if not lineas:
            print("📂 No hay gastos registrados.")
            return
        
        gastos = []
        total = Decimal('0')
        
        for linea in lineas:
            partes = linea.strip().split('|')
            try:
                monto = Decimal(partes[0])
                gastos.append(monto)
                total += monto
            except (InvalidOperation, IndexError):
                print(f"⚠️  Línea con formato inválido ignorada: {linea.strip()}")
        
        if gastos:
            promedio = total / len(gastos)
            maximo = max(gastos)
            minimo = min(gastos)
            
            print("\n📊 === RESUMEN FINANCIERO ===")
            print(f"💰 Total de gastos: ${total:.2f}")
            print(f"📈 Promedio: ${promedio:.2f}")
            print(f"⬆️  Gasto máximo: ${maximo:.2f}")
            print(f"⬇️  Gasto mínimo: ${minimo:.2f}")
            print(f"📝 Cantidad de gastos: {len(gastos)}")
        
    except Exception as e:
        print(f"❌ Error al calcular gastos: {e}")

def eliminar_gasto(archivo):
    """
    Elimina un gasto específico por su número de línea.
    
    Args:
        archivo (str): Nombre del archivo
    """
    try:
        if not os.path.exists(archivo):
            print("📂 No hay gastos registrados.")
            return
            
        with open(archivo, 'r', encoding='utf-8') as f:
            lineas = f.readlines()
        
        if not lineas:
            print("📂 No hay gastos para eliminar.")
            return
        
        # Mostrar gastos con números
        print("\n📊 === GASTOS REGISTRADOS ===")
        for i, linea in enumerate(lineas, 1):
            partes = linea.strip().split('|')
            monto = Decimal(partes[0])
            descripcion = partes[1] if len(partes) > 1 and partes[1] else "Sin descripción"
            print(f"{i:2d}. ${monto:>8.2f} | {descripcion}")
        
        while True:
            try:
                num_gasto = int(input(f"\n🗑️  Ingresa el número del gasto a eliminar (1-{len(lineas)}): "))
                if 1 <= num_gasto <= len(lineas):
                    break
                print(f"❌ Número inválido. Debe estar entre 1 y {len(lineas)}")
            except ValueError:
                print("❌ Por favor, ingresa un número válido.")
        
        # Confirmar eliminación
        gasto_eliminar = lineas[num_gasto - 1].strip().split('|')
        monto = Decimal(gasto_eliminar[0])
        descripcion = gasto_eliminar[1] if len(gasto_eliminar) > 1 and gasto_eliminar[1] else "Sin descripción"
        
        confirmacion = input(f"¿Confirmas eliminar el gasto ${monto:.2f} - {descripcion}? (s/n): ")
        
        if confirmacion.lower() in ['s', 'sí', 'si', 'yes', 'y']:
            # Eliminar la línea
            del lineas[num_gasto - 1]
            
            # Reescribir archivo
            with open(archivo, 'w', encoding='utf-8') as f:
                f.writelines(lineas)
            
            print(f"✅ Gasto eliminado exitosamente.")
        else:
            print("❌ Eliminación cancelada.")
            
    except Exception as e:
        print(f"❌ Error al eliminar gasto: {e}")

def buscar_gastos_por_rango(archivo):
    """
    Busca gastos dentro de un rango de valores específico.
    
    Args:
        archivo (str): Nombre del archivo
    """
    try:
        if not os.path.exists(archivo):
            print("📂 No hay gastos registrados.")
            return
            
        # Solicitar rango
        print("🔍 Buscar gastos por rango de valores")
        
        while True:
            min_input = input("💰 Valor mínimo: $")
            valor_min = validar_entrada_numerica(min_input)
            if valor_min is not None:
                break
        
        while True:
            max_input = input("💰 Valor máximo: $")
            valor_max = validar_entrada_numerica(max_input)
            if valor_max is not None and valor_max >= valor_min:
                break
            if valor_max is not None:
                print("❌ El valor máximo debe ser mayor o igual al mínimo.")
        
        with open(archivo, 'r', encoding='utf-8') as f:
            lineas = f.readlines()
        
        gastos_encontrados = []
        for i, linea in enumerate(lineas, 1):
            partes = linea.strip().split('|')
            try:
                monto = Decimal(partes[0])
                if valor_min <= monto <= valor_max:
                    descripcion = partes[1] if len(partes) > 1 and partes[1] else "Sin descripción"
                    fecha = partes[2] if len(partes) > 2 else "Fecha no disponible"
                    gastos_encontrados.append((i, monto, descripcion, fecha))
            except (InvalidOperation, IndexError):
                continue
        
        if gastos_encontrados:
            print(f"\n🔍 === GASTOS ENTRE ${valor_min:.2f} Y ${valor_max:.2f} ===")
            print("-" * 60)
            total_rango = Decimal('0')
            
            for num, monto, descripcion, fecha in gastos_encontrados:
                print(f"{num:2d}. ${monto:>8.2f} | {descripcion:<20} | {fecha}")
                total_rango += monto
            
            print("-" * 60)
            print(f"💰 TOTAL EN RANGO: ${total_rango:.2f}")
            print(f"📝 GASTOS ENCONTRADOS: {len(gastos_encontrados)}")
        else:
            print(f"🔍 No se encontraron gastos entre ${valor_min:.2f} y ${valor_max:.2f}")
            
    except Exception as e:
        print(f"❌ Error en la búsqueda: {e}")
def main():
    """
    Función principal que controla el menú interactivo del programa.
    """
    archivo = "gastos_mensuales.txt"
    
    print("🏦 === SISTEMA DE GESTIÓN DE GASTOS MENSUALES ===")
    print("Versión 2.0 - Mejorada con validaciones y nuevas funciones\n")
    
    while True:
        print("\n📋 === MENÚ PRINCIPAL ===")
        print("1. 💰 Registrar Nuevo Gasto")
        print("2. 📊 Mostrar Gastos Registrados")
        print("3. 🧮 Calcular Total y Estadísticas")
        print("4. 🗑️  Eliminar Gasto Específico")
        print("5. 🔍 Buscar Gastos por Rango")
        print("6. 🚪 Salir del Programa")
        
        opcion = input("\n👉 Selecciona una opción (1-6): ").strip()
        
        if opcion == '1':
            registrar_gasto(archivo)
        elif opcion == '2':
            mostrar_gastos(archivo)
        elif opcion == '3':
            calcular_total_gastos(archivo)
        elif opcion == '4':
            eliminar_gasto(archivo)
        elif opcion == '5':
            buscar_gastos_por_rango(archivo)
        elif opcion == '6':
            print("🚪 Saliendo del programa... ¡Hasta luego!")
            break
        else:
            print("❌ Opción no válida. Por favor, selecciona una opción del 1 al 6.")
            
        # Pausa opcional para mejor UX
        input("\n⏸️  Presiona Enter para continuar...")

if __name__ == "__main__":
    main()
    
    