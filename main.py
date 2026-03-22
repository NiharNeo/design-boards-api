from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

BOARDS = [
    {
        "id": "1",
        "name": "Y2K Fashion Trends",
        "images": [
            {"url": "https://images.unsplash.com/photo-1561070791-2526d30994b5?w=400", "source": "Dribbble"},
            {"url": "https://images.unsplash.com/photo-1561743411-ccfbd6d93d5c?w=400", "source": "Pinterest"}
        ],
        "specs": {
            "colors": ["#FACC15", "#000000", "#FF1493"],
            "typography": "Space Grotesk + Courier Prime",
            "layout": "Asymmetrical"
        },
        "notes": "Y2K aesthetic with brutalist elements"
    },
    {
        "id": "2",
        "name": "Brutalist Web Design",
        "images": [
            {"url": "https://images.unsplash.com/photo-1561070791-2526d30994b5?w=400", "source": "Dribbble"}
        ],
        "specs": {
            "colors": ["#1a1a1a", "#FFFFFF"],
            "typography": "Courier New Monospace",
            "layout": "Grid-based"
        },
        "notes": "Raw, minimal design"
    }
]

@app.get("/")
async def root():
    return {"status": "online", "message": "Design Boards API"}

@app.get("/api/boards")
async def get_boards():
    return BOARDS

@app.get("/api/boards/{board_id}")
async def get_board(board_id: str):
    for board in BOARDS:
        if board["id"] == board_id:
            return board
    return {"error": "not found"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
