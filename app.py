from cdn.origin_server import OriginServer


origin_server = OriginServer()


origin_server.add_content("hello", "Hello")

origin_server.add_content("about", "Welcome to CDM")


print(origin_server.get_content("hello")) 
