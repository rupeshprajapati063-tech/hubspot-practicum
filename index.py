import requests
import json

class HubSpotPractice:
    def __init__(self, access_token):
        self.base_url = "https://api.hubapi.com"
        self.headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }
    
    # Example: Get contacts
    def get_contacts(self):
        endpoint = "/crm/v3/objects/contacts"
        response = requests.get(f"{self.base_url}{endpoint}", headers=self.headers)
        return response.json()
    
    # Example: Create a contact
    def create_contact(self, email, first_name, last_name):
        endpoint = "/crm/v3/objects/contacts"
        data = {
            "properties": {
                "email": email,
                "firstname": first_name,
                "lastname": last_name
            }
        }
        response = requests.post(
            f"{self.base_url}{endpoint}", 
            headers=self.headers, 
            data=json.dumps(data)
        )
        return response.json()
    
    # Example: Update a contact
    def update_contact(self, contact_id, properties):
        endpoint = f"/crm/v3/objects/contacts/{contact_id}"
        data = {"properties": properties}
        response = requests.patch(
            f"{self.base_url}{endpoint}", 
            headers=self.headers, 
            data=json.dumps(data)
        )
        return response.json()