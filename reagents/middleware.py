class ScriptNameMiddleware:
    """
    Middleware para ajustar SCRIPT_NAME e PATH_INFO quando o Django está
    servido sob um prefixo de URL (ex: /chemstore2/) através de um reverse proxy.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        script_name = '/chemstore2/'
        environ = request.META

        # Define SCRIPT_NAME
        environ['SCRIPT_NAME'] = script_name

        # Ajusta PATH_INFO removendo o prefixo se estiver presente
        path_info = environ.get('PATH_INFO', '')
        if path_info.startswith(script_name):
            environ['PATH_INFO'] = path_info[len(script_name):]
        elif path_info == script_name.rstrip('/'):
            environ['PATH_INFO'] = '/'

        response = self.get_response(request)

        # Corrige headers Location de redirecionamentos
        if response.has_header('Location'):
            location = response['Location']
            if location.startswith('/') and not location.startswith(script_name):
                response['Location'] = script_name.rstrip('/') + location

        return response
