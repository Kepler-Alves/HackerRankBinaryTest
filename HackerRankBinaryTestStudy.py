def minMoves(arr):
    swaps_zero_right = 0
    ones_right = 0

    for x in reversed(arr):
        if x == 1:
            ones_right += 1
        else:
            swaps_zero_right += ones_right


    swaps_one_right = 0
    zeros_right = 0

    for x in reversed(arr):
        if x == 0:
            zeros_right += 1
        else:
            swaps_one_right += zeros_right


    return min(swaps_zero_right, swaps_one_right)


# =============================
# TESTES LOCAIS
# =============================

test_cases = [
    ([1,1,1,1,0,0,0,0], 0),
    ([1,1,1,1,0,1,0,1], 3),
    ([0,0,0,0,1,1,1,1], 0),
    ([1,0,1,0,1,0], 3),
    ([0,1,0,1,0,1], 3),
    ([1], 0),
    ([0], 0),
    ([], 0),
]

print("==== INICIANDO TESTES ====\n")

for i, (arr, expected) in enumerate(test_cases):
    result = minMoves(arr)

    if result == expected:
        print(f"Teste {i+1}: PASSOU ✅  -> resultado={result}")
    else:
        print(f"Teste {i+1}: FALHOU ❌ -> resultado={result}, esperado={expected}")

print("\n==== TESTES FINALIZADOS ====")