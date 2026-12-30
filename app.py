import re
class App():
    def __init__(self):
        self.routes = {}
    def route(self, url , methods = ["GET" ] ):

        pattern = re.compile("^" + re.sub(r"\{.*?\}", r"(\\w+)", url) + "$")
#                                                          |
                                                        # If you wrote r"(\w+)" (single backslash) in the replacement, 
                                                        # Python's re would interpret \w in the replacement context and may error
                                                        # or behave oddly — you'd need r"(\g<0>...)"-style escaping.
                                                        # The \\w is the safe way to inject a literal \w.       

                                                        # \w = word character → matches any letter, digit,
                                                        #  or underscore: [a-zA-Z0-9_] (and Unicode letters by default in Python 3).

                                                        # \w+ = one or more word characters (greedy).

                                                        # So (\w+) = a capturing group matching a run of word characters.
        def decorator(func):
            for method in methods:
                self.routes[(method, url)] = (pattern, func)
            return func
        return decorator

app = App()


# this is decorator helps us to store route in routes dict , because of this we cant  store route manually 