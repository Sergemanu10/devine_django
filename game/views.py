import random
from rest_framework.decorators import api_view
from rest_framework.response import Response

# variable globale pour stocker R

R = random.randint(0, 100)

@api_view(['GET'])
def start_game(request):
    global R
    R = random.randint(0,100)
    return Response({
        "message": "Choisis un nombre compris entre 0 et 100"
    })

@api_view(['POST'])
def guess_number(request):
    global R

    try:
        S = int(request.data.get("number"))
        if S <0 or S>100:
            return Response({"response": "Erreur: nombre hors intervalle"})
        if S > R:
            return Response({"response": "Grand"})
        elif S < R:
            return Response({"response": "Petit"})
        else:
            return Response({"response": "Bravo 🎉"})
    except:
        return Response({"response": "Erreur: nombre invalide"})
    