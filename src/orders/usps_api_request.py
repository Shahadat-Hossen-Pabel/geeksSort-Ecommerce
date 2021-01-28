import json
import requests

def get_shipping_slots(ship_to):
    url = 'https://production-api.postmen.com/v3/rates'
    payload = '''
    {
      "async": false,
      "shipper_accounts": [
        {
          "id": "d77629be-c995-477b-964c-2fc1ea3c76e5"
        }
      ],
      "is_document": false,
      "shipment": {
        "parcels": [
          {
            "box_type": "custom",
            "weight": {
              "value": 1.2,
              "unit": "kg"
            },
            "dimension": {
              "width": 20,
              "height": 30,
              "depth": 40,
              "unit": "cm"
            },
            "items": [
              {
                "description": "Food Bar",
                "item_id": "13131313",
                "quantity": 2,
                "price": {
                  "amount": 50,
                  "currency": "USD"
                },
                "weight": {
                  "value": 0.6,
                  "unit": "kg"
                },
                "sku": "Epic_Food_Bar"
              }
            ]
          }
        ],
        "ship_from": {
          "contact_name": "Mister Jones",
          "phone": "4144369430",
          "email": "bijoytech71@gmail.com",
          "company_name": "Bijoy Tech",
          "street1": "5160 Wiley Post Way",
          "street2": "Building 2",
          "street3": "Reserved for international addresses",
          "city": "Salt Lake City",
          "state": "NY",
          "postal_code": "11372",
          "country": "USA",
          "type": "business"
        },
        "ship_to": {
          "contact_name": "Mister Jones",
          "phone": "8777285325",
          "email": "visible.test@example.com",
          "company_name": "Visible SCM",
          "street1": "41 Macintosh Lane",
          "street2": "Building 2",
          "street3": "Reserved for international addresses",
          "city": "Glastonbury",
          "state": "CT",
          "postal_code": "06033",
          "country": "USA",
          "type": "residential"
        }
      }
    }
    '''
    headers = {
        'postmen-api-key': '00f1f31f-b3a6-4fdb-8988-28adcba53af4',
        'content-type': 'application/json'
    }

    response = requests.request('POST', url, data=payload, headers=headers)

    return response.json()
