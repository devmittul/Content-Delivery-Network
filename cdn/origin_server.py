class OriginServer:
    def __init__(self):
        self.content = {}

    def add_content(self, content_id, data):
        if content_id in self.content:

            raise ValueError(f"Content with ID {content_id} already exists.")
        
        self.content[content_id] = data


        return True

    def get_content(self, content_id):

        if content_id not in self.content:
            raise ValueError(f"Content with ID {content_id} does not exist.")

        return self.content[content_id]



    



