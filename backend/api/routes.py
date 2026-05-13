from fastapi import APIRouter

from backend.api.schemas import (
    SimulationRequest,
    SimulationResponse,
)

from backend.services.simulation_service import (
    run_simulation,
)

router = APIRouter()


@router.get("/")
def root():

    return {
        "message": "RenewOpt API running"
    }


@router.post(
    "/simulate",
    response_model=SimulationResponse
)
def simulate(request: SimulationRequest):

    results = run_simulation(request)

    return SimulationResponse(

        **results
    )
