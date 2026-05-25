# =====================================================================
# Nombre: Ana Maria Molina Barriga
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 4: Videoteca Digital
# =====================================================================

def obtener_titulos_filtrados(matriz_videoteca, umbral_calificacion, ano_limite):
  
    titulos_aprobados = []
    
    # revision de cada pelicula de la matriz
    for pelicula in matriz_videoteca:
        nombre = pelicula[0]
        ano = pelicula[1]
        calificacion = pelicula[2]
        
        # filtro de la nota y el año
        if calificacion >= umbral_calificacion and ano >= ano_limite:
            # lista que si es elegible
            titulos_aprobados.append(nombre)
            
    return titulos_aprobados

def main():
    print("=== BUSCADOR DE LA VIDEOTECA ===")
    
    # Las 7 peliculas con sus respectivos datos: título, año, calificación y género
    videoteca = [
        ["Chicas Pesadas", 2004, 7.1, "Comedia"],
        ["Titanic", 1997, 7.9, "Drama/Romance"],
        ["Interstellar", 2014, 8.7, "Ciencia Ficción"],
        ["¿Dónde están las rubias?", 2004, 5.7, "Comedia"],
        ["Una esposa de mentiras", 2011, 6.4, "Comedia Romántica"],
        ["Son como niños 2", 2013, 5.4, "Comedia"],
        ["Constantine", 2005, 7.0, "Fantasía/Acción"]
    ]
    
    # Solicitar al usuario los datos de busqueda 
    try:
        print("\nDefina los criterios de búsqueda:")
        umbral_calif = float(input("Ingrese el umbral mínimo de calificación (1-10): "))
        limite_ano = int(input("Ingrese el año límite (posterior o igual a): "))
        
        # Llamo a la funcion para que me traiga los resultados
        lista_resultados = obtener_titulos_filtrados(videoteca, umbral_calif, limite_ano)
        total_aprobados = len(lista_resultados) # Cuenta cuántos elementos tiene la lista
        
        # mostrar los resultados optenidos
        print("\n------------------------------------------------")
        print(f"RESULTADO: Se encontraron {total_aprobados} títulos que cumplen con los criterios.")
        print("------------------------------------------------")
        
        if total_aprobados > 0:
            print("Películas encontradas:")
            for titulo in lista_resultados:
                print(f" • {titulo}")
        else:
            print("Ninguna película de la videoteca cumple con ambos criterios.")
        print("------------------------------------------------")
        
    except ValueError:
        print("\n[Error]: Por favor, ingrese valores numéricos válidos para los umbrales.")

# Programa inicie
if __name__ == "__main__":
    main()