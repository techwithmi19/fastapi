from pydantic import BaseModel, EmailStr, AnyUrl, Field, computed_field
from typing import Dict, List, Optional, Annotated

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    height: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height**2), 2)

      
def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print('inserted')

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient)
    print('updated')


patient_info = {'name': 'Irfan', 'email': 'zxc@hdfc.com', 'age': '70','weight': 75.2, 'height': 1.2, 'married': False, 'allergies': ['dust'], 'contact_details': {'email': 'test@test.com', 'phone': '1234567890'}}
patient1 = Patient(**patient_info)
update_patient_data(patient1)        