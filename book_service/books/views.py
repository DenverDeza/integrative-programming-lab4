# books/views.py
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# In-memory storage for books
books = []

@csrf_exempt  # Only for testing with Postman
def book_list(request):
    if request.method == 'GET':
        return JsonResponse(books, safe=False)  # Return all books

    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            books.append(data)
            return JsonResponse(data, status=201)  # Created
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)

    else:
        return JsonResponse({'error': 'Method not allowed'}, status=405)
