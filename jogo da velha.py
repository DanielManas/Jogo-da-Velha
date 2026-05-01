
print("Bem vindo ao jogo da velha!!")
print("Escolha o numero de 1 a 9 e assim será o jogo")
print("A tabela é organizada assim: ")


base = ['1','2','3','4','5','6','7','8','9']
jogo = ['','','','','','','','','',]

def mostrar_jogo(tabela):
    print('\t' + tabela[0] + '\t' + '|' + '\t' + tabela[1] + '\t' + '|' + '\t' + tabela[2])
    print("————————" + ' ' + "———————" + ' ' + "———————")
    print('\t' + tabela[3] + '\t' + '|' + '\t' + tabela[4] + '\t' + '|' + '\t' + tabela[5])
    print("————————" + ' ' + "———————" + ' ' + "———————")
    print('\t' + tabela[6] + '\t' + '|' + '\t' + tabela[7] + '\t' + '|' + '\t' + tabela[8])

def decidir_letra():
    jogador1 = ' '
    while jogador1 != 'X' and jogador1 != 'O':
        jogador1 = input("Jogador 1 quer ser X ou O: ").upper()
        if jogador1 != 'X' and jogador1 != 'O':
            print("Opção inválida, tente de novo")
    return jogador1

def jogada_X():    
    print("Vez de X jogar")
    deci = -2
    while deci < 0 or deci > 8 or jogo[deci] == 'X' or jogo[deci] == 'O':
        deci = int(input("Qual celula quer jogar: ")) - 1
        if deci < 0 or deci > 8 or jogo[deci] == 'X' or jogo[deci] == 'O':
            print("Opção Inválida!")
    jogo[deci] = 'X'

def jogada_O():
    print("Vez de O jogar")
    deci = -2
    while deci < 0 or deci > 8 or jogo[deci] == 'X' or jogo[deci] == 'O':
        deci = int(input("Qual celula quer jogar: ")) - 1
        if deci < 0 or deci > 8 or jogo[deci] == 'X' or jogo[deci] == 'O':
            print("Opção Inválida!")
    jogo[deci] = 'O'

def ganhar():
    #horizontal
    if   jogo[0] == jogo[1] == jogo[2] == 'X' :
        print("X Ganhou")
        return True
    elif jogo[0] == jogo[1] == jogo[2] == 'O':
        print("O Ganhou")
        return True
        
    elif jogo[3] == jogo[4] == jogo[5] == 'X':
        print("X Ganhou")
        return True
    elif jogo[3] == jogo[4] == jogo[5] == 'O':
        print("O Ganhou")
        return True
        
    elif jogo[6] == jogo[7] == jogo[8] == 'X':
        print("X Ganhou")
        return True
    elif jogo[6] == jogo[7] == jogo[8] == 'O':
        print("O Ganhou")
        return True
    
    #vertical
    elif jogo[0] == jogo[3] == jogo[6] == 'X':
        print("X Ganhou")
        return True
    elif jogo[0] == jogo[3] == jogo[6] == 'O':
        print("O Ganhou")
        return True
         
    elif jogo[1] == jogo[4] == jogo[7] == 'X':
        print("X Ganhou")
        return True
    elif jogo[1] == jogo[4] == jogo[7] == 'O':
        print("O Ganhou")
        return True
     
    elif jogo[2] == jogo[5] == jogo[8] == 'X':
        print("X Ganhou")
        return True
    elif jogo[2] == jogo[5] == jogo[8] == 'O':
        print("O Ganhou")
        return True
    #cruz
    elif jogo[0] == jogo[4] == jogo[8] == 'X':
        print("X Ganhou")
        return True
    elif jogo[0] == jogo[4] == jogo[8] == 'O':
        print("O Ganhou")
        return True
    
    elif jogo[2] == jogo[4] == jogo[6] == 'X':
        print("X Ganhou")
        return True
    elif jogo[2] == jogo[4] == jogo[6] == 'O':
        print("O Ganhou")
        return True
        
    else:
        return False

def main():
    mostrar_jogo(base)
    print()
    decisao = decidir_letra()
    print("------------------------------------------")
    if decisao == 'X':
        while ganhar() == False:
              
              jogada_X()
              mostrar_jogo(jogo) 
              print("------------------------------------------")
              
              jogada_O()
              mostrar_jogo(jogo) 
              print("------------------------------------------")
              
              jogada_X()
              mostrar_jogo(jogo)
              print("------------------------------------------")
              
              jogada_O()
              mostrar_jogo(jogo)
              print("------------------------------------------")
              
              jogada_X()
              mostrar_jogo(jogo)
              if ganhar() == True:
                break
              print("------------------------------------------")
              
              jogada_O()
              mostrar_jogo(jogo)
              if ganhar() == True:
                  break
              print("------------------------------------------")
              
              jogada_X()
              mostrar_jogo(jogo)
              if ganhar() == True:
                break
              print("------------------------------------------")
              
              jogada_O()
              mostrar_jogo(jogo)
              if ganhar() == True:
                  break
              print("------------------------------------------")
              
              jogada_X()
              mostrar_jogo(jogo)
              if ganhar() == True:
                  break
              if ganhar() == False:
                  print("Deu Velha")
                  break
        
    if decisao == 'O':
        while ganhar() == False:
          
            jogada_O()
            mostrar_jogo(jogo)
            print("------------------------------------------")
            
            jogada_X()
            mostrar_jogo(jogo)
            print("------------------------------------------")
            
            jogada_O()
            mostrar_jogo(jogo)
            print("------------------------------------------")
            
            jogada_X()
            mostrar_jogo(jogo)
            print("------------------------------------------")
            
            jogada_O()
            mostrar_jogo(jogo)
            if ganhar() == True:
              break
            print("------------------------------------------")
            
            jogada_X()
            mostrar_jogo(jogo)
            if ganhar() == True:
             break
            print("------------------------------------------")
            
            jogada_O()
            mostrar_jogo(jogo)
            if ganhar() == True:
              break
            print("------------------------------------------")
            
            jogada_X()
            mostrar_jogo(jogo)
            if ganhar() == True:
             break
            print("------------------------------------------")
            
            jogada_O()
            mostrar_jogo(jogo)
            if ganhar() == True:
             break
            if ganhar() == False:
                print("Deu Velha")
                break

main()


