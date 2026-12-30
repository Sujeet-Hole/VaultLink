from app import app
import database
import auth
import json
# *********************                                                                          *****************************************
# *********************                                                                          *****************************************
# *********************                                                                          *****************************************
#                             here is main business logic , brain of this application  
# *********************                                                                          *****************************************
# *********************                                                                          *****************************************
# *********************                                                                          *****************************************


@app.route("/register", methods=["POST"])
def register_user(request):
    try:
        body = request.wsgi_input.read(int(request.content_length))
        data = json.loads(body)
        username = data.get("username")
        password = data.get("password")

        if username and password :
             database.register_user(username , password)
             return "200 OK", b"registration successful"
        else:
            return "401 UNAUTHORIZED", b"Invalid credential"

    except Exception as e :
            print(f"Error: {e}")
            return "500 INTERNAL SERVER ERROR", b"Something went wrong"


                 
@app.route("/login", methods=["POST"])
def login_user(request):
    try:
        body = request.wsgi_input.read(int(request.content_length))       #  retrieve body data from request
        data = json.loads(body)
        username = data.get("username")
        password = data.get("password")

        if username and password :
            user_id = database.verify_user(username , password)
            if user_id :
                token  = auth.create_token(user_id)

                response_body = json.dumps({"token": token}).encode("utf8")
                return "200 OK", response_body
            else:
                return "401 UNAUTHORIZED", b"Invalid credential"

        else :
             return "400 BAD REQUEST", b"DATA IS MISSING"
    except Exception as e :
            print(f"Error: {e}")
            return "500 INTERNAL SERVER ERROR", b"Something went wrong"


        

@app.route("/shorten", methods=["POST"])
def shorten_url(request):
    try:
        # 1. Token nikaalo
        token = request.headers.get("HTTP_AUTHORIZATION")           #this is way to extract token from request 
        if not token:
            return "401 UNAUTHORIZED", b"Token missing"
        
        token = token.replace("Bearer ", "")        #Authorization header looks like "Bearer <token>" — remove "Bearer " so only the token remains             

        # 2. Token Verify karo
        user_id = auth.verify_token(token)
        if not user_id:
            return "401 UNAUTHORIZED", b"Invalid Token"

        # 3. Body se data nikalo
        body = request.wsgi_input.read(int(request.content_length))
        data = json.loads(body)
        original_url = data.get("original_url")

        # 4. URL Validate karo
        if not original_url:
            return "400 BAD REQUEST", b"URL is missing"
            
        if not original_url.startswith(("http://", "https://")):                                     
            return "400 BAD REQUEST", b"Invalid URL format. Must start with http:// or https://"
        if not is_url_safe(original_url):                                  #  this helps to prevent stroring risky links 
            return "400 BAD REQUEST", b"Unsafe URL detected"
        # 5. DB mein save karo
        short_code = database.create_short_link(user_id, original_url)
        
        if short_code:
            response_body = json.dumps({"short_code": short_code}).encode("utf8")
            return "201 CREATED", response_body
        else:
            return "500 INTERNAL SERVER ERROR", b"Failed to create link"
            
    except Exception as e:
        print(f"Error: {e}")
        return "500 INTERNAL SERVER ERROR", b"Something went wrong"


@app.route("/{short_code}" , methods = ["GET"])
def get_url(request):
    try:   
        db_short_code = request.path_params[0]                  

        if db_short_code :
             response_body =json.dumps({"ORIGINAL LINK :" :database.get_original_url(db_short_code)}).encode("utf8") 
             return "200 OK", response_body
        else:
            return "400 BAD REQUEST", b"DATA IS MISSING"
    except Exception as e :
            print(f"Error: {e}")
            return "500 INTERNAL SERVER ERROR", b"Something went wrong"

def is_url_safe(url):
    
    blocked = ["malware", "phishing", "hack", "scam"]
    for word in blocked:
        if word in url.lower():
            return False
    return True


