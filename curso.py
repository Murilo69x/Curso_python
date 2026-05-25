cor = (input("digite a cor do semaforo: "))
match cor:
  case "vermelho": 
    print("vermelho")
  case "laranja" :  
    print("laranja")
  case "verde" :
    print("verde")
  case _: 
    print("cor invalida")
