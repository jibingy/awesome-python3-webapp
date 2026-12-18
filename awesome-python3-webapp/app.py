import logging
from aiohttp import web

logging.basicConfig(level=logging.INFO)

async def index(request):
    return web.Response(
        body=b'<h1>Awesome</h1>',
        content_type="text/html"
    )

def create_app():
    app = web.Application()
    app.add_routes([web.get('/', index)])
    return app

if __name__ == '__main__':
    app = create_app()
    web.run_app(app, host='127.0.0.1', port=9000)
