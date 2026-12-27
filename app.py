from cdn.origin_server import OriginServer


origin_server = OriginServer()


origin_server.add_content("hello", "Hello")

origin_server.add_content("about", "Welcome to CDN")

origin_server.add_content("info", "CDN Simulator Project")


print("Initial content IDs:")
print(origin_server.list_content())


# Retrieve content
print("\nFetching hello:")
print(origin_server.get_content("hello"))

# Update content
origin_server.update_content("hello", "Hello from GeoCDN!")
print("\nAfter update:")
print(origin_server.get_content("hello"))

# Delete content
origin_server.delete_content("about")
print("\nAfter deletion:")
print(origin_server.list_content())