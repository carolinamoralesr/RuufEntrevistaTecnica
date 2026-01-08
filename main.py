from typing import List, Tuple, Dict
import json


def calculate_panels(panel_width: int, panel_height: int, 
                    roof_width: int, roof_height: int) -> int:
    
    # Implementa acá tu solución
    
    # Función auxiliar para calcular una estrategia específica de llenado
    def _solve_strategy(p_w, p_h, r_w, r_h):
        # 1. Llenar el bloque principal
        main_cols = r_w // p_w
        main_rows = r_h // p_h
        main_block_count = main_cols * main_rows

        # 2. Estrategia A: Llenar el sobrante a la DERECHA con paneles rotados
        rem_x = r_w % p_w
        strip_right_count = (rem_x // p_h) * (r_h // p_w)
        total_strategy_a = main_block_count + strip_right_count

        # 3. Estrategia B: Llenar el sobrante ABAJO con paneles rotados
        rem_y = r_h % p_h
        strip_bottom_count = (r_w // p_h) * (rem_y // p_w)
        total_strategy_b = main_block_count + strip_bottom_count

        return max(total_strategy_a, total_strategy_b)

    # Caso 1: Orientación original (vertical/horizontal según venga)
    max_case_1 = _solve_strategy(panel_width, panel_height, roof_width, roof_height)

    # Caso 2: Orientación rotada 90 grados desde el inicio
    max_case_2 = _solve_strategy(panel_height, panel_width, roof_width, roof_height)

    return max(max_case_1, max_case_2)
    
    # --- FIN DE LA SOLUCIÓN ---


def run_tests() -> None:
    with open('test_cases.json', 'r') as f:
        data = json.load(f)
        test_cases: List[Dict[str, int]] = [
            {
                "panel_w": test["panelW"],
                "panel_h": test["panelH"],
                "roof_w": test["roofW"],
                "roof_h": test["roofH"],
                "expected": test["expected"]
            }
            for test in data["testCases"]
        ]
    
    print("Corriendo tests:")
    print("-------------------")
    
    for i, test in enumerate(test_cases, 1):
        result = calculate_panels(
            test["panel_w"], test["panel_h"], 
            test["roof_w"], test["roof_h"]
        )
        passed = result == test["expected"]
        
        print(f"Test {i}:")
        print(f"  Panels: {test['panel_w']}x{test['panel_h']}, "
              f"Roof: {test['roof_w']}x{test['roof_h']}")
        print(f"  Expected: {test['expected']}, Got: {result}")
        print(f"  Status: {'✅ PASSED' if passed else '❌ FAILED'}\n")


def main() -> None:
    print("🐕 Wuuf wuuf wuuf 🐕")
    print("================================\n")
    
    run_tests()


if __name__ == "__main__":
    main()
