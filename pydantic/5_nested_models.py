from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pincode: str

class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address: Address

address_dict = {'city': 'Hyderabad', 'state': 'Telangana', 'pincode': '500084'}
address = Address(**address_dict)

patient_dict = {'name': 'irfan', 'gender': 'male', 'age': 35, 'address': address}
patient = Patient(**patient_dict)

print(patient.address.city)