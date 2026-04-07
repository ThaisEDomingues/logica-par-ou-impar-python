#Criando variaveis para o jogo
jogador1 = int(input('Informe um numero: '))
jogador2 = int(input('Informe um numero: '))

#Operadores matematicos
# soma 1+1=2
#incremento +=  ex idade +=1 - variavel idade incrementa 1
#decremento -=  ex idade -=1 - variavel idade decrementa 1 
#multiplicacao *
#divisao /   ex 3/2=1.5
#modulo %  ex 3%2 = 1 ele traz o resto da divisao
#igual ==
#diferente !=

numero = jogador1 + jogador2

#logica - if e else
if numero % 2 != 0:
   print('Impar ganhou.')
else:
   print('Par ganhou.')
    
  