file = input (" file name : ").lower()
match file :
    case f if f.endswith(".jpg") : print ("image/gif")
    case f if f.endswith(".gif") : print ("image/jpeg")
    case f if f.endswith(".png") : print ("image/png")
    case f if f.endswith(".pdf") : print ("application/pdf")
    case f if f.endswith(".txt") : print ("text/plain")
    case f if f.endswith(".zip") : print ("application/zip")
    case _ : print ("application/octet-stream")



