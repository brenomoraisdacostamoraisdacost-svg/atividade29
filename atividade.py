# Simule um sistema que solicita uma senha e, em seguida, um código de verificação.
#  O login só deve ser autorizado se ambos estiverem corretos.
#  Caso contrário, exiba uma mensagem de erro.

senha_correta = "wellik"
codigo_correto = "1245"
senha = str(input("Digite a senha: "))
codigo = str(input("Digitr o codigo: "))
if senha == senha_correta and codigo == codigo_correto:
    print("Autorizado")
else:
    print("Senha ou codigo invalido")
    