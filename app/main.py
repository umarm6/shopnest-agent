
from fastapi import FastAPI
from app.api.health import router as health_router


def create_app() -> FastAPI:
    app = FastAPI(title="ShopNest Support Agent")
    app.include_router(health_router)
    return app


app = create_app()


def main():
    print("Hello from shopnest-agent!")


if __name__ == "__main__":
    main()
