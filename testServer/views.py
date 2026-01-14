from django.http import JsonResponse

def Health(request):
    return JsonResponse(
        {
            "status": "ok",
            "message": "Server is healthy and running."
            }
        ) 
def HomePage(request):
    return JsonResponse(
        {
            "status": "ok",
            "message": "Welcome to the HomePage."
            }
        )        