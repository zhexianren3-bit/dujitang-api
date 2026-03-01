from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "毒鸡汤API"}
@app.get("/random")
def random():
    return {"text": "如果你觉得自己不行，那就走起来让路给你让开。"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
