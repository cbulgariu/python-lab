from fastapi import APIRouter, Depends
from app.presentation.dependencies import verify_token

router = APIRouter(
    prefix="/customers",
    tags=["Customers"],
    dependencies=[Depends(verify_token)]
)


@router.get("/")
def list_customers():
    return [
        {"id": 1, "name": "John"},
        {"id": 2, "name": "Jane"},
    ]


@router.get("/{customer_id}")
def get_customer(customer_id: int):
    return {"customer_id": customer_id}