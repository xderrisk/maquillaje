import flet as ft
import json
from components.product_card import ProductCard

class CatalogView(ft.Column):

    def __init__(self, page, search_query=None):
        super().__init__(expand=True)
        self.page = page
        self.products = self.load_products()
        self.search_query = search_query or ""

        if not self.products:
            self.controls = [
                ft.Column(
                    controls=[
                        ft.Text("⚠️ Error: No se pudieron cargar los productos.", size=20, color=ft.colors.RED),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER
                )
            ]
        else:
            filtered_products = [
                p for p in self.products
                if self.search_query.lower() in p["name"].lower() or self.search_query.lower() in p.get("description", "").lower()
            ] if self.search_query else self.products
            self.controls = [
                ft.Text("Catálogo de Productos", size=24, weight=ft.FontWeight.BOLD),
                ft.ListView(
                    expand=True,
                    controls=[
                        ft.Row(
                            controls=[
                                ProductCard(product, self.page) for product in filtered_products
                            ],
                            wrap=True,
                            alignment=ft.MainAxisAlignment.START,
                            vertical_alignment=ft.CrossAxisAlignment.START
                        )
                    ]
                )
            ]
    
    def load_products(self):
        products_json = """
        [
            {
                "id": "1",
                "name": "Base de Maquillaje",
                "price": 25.50,
                "description": "Una base de alta cobertura con acabado mate.",
                "image_url": "https://bellisima.mx/cdn/shop/files/INFALLIBLE-FOUNDATION-LOREAL-PARIS-VANILLE-ROSE_700x.png?v=1690496842"
            },
            {
                "id": "2",
                "name": "Labial Rojo Intenso",
                "price": 15.00,
                "description": "Labial cremoso de larga duración.",
                "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQCeIwH391iv09awlSeEh_H73mVQkqti6vu34JxzzIs3fpgLnmnpP1KBFUoe9gIZu9sLUY&usqp=CAU"
            },
            {
                "id": "3",
                "name": "Paleta de Sombras 'Smokey'",
                "price": 35.75,
                "description": "Paleta con 12 tonos ahumados para un look dramático.",
                "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQeAhaI2vK-XHcnRwbXyJTYqucMwnkgbsLM6Q&s"
            },
            {
                "id": "4",
                "name": "Máscara de Pestañas",
                "price": 18.20,
                "description": "Rímel que alarga y da volumen a tus pestañas.",
                "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS11Kzo_xg5anWNVpC6j7VTwbasKR4rWCreJQ&s"
            },
            {
                "id": "5",
                "name": "Corrector Líquido",
                "price": 12.99,
                "description": "Oculta imperfecciones y ojeras con una fórmula ligera.",
                "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcToL9ly_8AC0DL6hCwIazDAoe3NSynrnTyikA&s"
            },
            {
                "id": "6",
                "name": "Iluminador en Polvo",
                "price": 20.00,
                "description": "Aporta un brillo radiante y natural a tu piel.",
                "image_url": "https://e00-telva.uecdn.es/assets/multimedia/imagenes/2020/08/17/15976736632543.jpg"
            },
            {
                "id": "7",
                "name": "Delineador de Ojos Negro",
                "price": 9.50,
                "description": "Delineador de alta precisión para un trazo perfecto.",
                "image_url": "https://www.gloriasaltos.com/wp-content/uploads/2023/11/150977.jpg"
            },
            {
                "id": "8",
                "name": "Polvo Compacto",
                "price": 16.75,
                "description": "Sella el maquillaje y controla el brillo durante todo el día.",
                "image_url": "https://lasfragancias.vteximg.com.br/arquivos/ids/159152-1000-1000/DAP-1009.jpg?v=637684574692400000"
            },
            {
                "id": "9",
                "name": "Rubor en Crema",
                "price": 14.50,
                "description": "Rubor cremoso para un acabado natural y saludable.",
                "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSgcKOc9effd2ESpQbDx2vdevu7eesJACpdhQ&s"
            },
            {
                "id": "10",
                "name": "Spray Fijador de Maquillaje",
                "price": 22.00,
                "description": "Prolonga la duración de tu maquillaje y refresca tu piel.",
                "image_url": "https://belcorpecuador.vtexassets.com/arquivos/ids/338654-800-800?v=638816268323500000&width=800&height=800&aspect=true"
            },
            {
                "id": "11",
                "name": "Aceite Limpiador",
                "price": 28.00,
                "description": "Elimina eficazmente el maquillaje, incluso el resistente al agua.",
                "image_url": "https://m.media-amazon.com/images/I/51E7tiJpi2L._SL1500_.jpg"
            },
            {
                "id": "12",
                "name": "Tónico Facial",
                "price": 19.50,
                "description": "Equilibra el pH de la piel y la prepara para la hidratación.",
                "image_url": "https://images-1.eucerin.com/~/media/eucerin%20relaunch%20media/eucerin/local/latam/packshot/dermatoclean/63995-toner-200ml_packshot.jpg?mw=290&devicepixelratio=2&h=290&w=290&rh=0&hash=ADA789A3DE129927DE3D4CD2C94B8261"
            },
            {
                "id": "13",
                "name": "Serum de Vitamina C",
                "price": 45.00,
                "description": "Serum antioxidante que ilumina y protege la piel.",
                "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQq74OInr-WwyjCOCL4Rzc4KnYFPk8xKlfLwQ&s"
            },
            {
                "id": "14",
                "name": "Crema Hidratante",
                "price": 30.25,
                "description": "Hidratante facial de día y noche para todo tipo de piel.",
                "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ0uxeS-7AgeC8MbujY849udIFBVisScGQGOA&s"
            },
            {
                "id": "15",
                "name": "Protector Solar SPF 50",
                "price": 27.90,
                "description": "Protección solar de amplio espectro, ligera y no grasa.",
                "image_url": "https://www.professionalspa.ec/wp-content/uploads/2019/05/producto-detalle-05.jpg"
            },
            {
                "id": "16",
                "name": "Exfoliante Facial",
                "price": 17.80,
                "description": "Elimina células muertas y deja la piel suave y renovada.",
                "image_url": "https://img.nivea.com/-/media/miscellaneous/media-center-items/5/3/d/0e7d26001575407ca7d026e498b6f660-web_1010x1180_transparent_png.png"
            },
            {
                "id": "17",
                "name": "Mascarilla de Arcilla",
                "price": 13.00,
                "description": "Mascarilla purificante que limpia los poros en profundidad.",
                "image_url": "https://www.qaracosmetics.com/products-images/mascarilla-arcilla.jpg"
            },
            {
                "id": "18",
                "name": "Bálsamo Labial Hidratante",
                "price": 5.50,
                "description": "Hidrata y protege los labios secos y agrietados.",
                "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS4mHoJyTw784rlOJbBPSKK_0GvDBjwHVqmgQ&s"
            },
            {
                "id": "19",
                "name": "Crema para Ojos",
                "price": 29.99,
                "description": "Reduce las ojeras y las líneas finas alrededor de los ojos.",
                "image_url": "https://dermashop.ec/web/image/product.template/7517/image_1024?unique=8aaf3a0"
            },
            {
                "id": "20",
                "name": "Polvo Transparente",
                "price": 21.50,
                "description": "Fija el maquillaje sin añadir color ni textura.",
                "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTFxvzW_EtPu8GmQMYZzxll87yvNP60hbXHmw&s"
            },
            {
                "id": "21",
                "name": "Brocha para Base",
                "price": 10.00,
                "description": "Brocha densa y suave para aplicar la base de maquillaje.",
                "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTGo6gqzkkp7WBA8w0bTD3bpap9LwxKXbILYA&s"
            },
            {
                "id": "22",
                "name": "Set de Esponjas de Maquillaje",
                "price": 15.00,
                "description": "Esponjas para difuminar la base y el corrector.",
                "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQXnjTwnrlKVfGErsSFP14A6LTE8JwdZFBGzA&s"
            },
            {
                "id": "23",
                "name": "Limpia Brochas",
                "price": 8.50,
                "description": "Jabón sólido para limpiar y desinfectar tus brochas.",
                "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQgCfgoA58Xy-6vEmLghVC0h1vKMJF4f6MM9Q&s"
            },
            {
                "id": "24",
                "name": "Primer de Rostro",
                "price": 24.00,
                "description": "Prepara la piel, minimiza los poros y prolonga el maquillaje.",
                "image_url": "https://glossecuador.com/wp-content/uploads/2020/06/13730.jpg"
            },
            {
                "id": "25",
                "name": "Paleta de Correctores",
                "price": 19.99,
                "description": "Paleta con diferentes tonos para corregir imperfecciones.",
                "image_url": "https://m.media-amazon.com/images/I/61Pe-TJwZUL._UF350,350_QL80_.jpg"
            },
            {
                "id": "26",
                "name": "Delineador de Labios",
                "price": 7.00,
                "description": "Define y da forma a los labios para una aplicación precisa.",
                "image_url": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTJ21QDTZDunHq1v457y02Ou2FFiDRIotthWA&s"
            },
            {
                "id": "27",
                "name": "Gloss Transparente",
                "price": 11.50,
                "description": "Aporta un brillo intenso y un efecto de labios más voluminosos.",
                "image_url": "https://cloudinary.images-iherb.com/image/upload/f_auto,q_auto:eco/images/ppa/ppa28600/y/10.jpg"
            },
            {
                "id": "28",
                "name": "Sombra Líquida con Glitter",
                "price": 16.25,
                "description": "Sombra de ojos líquida con partículas de brillo.",
                "image_url": "https://bunny-cdn.ventasxmayor.com/6060d74cd1d2d2d24cd1d2d2d26363/public/40470824010803028/1730121735007-rl-12132-3.webp"
            },
            {
                "id": "29",
                "name": "Polvo Bronceador",
                "price": 23.75,
                "description": "Añade calidez y un aspecto bronceado natural al rostro.",
                "image_url": "https://glossecuador.com/wp-content/uploads/2020/11/bronzer.jpg"
            },
            {
                "id": "30",
                "name": "Set de Brochas de Viaje",
                "price": 28.00,
                "description": "Set de brochas esenciales en un estuche compacto.",
                "image_url": "https://montoccosmetictools.com/cdn/shop/files/KTIVIAJEROAZUL_1080x.png?v=1715175236"
            }
        ]
        """
        
        try:
            return json.loads(products_json)
        except json.JSONDecodeError:
            print("ERROR: El JSON incrustado tiene un formato incorrecto.")
            return []