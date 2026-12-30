import app
import json
import routes

# *********************                                                                          *****************************************
# *********************                                                                          *****************************************
# *********************                                                                          *****************************************
#                this file analyze the request and process that request , and match perfect routes
# *********************                                                                          *****************************************
# *********************                                                                          *****************************************
# *********************                                                                          *****************************************
class Request:
# Why this class exists:
#   Without it, every function would need to receive every argument it uses.
#   The Request class bundles all request data together, so each function can
#   pull out just the arguments it needs from one object.   


    def __init__(self,headers, method, path, path_params, content_type, content_length, wsgi_input, query_string): 

        self.method = method
        self.path = path
        self.path_params = path_params
        self.content_type = content_type
        self.content_length = content_length
        self.wsgi_input = wsgi_input
        self.query_string = query_string
        self.headers =headers



def application(environ, start_response):
    path = environ.get("PATH_INFO")
    method = environ.get("REQUEST_METHOD")
    request_content_type = environ.get("CONTENT_TYPE")
    query_string = environ.get("QUERY_STRING")   ## Grab the raw URL query string (everything after "?" in the URL), or None if absent.
                                                # URL:  /search?q=python&page=2
                                                # QUERY_STRING → "q=python&page=2"
    
    handler = None
    path_params = ()
    path_exists = False 

    
    for (route_method, route_path), (pattern, function) in app.app.routes.items():
        result = pattern.match(path)                            #  pattern ko incoming path se match kiya

        if result:
            path_exists = True
            
            if route_method == method:
                handler = function
                path_params = result.groups()
                break

    if not path_exists: 
        status = "404 NOT FOUND"
        response = b"incorrect route"
        response_content_type = "text/plain"

    elif handler is None: 
        status = "405 METHOD NOT ALLOWED"
        response = b"METHOD NOT ALLOWED"
        response_content_type = "text/plain"

    else:
       
        req = Request(
            method=method,
            path=path,
            path_params=path_params,
            content_type=request_content_type,
            content_length=environ.get("CONTENT_LENGTH"),
            wsgi_input=environ.get("wsgi.input"),
            query_string=query_string,
            headers = environ
            
        )
       
        try:
            status, response = handler(req)
            response_content_type = "text/plain" 
            
            # Agar response string hai toh bytes mein badlo
            if isinstance(response, str):
                response = response.encode("utf8")
                
        except Exception as e:
            status = "500 INTERNAL SERVER ERROR"
            response = str(e).encode("utf8")
            response_content_type = "text/plain"

   
    headers = [
        ("Content-Type", response_content_type),
        ("Content-Length", str(len(response)))
    ]

    start_response(status, headers)
    return [response]