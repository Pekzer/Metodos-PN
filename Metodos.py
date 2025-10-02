import numpy as np
import math
def funcion(x):
        #x=round(x, 10)
        valor= math.exp(x) - pow(x,2) + 1
        #valor= -1-math.cos(x)+math.exp(-x)+((1/2)*(x))
        return valor
'''try:
        return round(math.exp(x) - x**2 + 1, 10)  
    except OverflowError:
        return float('inf')'''
def func_deriv(x):
        valor=math.exp(x) - (2*x)
        #valor=math.sin(x)-math.exp(-x)+(1/2)
        return valor

def Bisseccion(a,b,e):
    if funcion(a)*funcion(b)>0:
        return ("No hay una raiz entre estos dos puntos")
    c=(a+b)/2
    t=1
    while abs(funcion(c))>e:
        if (funcion(a)*funcion(c))<0:
               b=c
        else:
             a=c
        c=(a+b)/2
        t=t+1
    print("El valor de c es: "+str(c)+"el algoritmo itero: "+str(t)+" veces.")
    print("Ya que f(c): "+str(funcion(c))+" es menor a e: "+str(e))

def Regula_Falsi(a,b,e):
    t=1
    
    c = (a*funcion(b)-b*funcion(a))/(funcion(b)-funcion(a))
    print("primer a: "+str(a)),print("primer b: "+str(b)),print("primer c: "+str(c))
    print("f(a):"+str(funcion(a))),print("f(c):"+str(funcion(c)))
    while abs(funcion(c))>e:
        
        if funcion(a)*funcion(c)<0:
            b=c
        else:
            a=c
        c=(a*funcion(b)-b*funcion(a))/(funcion(b)-funcion(a))
        t+=1
        print("Iteracion: "+str(t)),print("a: "+str(a))
        print("b: "+str(b)),print("c: "+str(c))
        print("f(a):"+str(funcion(a)))
        print("f(c):"+str(funcion(c)))
        
    return c

def RegulaFalsiMod(a,b,e):
    F=funcion(a)
    G=funcion(b)
    w=funcion(a)
    c=(a*funcion(b)-b*funcion(a))/(funcion(b)-funcion(a))
    print("primer a: "+str(a)),print("primer b: "+str(b)),print("primer c: "+str(c))
    print("f(a):"+str(funcion(a))),print("f(b):"+str(funcion(b))),print("f(c):"+str(funcion(c)))
    t=1
    while abs(funcion(c))>e:
        if funcion(a)*funcion(c)<0:
            b=c
            G=funcion(c)
            if w*G>0:
                F=F/2
        else:
            a=c
            F=funcion(c)
            if w*F>0:
                G=G/2
        w=funcion(c)
        c=((a*G)-(b*F))/(G-F)     
        t+=1
        print("Iteracion: "+str(t)),print("a: "+str(a))
        print("b: "+str(b)),print("c: "+str(c))
        print("f(a):"+str(funcion(a)))
        print("f(b):"+str(funcion(b)))
        print("f(c):"+str(funcion(c)))   

def Newton(x1,e):
    t=1
    while True:
        x = x1
        x1 = x - funcion(x)/func_deriv(x)
        print("Iteracion: "+str(t)),print("X es:"+str(x)),print("f(x) es:"+str(funcion(x)))
        print("X1 es:"+str(x1)),print("Modulo de x1-x es:"+str(x1-x)),print("-------------------")
        if abs(x1-x)<e:
            break
        t+=1
    print("valor final: "+str(x1))       


#Bisseccion(-2,-1,0.000001)
#Regula_Falsi(-2,-1,0.000001)
#RegulaFalsiMod(-2,-1,0.000001)
Newton(-1,0.000001)