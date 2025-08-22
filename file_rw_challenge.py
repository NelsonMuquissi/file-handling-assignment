def modificar_conteudo(conteudo):
    # transforma todo o texto em letras maiúsculas
    return conteudo.upper()

try:
    with open("entrada.txt", "r", encoding="utf-8") as arquivo_entrada:
        dados = arquivo_entrada.read()

    dados_modificados = modificar_conteudo(dados)

    with open("saida.txt", "w", encoding="utf-8") as arquivo_saida:
        arquivo_saida.write(dados_modificados)

    print("Arquivo lido e modificado com sucesso!")

except FileNotFoundError:
    print("Erro: o arquivo 'entrada.txt' não foi encontrado.")
except IOError as erro:
    print(f"Erro de I/O: {erro}")
