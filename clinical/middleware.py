class PrivateResponsesMiddleware:
    """Clinical pages/API results must never be stored in a shared HTTP cache."""
    def __init__(self,get_response): self.get_response=get_response
    def __call__(self,request):
        response=self.get_response(request)
        if request.path.startswith('/api/') or request.user.is_authenticated:
            response['Cache-Control']='private, no-store'
        response['Referrer-Policy']='same-origin'
        response['Permissions-Policy']='camera=(self), microphone=(), geolocation=()'
        return response
