import time
import random
import string

# Decorador para medir o tempo de execução das funções
def medir_tempo(func):
    def wrapper(*args, **kwargs):
        inicio = time.perf_counter()
        resultado = func(*args, **kwargs)
        fim = time.perf_counter()

        print(f"{func.__name__} -> {fim - inicio:.6f}s")
        return resultado

    return wrapper

# Busca Boyer-Moore-Horspool
@medir_tempo
def bmh_search(text: str, pattern: str) -> int:
    bad_match_table: dict[str, int] = {}

    for i, character in enumerate(pattern[:-1]):
        bad_match_table[character] = len(pattern) - i - 1

    default_step: int = len(pattern) - 1

    character_idx: int = len(pattern) - 1
    current_character: int = 0

    while character_idx < len(text):
        step: int = 0
        current_character = character_idx

        for i in range(len(pattern) - 1, -1, -1):

            if text[current_character] != pattern[i]:
                step = bad_match_table.get(text[current_character], default_step)
                break

            current_character -= 1

        if step == 0:
            return current_character + 1

        character_idx += step

    return -1

# Busca linear
@medir_tempo
def linear_search(text: str, pattern: str) -> int:
    n = len(text)
    m = len(pattern)

    for i in range(n - m + 1):
        match = True

        for j in range(m):
            if text[i + j] != pattern[j]:
                match = False
                break

        if match:
            return i

    return -1


# Gerar texto aleatório
def generate_text(size):
    letters = string.ascii_lowercase + " "
    return "".join(random.choice(letters) for _ in range(size))


if __name__ == "__main__":

    pattern = "baianinhodemaua"
    sizes = [500, 1000, 1500, 2000, 3000]

    seed = 412
    random.seed(seed)
    print(f"Seed Usada: {seed}")

    for size in sizes:
        print(f"\nTexto com {size} caracteres")

        # gera um texto aleatório
        text = generate_text(size)

        # insere o padrão em uma posição aleatória do texto
        pos = random.randint(0, size - len(pattern))
        text = text[:pos] + pattern + text[pos + len(pattern):]

        # realiza as buscas e imprime os resultados
        r1 = bmh_search(text, pattern)
        r2 = linear_search(text, pattern)

        print("Resultado BMH:", r1)
        print("Resultado Linear:", r2)