from wsgiref.simple_server import make_server
from request_handler import application
import routes
def run_server():

    server = make_server("127.0.0.1", 8000, application)

    print("Server running on port 8000...")


    server.serve_forever()

run_server()


#  this is server , we cant use framework like flask and fastapi because we want to learn coding logic and concept from basic 