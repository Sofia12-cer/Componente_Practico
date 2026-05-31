from django.shortcuts import render


def inicio(request):

    numeros = ""
    lista = []

    suma = 0
    promedio = 0
    mayor = 0
    menor = 0

    pares = []
    impares = []
    cuadrados = []
    mayores_que_cinco = []

    if request.method == "POST":

        numeros = request.POST["numeros"]

        lista = [int(n) for n in numeros.split(",")]

        suma = sum(lista)

        promedio = suma / len(lista)

        mayor = max(lista)

        menor = min(lista)

        pares = list(filter(lambda n: n % 2 == 0, lista))

        impares = list(filter(lambda n: n % 2 != 0, lista))

        cuadrados = list(map(lambda n: n ** 2, lista))

        mayores_que_cinco = list(
            filter(lambda n: n > 5, lista)
        )

    return render(
        request,
        "mis_ejercicios/inicio.html",
        {
            "numeros": numeros,
            "lista": lista,
            "suma": suma,
            "promedio": promedio,
            "mayor": mayor,
            "menor": menor,
            "pares": pares,
            "impares": impares,
            "cuadrados": cuadrados,
            "mayores_que_cinco": mayores_que_cinco,
        },
    )