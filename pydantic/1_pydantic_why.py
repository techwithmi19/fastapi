from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(max_length=50, title='Name, of the patient', description='Give the name of the patient in less than 50 chars', examples=['Irfan', 'Ravi'])]
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(Gt=0, lt=120)
    weight: float = Field(gt=0)
    weights: Annotated[float, Field(gt=0, strict=True)]
    married: Annotated[bool, Field(default=False, description='Is the patient married or not')]
    allergies: Optional[List[str]] = None
    allergiess: Annotated[Optional[List[str]],  Field(default=None, max_length=5)]
    contact_details: Dict[str, str]

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print('inserted')

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient)
    print('updated')


patient_info = {'name': 'Irfan', 'age': 30, 'email': 'zxc@xc.com', 'linkedin_url': 'http://sdf','weight': 75.2, 'contact_details': {'email': 'test@test.com', 'phone': '1234567890'}}
patient1 = Patient(**patient_info)
update_patient_data(patient1)