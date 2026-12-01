class ScriptNameMiddleware:
    """
    Middleware para definir SCRIPT_NAME no ambiente WSGI, permitindo que o Django
    gere URLs com o prefixo /chemstore2/ quando executado atrás de um reverse proxy.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Define o SCRIPT_NAME para o prefixo da aplicação
        request.META['SCRIPT_NAME'] = '/chemstore2/'

        # Ajusta PATH_INFO removendo o prefixo se estiver presente
        path_info = request.META.get('PATH_INFO', '')
        if path_info.startswith('/chemstore2/'):
            request.META['PATH_INFO'] = path_info[len('/chemstore2/'):]
        elif path_info == '/chemstore2':
            request.META['PATH_INFO'] = '/'

        response = self.get_response(request)

        # Adiciona o prefixo nos cabeçalhos Location de redirecionamentos
        if response.has_header('Location'):
            location = response['Location']
            if location.startswith('/') and not location.startswith('/chemstore2/'):
                response['Location'] = '/chemstore2/' + location.lstrip('/')

        return response
