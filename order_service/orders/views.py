import json
import requests
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

# In-memory storage for orders
orders = []

# URL of the Book Service
BOOK_SERVICE_URL = 'http://127.0.0.1:8000/books/'

@csrf_exempt
def order_list(request):
    if request.method == 'GET':
        # Return all orders, each with status
        return JsonResponse(orders, safe=False)

    elif request.method == 'POST':
        try:
            # Parse incoming JSON
            data = json.loads(request.body)
            book_id = data.get('bookId')

            # Call Book Service to validate book
            resp = requests.get(BOOK_SERVICE_URL)
            if resp.status_code != 200:
                return JsonResponse({'error': 'Book Service unavailable'}, status=503)

            books = resp.json()
            # Compare IDs as strings to avoid type mismatch
            if not any(str(book['id']) == str(book_id) for book in books):
                return JsonResponse({'error': 'Book ID not found'}, status=404)

            # Add status and store order
            data["status"] = "Order created successfully"
            orders.append(data)

            return JsonResponse(data, status=201)

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)

    else:
        # Method not allowed
        return JsonResponse({'error': 'Method not allowed'}, status=405)
