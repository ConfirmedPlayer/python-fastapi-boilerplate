from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import ORJSONResponse
from fastapi.routing import APIRoute
from fastapi_pagination import add_pagination
from fastapi_responses import custom_openapi

from core.env import env
from core.logging import configure_logging
from routers import api_routers

configure_logging()


def create_app() -> FastAPI:
    app = FastAPI(
        debug=env.DEBUG,
        title=env.PROJECT_NAME,
        default_response_class=ORJSONResponse,
    )

    for _router in api_routers:
        app.include_router(_router)

    app.openapi = custom_openapi(app)
    if env.BACKEND_CORS_ORIGINS:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=[str(origin) for origin in env.BACKEND_CORS_ORIGINS],
            allow_credentials=True,
            allow_methods=['*'],
            allow_headers=['*'],
        )

    add_pagination(app)
    app.add_api_route(
        '/health', lambda: {'status': 'I am alive!'}, include_in_schema=False
    )

    return app


app = create_app()


if __name__ == '__main__':
    import uvicorn

    uvicorn.run('main:app', host='127.0.0.1')
