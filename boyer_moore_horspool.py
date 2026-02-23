import time

def create_shift_table(pattern):
    """
    cria a tabela de deslocamento para o algoritmo
    """
    pattern_length = len(pattern)
    shift_table = {}
    
    # preenche a tabela com o deslocamento para cada caractere do padrão
    for i in range(pattern_length - 1):
        shift_table[pattern[i]] = pattern_length - 1 - i
        
    return shift_table

def boyer_moore_horspool(text, pattern):
    """
    executa a busca do padrão no texto usando Boyer-Moore-Horspool 
    e retorna uma lista com os índices de início onde o padrão foi encontrado.
    """
    n = len(text)
    m = len(pattern)
    
    if m == 0 or m > n:
        return []
        
    shift_table = create_shift_table(pattern)
    matches = []
    
    i = 0 
    
    while i <= n - m:
        j = m - 1 
        
        # compara o padrão com o texto da direita para a esquerda
        while j >= 0 and pattern[j] == text[i + j]:
            j -= 1
            
        if j < 0:
            # padrão encontrado
            matches.append(i)
            # deslocamento para continuar a busca
            if i + m < n:
                alignment_char = text[i + m - 1]
                i += shift_table.get(alignment_char, m)
            else:
                i += 1
        else:
            # ocorreu uma incompatibilidade
            alignment_char = text[i + m - 1]
            i += shift_table.get(alignment_char, m)
            
    return matches

def generate_lorem_ipsum(target_length):
    """
    gera um texto 'Lorem Ipsum' com o tamanho solicitado
    """
    base_lorem = (
        "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod "
        "tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, "
        "quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. "
        "Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu "
        "fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in "
        "culpa qui officia deserunt mollit anim id est laborum. "
    )
    
    multiplier = (target_length // len(base_lorem)) + 2
    long_text = base_lorem * multiplier
    
    return long_text[:target_length]

def main():
    sizes_list = [500, 1000, 1500, 2000, 3000]
    
    print("Busca de Padrões: Boyer-Moore-Horspool")
    
    while True:
        print("\nTamanhos de texto disponíveis (em caracteres):", sizes_list)
        print("\nDigite '0' para sair.")
        
        try:
            size = int(input("\nEscolha o tamanho do texto desejado: "))
        except ValueError:
            print("Erro! digite um número válido.")
            continue
            
        if size == 0:
            print("\nEncerrando o programa...")
            break
            
        if size not in sizes_list:
            print(f"Tamanho inválido! Escolha um dos seguintes: {sizes_list}")
            continue
            
        # gera o texto
        text = generate_lorem_ipsum(size)
        print(f"\n[Texto gerado com sucesso! Tamanho: {len(text)} caracteres]")
        print("-" * 50)
        # imprime um trecho do texto para visualização
        print(f"Trecho do texto: {text[:100]}...\n") 
        
        while True:
            pattern = input("\nDigite o padrão que deseja buscar (deixe em branco para trocar de texto): ")
            
            if not pattern:
                break
                
            start_time = time.time()

            results = boyer_moore_horspool(text, pattern)

            end_time = time.time()
            execution_time = end_time - start_time
            
            if results:
                print(f"\n-> Padrão '{pattern}' encontrado {len(results)} vez(es) no(s) índice(s): {results}\n")
            else:
                print(f"\n-> Padrão '{pattern}' não foi encontrado no texto atual.\n")
            
            print(f"Tempo de execução: {execution_time:.6f} segundos\n")

if __name__ == "__main__":
    main()