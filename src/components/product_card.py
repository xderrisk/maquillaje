import flet as ft

class ProductCard(ft.Card):
    def __init__(self, product, page):
        super().__init__()
        self.page = page
        self.elevation = 4
        self.width = 175
        self.content = ft.Container(
            content=ft.Column(
                [
                    ft.Image(
                        src=product['image_url'],
                        width=250,
                        height=200,
                        fit=ft.ImageFit.COVER,
                    ),
                    ft.ListTile(
                        title=ft.Text(product['name'], weight=ft.FontWeight.BOLD),
                        subtitle=ft.Text(f"${product['price']:.2f}"),
                    ),
                    ft.Row(
                        [
                            ft.TextButton("Ver detalles", on_click=lambda e: self.show_details_dialog(page, product)),
                            ft.IconButton(
                                icon=ft.Icons.ADD_SHOPPING_CART,
                                tooltip="Añadir al carrito",
                                on_click=lambda e: self.add_to_cart(product, page)
                            )
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_AROUND,
                    )
                ]
            ),
            padding=10,
        )

    def show_details_dialog(self, page, product):
        dialog = ft.AlertDialog(
            title=ft.Text(product['name'], weight=ft.FontWeight.BOLD),
            content=ft.Column([
                ft.Image(src=product['image_url'], width=200, height=150, fit=ft.ImageFit.COVER),
                ft.Text(f"Precio: ${product['price']:.2f}", size=16, weight=ft.FontWeight.BOLD),
                ft.Text(product.get('description', ''), size=14),
            ], tight=True),
            actions=[
                ft.TextButton("Cerrar", on_click=lambda e: page.close(dialog))
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        page.open(dialog)
        page.update()

    def add_to_cart(self, product, page):
        # Llama al método add_item del objeto cart en la página.
        page.cart.add_item(product)

        # Muestra una notificación.
        page.open(ft.SnackBar(ft.Text(f"Añadido {product['name']} al carrito!"), open=True, bgcolor=ft.Colors.GREEN, duration=1000))
        page.update()