from fastapi import FastAPI
from database import init_db
from routes.contracts import router as contracts_router
from routes.analysis import router as analysis_router

app = FastAPI(
    title = "Vakeel Contracts API",
    description = "AI-powered Contract Analysis using Gemini",
    version = "1.0.0",
)


@app.on_event("startup")
async def startup_events():
    #perform any startup tasks here, such as connecting to a database
    init_db()

@app.get("/")
async def root():
    return {
        "app": "Vakeel Cotracts API",
        "version": "1.0.0",
        "endpoints": {
            "POST /contracts/upload": "Upload a PDF or TXT contract for analysis",
            "GET /contracts/": "Retrieve a list of all uploaded contracts",
            "GET /contracts/{id}/analyze": "Retrieve details of a specific contract by ID",
            "POST /analysis/analyse/{contract_id}": "Analyze a contract using AI and return insights",
            "Get /analysis/{analysis_id}": "Retrieve the results of a specific analysis by ID",
            "Get /analysis/contract/{contract_id}": "Retreive a list of all analyses performed for a specific contract "
        }
    }

app.include_router(contracts_router)
app.include_router(analysis_router)