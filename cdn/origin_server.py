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
            raise KeyError(f"Content with ID {content_id} does not exist.")

        return self.content[content_id]



    def update_content(self, content_id, new_data):

        if content_id not in self.content:
            raise KeyError(f"Content '{content_id}' not found")

        self.content[content_id] = new_data


        return True


    def delete_content(self, content_id):

        if content_id not in self.content:

            raise KeyError(f"Content '{content_id}' not found")

        del self.content[content_id]

        return True



    def list_content(self):
        return list(self.content.keys())




    

       


