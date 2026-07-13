import json
from django.http import JsonResponse


class FeeValidation:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, req):
        print(req.path)

        if req.path == "/api/students/create/" and req.method == "POST":

            try:
                body = json.loads(req.body)

                fee = body.get("fee")

                if fee > 5000:
                    print("Amount:", fee)
                    print("Too much fee")

                elif fee < 100:
                    return JsonResponse(
                        {"error": "Fee should be greater than or equal to 100"},
                        status=400
                    )

            except json.JSONDecodeError:
                return JsonResponse(
                    {"error": "Invalid JSON"},
                    status=400
                )

        response = self.get_response(req)
        return response