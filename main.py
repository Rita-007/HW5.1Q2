# 400 Bad Request
# 401 Unauthorised
# 403 Forbidden
# 404 Not Found
# 500 Internal Server Error
# 501 Not Implemented
# 502 Service Temporarily Overloaded
# 503 Service Unavailable

def errorcode(n):
    match n:
        case 403:
            print("Forbidden")
        case 404:
            print("Not Found")
        case 401:
            print("Unauthorized")
        case 400:
            print("Bad Request")
        case 500:
            print("Internal Server Error")
        case 503:
            print("Service Unavailable")
        case 502:
            print("Service Unavailable")
        case 501:
            print("Not Implemented")

errorcode(404)