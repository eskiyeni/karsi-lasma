from fastapi import FastAPI, Request, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
from starlette.exceptions import HTTPException as StarletteHTTPException

from funcs import AbsoluteSolver

app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount(
    "/static",
    StaticFiles(directory="templates/static"),
    name="static"
)

@app.get("/favicon.ico", include_in_schema=False)
async def favicon():
    return FileResponse("templates/static/resimler/index/favicon.ico")

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "title": "Ana Sayfa",
            "css": "styles",
            "dergiler": AbsoluteSolver.dergiler,
            "kategoriler": AbsoluteSolver.kategoriler
        }
    )

@app.get("/biz-kimiz", response_class=HTMLResponse)
async def biz_kimiz(request: Request):
    return templates.TemplateResponse(
        "biz-kimiz.html",
        {
            "request": request,
            "title": "Biz Kimiz",
            "css": "styles",
            "header_biz_kimiz": "aktif-"
        }
    )

@app.get("/ekibimiz", response_class=HTMLResponse)
async def ekibimiz(request: Request):
    return templates.TemplateResponse(
        "ekibimiz.html",
        {
            "request": request,
            "title": "Ekibimiz",
            "css": "styles",
            "ekibimiz": AbsoluteSolver.ekibimiz["görevler"],
            "header_ekibimiz": "aktif-"
        }
    )

@app.get("/haberler", response_class=HTMLResponse)
async def haberler(request: Request):
    return templates.TemplateResponse(
        "haberler.html",
        {
            "request": request,
            "title": "Haberler",
            "css": "styles",
            "haberler": AbsoluteSolver.haberler,
            "header_haberler": "aktif-"
        }
    )

@app.get("/iletisim", response_class=HTMLResponse)
async def iletisim(request: Request):
    return templates.TemplateResponse(
        "iletisim.html",
        {
            "request": request,
            "title": "İletişim",
            "css": "styles",
            "header_iletisim": "aktif-"
        }
    )

@app.get("/kategoriler", response_class=HTMLResponse)
async def kategoriler(request: Request):
    return templates.TemplateResponse(
        "kategoriler.html",
        {
            "request": request,
            "title": "Kategoriler",
            "css": "styles",
            "kategoriler": AbsoluteSolver.kategoriler,
            "header_kategoriler": "aktif-"
        }
    )

@app.get("/oku/{dergi_no}", response_class=HTMLResponse)
async def oku(request: Request, dergi_no : str):
    if dergi_no not in list(
        AbsoluteSolver.dergiler.keys()
    ):
        raise HTTPException(
            status_code=404,
            detail="Sayfa bulunamadı!"
        )
    
    return templates.TemplateResponse(
        "oku.html",
        {
            "request": request,
            "title": f"Karşı-Laşma {dergi_no}. Sayı",
            "header_title": "Oku",
            "url": "/",
            "css": "styles",
            "gruplar": AbsoluteSolver.oku["1"],
            "dergi_no": dergi_no
        }
    )

@app.get("/ekibimiz/{uyemiz}", response_class=HTMLResponse)
async def üyemiz(request: Request, uyemiz: str):
    if uyemiz not in list(
        AbsoluteSolver.ekibimiz["members"].keys()
    ):
        raise HTTPException(
            status_code=404,
            detail="Sayfa bulunamadı!"
        )
    
    üyemiz_data = AbsoluteSolver.ekibimiz["members"][uyemiz]

    return templates.TemplateResponse(
        "ekip-üyemiz.html",
        {
            "request": request,
            "title": üyemiz_data["isim"],
            "header_title": "Ekibimiz",
            "url": "/ekibimiz",
            "css": "styles",
            "img": (
                f"/static/resimler/ekibimiz/{uyemiz}.png"
                if üyemiz_data["img"]
                else "/static/resimler/ekibimiz/varsayilan.png"
            ),
            "isim": üyemiz_data["isim"],
            "takma_ad": üyemiz_data["takma_ad"],
            "görevler": üyemiz_data["görevler"],
            "profil_yazısı": üyemiz_data["profil_yazısı"]
        }
    )

@app.get("/kategoriler/{kategori}", response_class=HTMLResponse)
async def _kategori(request: Request, kategori: str):
    if kategori not in list(
        AbsoluteSolver.kategoriler.keys()
    ):
        raise HTTPException(
            status_code=404,
            detail="Sayfa bulunamadı!"
        )
    
    return templates.TemplateResponse(
        "kategori.html",
        {
            "request": request,
            "title": kategori.title(),
            "header_title": "Kategoriler",
            "url": "/kategoriler",
            "css": "styles",
            "yazılar": AbsoluteSolver.kategoriler[kategori]["yazılar"]
        }
    )

@app.exception_handler(StarletteHTTPException)
async def http_expection_handler(request: Request, exc: StarletteHTTPException):
    if exc.status_code == 404:
        return templates.TemplateResponse(
            "404.html",
            {
                "request": request
            }
        )