import sys
from functools import lru_cache

# Aumentamos el límite de recursión de Python.
# Como el algoritmo baja "piso por piso", un techo muy alto podría exceder el límite por defecto.
sys.setrecursionlimit(20000)

def calculate_triangle_panels(panel_w: int, panel_h: int, roof_base: int, roof_height: int) -> int:
    """
    BONUS 1: Calcula la cantidad máxima de paneles que caben en un techo triangular isósceles.
    
    Estrategia: Programación Dinámica (Recursividad + Memoización).
    En lugar de una fórmula cerrada, el algoritmo construye la solución "piso por piso",
    decidiendo en cada nivel si conviene poner una fila de paneles verticales u horizontales.
    """
    
    # @lru_cache es un decorador que "memoriza" los resultados.
    # Si la función ya calculó cuántos paneles caben desde la altura Y=50, 
    # no lo vuelve a calcular, lo saca de la memoria. Esto hace el código muchísimo más rápido.
    @lru_cache(maxsize=None)
    def solve(current_y):
        
        # --- CASO BASE ---
        # Si la altura actual (donde estamos tratando de poner paneles) 
        # ya superó o igualó la altura del techo, paramos.
        if current_y >= roof_height:
            return 0
        
        # --- OPCIÓN A: Intentar poner una fila de paneles con orientación ORIGINAL ---
        # Asumimos que la altura que ocupará esta fila es 'panel_h'
        count_option_a = 0
        
        # 1. Verificar si la fila cabe verticalmente (no se sale del pico del techo)
        if current_y + panel_h <= roof_height:
            # Calculamos la coordenada Y donde terminaría esta fila
            y_top = current_y + panel_h
            
            # 2. Calcular el ancho disponible en esa altura (GEOMETRÍA)
            # Usamos semejanza de triángulos: El ancho se reduce proporcionalmente a la altura.
            # Fórmula: Ancho_Disp = Base_Techo * (Altura_Restante / Altura_Total)
            available_width = roof_base * (roof_height - y_top) / roof_height
            
            # 3. Calcular cuántos paneles caben a lo ancho
            cols = int(available_width // panel_w)
            
            # 4. Si cabe al menos uno, sumamos y llamamos a la recursión para el siguiente nivel
            if cols > 0:
                count_option_a = cols + solve(y_top)
        
        # --- OPCIÓN B: Intentar poner una fila de paneles ROTADOS (90°) ---
        # Ahora la altura que ocupa la fila es 'panel_w' y el ancho de cada panel es 'panel_h'
        count_option_b = 0
        
        if current_y + panel_w <= roof_height:
            y_top = current_y + panel_w
            
            # Calculamos nuevamente el ancho disponible en esta nueva altura
            available_width = roof_base * (roof_height - y_top) / roof_height
            
            # Notar que dividimos por 'panel_h' porque los paneles están rotados a lo ancho
            cols = int(available_width // panel_h)
            
            if cols > 0:
                count_option_b = cols + solve(y_top)

        # --- DECISIÓN FINAL ---
        # Retornamos el mejor resultado entre haber elegido la Opción A o la Opción B para este piso.
        return max(count_option_a, count_option_b)

    # Iniciamos la recursión desde el suelo (altura 0)
    return solve(0)


# Bloque de prueba simple para verificar que funciona
if __name__ == "__main__":
    # Ejemplo: Panel 1x1 en Triángulo Base 4, Altura 4
    # Debería caber aprox 6 (3 abajo, 2 medio, 1 arriba)
    print(f"Test Bonus (Triángulo): {calculate_triangle_panels(1, 1, 4, 4)}")