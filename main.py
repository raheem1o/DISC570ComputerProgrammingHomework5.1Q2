def errorcode(x)
    match x:
        case 404:
            return "Page Not Found"
        case 500:
            return "Internal Server Error"
        case 501:
            return "Not Implemented"
        case 502:
            return "Service Temporarily Overloaded"
        case 503:
            return "Service Unavailable"
        case 403:
            return "Forbidden"
        case 401:
            return "Unauthorized"
        case 400:
            return "Bad Request"
