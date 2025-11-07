from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pincode: str

class Patient(BaseModel):
    name: str
    gender: str = 'Male'
    age: int
    address: Address

address_dict = {'city': 'Hyderabad', 'state': 'Telangana', 'pincode': '500084'}
address = Address(**address_dict)

patient_dict = {'name': 'irfan', 'age': 35, 'address': address}
patient = Patient(**patient_dict)

temp = patient.model_dump()
temp_name = patient.model_dump(include=['name'])
temp_name = patient.model_dump(exclude_unset=True)  # not show the property which not specify in the object
temp_state = patient.model_dump(exclude={'address':['state']})
temp_json = patient.model_dump_json()

print(temp_state)
print(type(temp_name))