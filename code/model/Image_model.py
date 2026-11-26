class Images:
    def __init__(self, image_id, user_id, request_id, related_event_id):
        self.image_id = image_id
        self.user_id = user_id
        self.request_id = request_id
        self.related_event_id = related_event_id

    def __repr__(self):
        return f"Images(image_id={self.image_id}, user_id={self.user_id}, request_id={self.request_id})"
