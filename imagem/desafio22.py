nome = input('digite seu nome: ')
print(nome.upper())
print(nome.lower())
print('Seu nome tem {} letras'.format(len(nome.replace(' ', ''))))
print('Seu primeiro nome é {} e tem {} letras'.format(nome.split()[0], len(nome.split()[0])))


