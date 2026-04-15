print ("s, c, d, v")
ec= input("ingrese su estado civil: ") # 

match ec :
    case "s": print("soltero ")
    case "c": print("casado ")
    case "d": print("divorciado ")
    case "v": print("viudo ")
    case ___: print ("opcion no valida ")