from openai import OpenAI

from .Image_model import Images
from singleton.AppConfig import AppConfig
from pathlib import Path
import csv
import base64
import json


def encode_image_to_base64(image_path):
    with open(image_path, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read()).decode("utf-8")
    return encoded_string

class FinancialEvent:
    def __init__(self, event_id, user_id,event_type,description,category,direction,amount,currency,event_date,settlement_date,status,linked_event_id,flexibility,minimum_allowed_amount):
        self.event_id = event_id
        self.user_id = user_id
        self.event_type = event_type
        self.description = description
        self.category = category
        self.direction = direction
        self.amount = amount
        self.currency = currency
        self.event_date = event_date
        self.settlement_date = settlement_date
        self.status = status
        self.linked_event_id = linked_event_id
        self.flexibility = flexibility
        self.minimum_allowed_amount = minimum_allowed_amount

        if (self.amount is None or self.amount == ""):
            image_file_path = Path(__file__).resolve().parent.parent/ ".." / "dataset" / "images.csv"
            get_analysis_image_name = ''
            if image_file_path.exists():
                with open(image_file_path, mode="r", encoding="utf-8", newline="") as file:
                    read_file = csv.DictReader(file)
                    for i in read_file:
                        image_obj = Images(**i)
                        if image_obj.related_event_id == self.event_id:
                            get_analysis_image_name = image_obj.image_id
                            break
            print(f"Analysis image name: {get_analysis_image_name}")
            get_analysis_image_name += ".png"
            get_image_path = Path(__file__).resolve().parent.parent/ ".." / "dataset" / "media/images" / get_analysis_image_name
            if get_image_path.exists() == False:
                print(f"Analysis image not found at path: {get_image_path}")

            encoded_image = encode_image_to_base64(get_image_path)
            print(f"Encoded image: {encoded_image[:50]}...")
            get_config = AppConfig()
            client = OpenAI(api_key=get_config.get("gpt_secret.api_key"), organization=get_config.get("gpt_secret.organization"))

            response = client.responses.create(
                        model=get_config.get("gpt_secret.model"),
                        input=[{
                            "role": "user",
                            "content": [
                                {
                                    "type": "input_text",
                                    "text": "Image is for the transaction: " + self.direction +
                                    "The image is provided below is of: " + self.category + "category "
                                    "Image description:" + self.description +
                                    "Extract the amount from this image ?" + 
                                    "Example: 5000.00" 
                                },
                                {
                                    "type": "input_image",
                                    "image_url": f"data:image/png;base64,{encoded_image}"
                                }
                            ]
                        }],
                        text ={
                            "format":{
                                "type": "json_schema",
                                "name": "image_fields",
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "amount": {
                                            "type": "string"
                                        }
                                    },
                                    "required": ["amount"],
                                    "additionalProperties": False
                                },
                                "strict": True
                            }
                        }
                    )
            data = json.loads(response.output_text)
            self.amount = data.get("amount")
            print(f"Extracted amount: {self.amount}, from event: {self.event_id}")

    def __repr__(self):
        return f"FinancialEvent(event_id={self.event_id}, event_type={self.event_type}, description={self.description})"
