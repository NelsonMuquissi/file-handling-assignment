def ler_arquivo_usuario():
    nome_arquivo = input("Digite o nome do arquivo que deseja abrir: ")

    try:
        with open(nome_arquivo, "r", encoding="utf-8") as f:
            conteudo = f.read()
            print("\n--- Conteúdo do Arquivo ---")
            print(conteudo)
    except FileNotFoundError:
        print("Erro: o arquivo não existe.")
    except PermissionError:
        print("Erro: você não tem permissão para acessar este arquivo.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

ler_arquivo_usuario()
