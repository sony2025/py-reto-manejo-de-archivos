# Sistema de Gestión de Gastos Mensuales 🏦

Un sistema completo de gestión de gastos personales desarrollado en Python que permite registrar, visualizar y analizar gastos mensuales mediante archivos de texto.

## 🚀 Características

- ✅ **Registro de gastos** con validación numérica robusta
- 📊 **Visualización** de gastos con formato tabular
- 🧮 **Cálculos estadísticos** (total, promedio, máximo, mínimo)
- 🗑️ **Eliminación** de gastos específicos
- 🔍 **Búsqueda** por rango de valores
- 💰 **Precisión monetaria** usando Decimal
- 📝 **Descripciones** opcionales para cada gasto
- ⏰ **Timestamps** automáticos
- 🎨 **Interfaz** con emojis y colores

## 📋 Requisitos

- Python 3.6+
- Módulos estándar: `decimal`, `datetime`, `os`

## 🛠️ Instalación

1. **Clona el repositorio:**
```bash
git clone https://github.com/tu-usuario/py-reto-manejo-de-archivos.git
cd py-reto-manejo-de-archivos
```

2. **Ejecuta el programa:**
```bash
python reto-manejo-de-archivos.py
```

## 📖 Uso

### Menú Principal
```
📋 === MENÚ PRINCIPAL ===
1. 💰 Registrar Nuevo Gasto
2. 📊 Mostrar Gastos Registrados
3. 🧮 Calcular Total y Estadísticas
4. 🗑️  Eliminar Gasto Específico
5. 🔍 Buscar Gastos por Rango
6. 🚪 Salir del Programa
```

### Funcionalidades

#### 1. Registrar Gastos
- Validación automática de números
- Soporte para formatos: `150.50`, `$150.50`, `150,50`
- Descripción opcional
- Timestamp automático

#### 2. Mostrar Gastos
- Lista numerada con formato tabular
- Total automático
- Información completa (monto, descripción, fecha)

#### 3. Estadísticas
- Total de gastos
- Promedio
- Gasto máximo y mínimo
- Cantidad de registros

#### 4. Eliminar Gastos
- Selección por número
- Confirmación antes de eliminar
- Actualización automática del archivo

#### 5. Búsqueda por Rango
- Filtrar gastos entre valores específicos
- Estadísticas del rango seleccionado

## 🏗️ Estructura del Proyecto

```
py-reto-manejo-de-archivos/
├── reto-manejo-de-archivos.py  # Código principal
├── gastos_mensuales.txt        # Archivo de datos (auto-generado)
└── README.md                   # Documentación
```

## 💾 Formato de Datos

Los gastos se almacenan en `gastos_mensuales.txt` con el formato:
```
monto|descripción|fecha
```

Ejemplo:
```
150.50|Supermercado|2026-01-08 14:30:25
75.00|Gasolina|2026-01-08 15:45:10
```

## 🔧 Mejoras Implementadas

### Versión Original vs. Mejorada

| Característica | Original | Mejorada |
|----------------|----------|----------|
| Validación de entrada | ❌ No | ✅ Robusta |
| Precisión monetaria | ❌ float | ✅ Decimal |
| Manejo de errores | ❌ Básico | ✅ Completo |
| Funcionalidades | ❌ 3 básicas | ✅ 5 avanzadas |
| Interfaz de usuario | ❌ Simple | ✅ Intuitiva |
| Formato de datos | ❌ Solo monto | ✅ Estructura completa |

### Características Técnicas

- **Validación de entrada**: Función `validar_entrada_numerica()` que maneja múltiples formatos
- **Precisión decimal**: Uso de `Decimal` para evitar errores de punto flotante
- **Manejo de archivos**: Context managers y encoding UTF-8
- **Gestión de errores**: Try-catch específicos para cada tipo de error
- **Formato consistente**: Estructura de datos separada por pipes (|)

## 🐛 Manejo de Errores

El sistema maneja elegantemente:
- Entradas no numéricas
- Valores negativos
- Archivos inexistentes
- Datos corruptos
- Errores de E/O

## 🤝 Contribuciones

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agrega nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.

## 📞 Contacto

- **Autor**: [Tu nombre]
- **Email**: [tu-email@ejemplo.com]
- **GitHub**: [tu-usuario](https://github.com/tu-usuario)

## 📚 Aprendizajes

Este proyecto demuestra:
- Manejo de archivos en Python
- Validación de datos de entrada
- Manejo de excepciones
- Uso de módulos estándar
- Diseño de interfaces de usuario en consola
- Buenas prácticas de programación

---
⭐ Si este proyecto te fue útil, ¡no olvides darle una estrella en GitHub!