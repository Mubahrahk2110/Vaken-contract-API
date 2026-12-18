from fastapi import APIRouter,HTTPException
from config import GEMINI_API_KEY
from database import contracts_collection
from bson import ObjectId

router = APIRouter(
    prefix="/analysis",
    tags=["analysis"],

)

@router.post("/analyse/{contract_id}")
async def analyse_contract(contract_id: str):
    """"
    Analyze a contract using AI and return insights.
    """

    if not GEMINI_API_KEY:
        raise HTTPException(status_code=500, detail="AI API key is not configured")


    contract = contracts_collection.find_one({"_id": ObjectId(contract_id)})

    if not contract:
        raise HTTPException(status_code=404, detail="Contract not found")

    if not contract.get("text_content"):
        raise HTTPException(status_code=400, detail="Contract has no text content to analyze")

    contracts_collection.update_one({"_id": ObjectId(contract_id)}, {"$set": {"analysis_status": "in_progress"}})

    result = await analyze_contract(contract_id, contract["text_content"])