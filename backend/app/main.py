from fastapi import FastAPI
from app.database import engine, Base
from app import models
from app.routers import admin, teams, players, venues, tournaments, matches, points_table, match_scoring
import uvicorn

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CrickHero - Cricket Management Platform",
    description="A local cricket tournament management platform with admin dashboard",
    version="1.0.0"
)

# Include routers
app.include_router(admin.router, prefix="/api/admin", tags=["admin"])
app.include_router(teams.router, prefix="/api/teams", tags=["teams"])
app.include_router(players.router, prefix="/api/players", tags=["players"])
app.include_router(venues.router, prefix="/api/venues", tags=["venues"])
app.include_router(tournaments.router, prefix="/api/tournaments", tags=["tournaments"])
app.include_router(matches.router, prefix="/api/matches", tags=["matches"])
app.include_router(match_scoring.router, prefix="/api/match-scoring", tags=["match-scoring"])
app.include_router(points_table.router, prefix="/api/points-table", tags=["points-table"])

@app.get("/")
async def root():
    return {
        "message": "Welcome to CrickHero - Cricket Management Platform",
        "version": "1.0.0",
        "documentation": "/docs"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)