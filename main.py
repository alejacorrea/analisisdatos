import pandas as pd
import numpy as np

# Creación de nuestro ÚNICO dataframe principal de trabajo
datos_ventas = {
    'id_venta': [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115],
    'sucursal': ['Norte', 'Sur', 'Centro', 'Norte', 'Centro', 'Sur', 'Norte', 'Sur', 'Centro', 'Norte', 'Sur', 'Centro', 'Norte', 'Norte', 'Sur'],
    'producto': ['Laptop', 'Mouse', 'Teclado', 'Laptop', 'Monitor', 'Teclado', 'Mouse', 'Monitor', 'Laptop', 'Mouse', 'Teclado', 'Monitor', 'Laptop', 'Monitor', 'Teclado'],
    'cantidad': [2, np.nan, 5, 1, 2, 4, np.nan, 3, 2, 5, 3, np.nan, 4, 1, 2],
    'precio_base': ['1200.50', '25.00', '45.00', '1200.50', '250.00', '45.00', '25.00', '250.00', '1200.50', '25.00', '45.00', '250.00', '1200.50', '250.00', '45.00'],
    'categoria': ['Computación', 'Accesorios', 'Accesorios', 'Computación', 'Periféricos', 'Accesorios', 'Accesorios', 'Periféricos', 'Computación', 'Accesorios', 'Accesorios', 'Periféricos', 'Computación', 'Periféricos', 'Accesorios'],
    'columna_basura': ['x', 'y', 'z', 'w', 'a', 'b', 'c', 'x', 'y', 'z', 'a', 'b', 'c', 'w', 'x']
}

df_ventas = pd.DataFrame(datos_ventas)

# Reto 1
# Limpieza de datos

# Eliminamos la columna columna_basura que no aporta valor
df = df_ventas.drop(columns=['columna_basura'], errors='ignore') 

# Renombrar Columnas
# Cambiar nombre de la columna precio_base a precio_unitario
df = df.rename(columns={'precio_base': 'precio_unitario'})

# Ordenar los datos
# Ordenar el DF por la columna id_venta de forma descendente
df = df.sort_values(by='id_venta', ascending=False)

print(df)

# Reto 2
# Sondeo de Datos

# Valores unicos
# Mostrar cuales son los nombres especificos de las sucursales unicas donde se registraron ventas. Luego el total numerico de productos estadisiticamente distintos que tiene nuestro inventario.
sucursales_unicas = df['sucursal'].unique()
total_productos_distintos = df['producto'].nunique()

print("Sucursales únicas:", sucursales_unicas)
print("Total de productos distintos:", total_productos_distintos)

# Frecuencia
# Utilizar el metodo value_counts() sobre la columna producto para descubrir cual es el articulo que aparece en mas registros de ventas
articulo_mas_vendido = df['producto'].value_counts().index[0]
print("Artículo más vendido:", articulo_mas_vendido)

# Reto 3
# Limpieza de datos profunda 

# Manejo de nulos fillna
# Rellenar los valores nulos de la columna cantidad con el numero 1, asumiendo como regla de negocio que si se registro una venta sin estipular cantidad, represento almenos una venta de un articulo.
df['cantidad'] = df['cantidad'].fillna(1)
print(df)

# Conversion de tipos astype
# Insprecciona df_ventas.type y veras que precio_unitario (antes precio_base) es un tipo de dato object, efectua una coercion para convertir una columna de tipo dato decimal numerico float
df['precio_unitario'] = df['precio_unitario'].astype(float)
print(df.dtypes)

# Convertir columna sucursal a tipo de dato category para optimizar el rendimiento de memoria
df['sucursal'] = df['sucursal'].astype('category')
print(df.dtypes)

# Reto 4
# Filtrado inteligente

# Flitro basico (Operadores de comparacion)
# Crear una mascara booleana o filtro directo para obtener solo aquellas transacciones donde el precio_unitario sea mayor a 150.0. Guarda esto en una variable llamada ventas_fuertes muestrala
ventas_fuertes = df[df['precio_unitario'] > 150.0]
print(ventas_fuertes)

# Filtro combinado (Operadores logicos)
# Buscar las ventas que ocurrieron en la sucursal norte y cuya cantidad comprada (cantidad) sea mayor o igual a 2. Recuerda usar parentesis alrededor de cada condicion.
filtro_norte_cantidad = df[(df['sucursal'] == 'Norte') & (df['cantidad'] >= 2)]
print(filtro_norte_cantidad)


# Reto 5
# Inteligencia de datos

# Creacion de Metricas
# Generar una nueva columna en el DF llamada total_venta. Esta sera el resultado de la multiplicacion entre cantidad y precio_unitario.
df['total_venta'] = df['cantidad'] * df['precio_unitario']
print(df)

# Agrupacion (groupby y agg) 
# Agrupa tu DF usando la columna sucursal. Para todas las sucursales, halla simultaneamente la suma (sum) y el promedio (mean) partiendo de tu nueva columna total_venta. Guarda esto en una variable llamada resumen_sucursal y muestrala.
resumen_sucursal = df.groupby('sucursal')['total_venta'].agg(['sum', 'mean'])
print(resumen_sucursal)

# Fusion de tablas (merge)

df_presupuestos = pd.DataFrame({
    'categoria': ['Computación', 'Accesorios', 'Periféricos'],
    'presupuesto_marketing': [5000, 1500, 2000]
})

# Ejecutarlo
print(df_presupuestos)

# Realizar un cruce (merge) con una union tipo how='left' para integrar estadisticamente tu Df principal de ventas (df_ventas) con el de (df_presupuestos) tomando la columna categoria como puente o llave. Imprimir recuadro de resultados integrados.
df_integrado = pd.merge(df, df_presupuestos, on='categoria', how='left')
print(df_integrado)




