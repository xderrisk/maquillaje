# views/cart_view.py

import flet as ft

class CartView(ft.Column):
    def __init__(self, page):
        super().__init__(expand=True)
        self.page = page
        
        # Obtenemos los productos del carrito desde el estado global.
        cart_items = page.cart.get_items()

        # Agrupar productos por id
        from collections import defaultdict
        grouped = defaultdict(lambda: {"count": 0, "item": None})
        for item in cart_items:
            pid = item["id"]
            grouped[pid]["count"] += 1
            grouped[pid]["item"] = item

        cart_items_controls = []
        if not cart_items:
            cart_items_controls.append(ft.Text("El carrito está vacío por ahora.", size=18, italic=True))
        else:
            for pid, data in grouped.items():
                item = data["item"]
                count = data["count"]
                precio_total = item["price"] * count
                cart_items_controls.append(
                    ft.ListTile(
                        leading=ft.Image(src=item['image_url'], height=50, width=50, fit=ft.ImageFit.COVER),
                        title=ft.Text(f"{item['name']} x{count}"),
                        subtitle=ft.Text(f"Precio unitario: ${item['price']:.2f}\nSubtotal: ${precio_total:.2f}"),
                    )
                )

        total = sum(item['price'] for item in cart_items) if cart_items else 0
        self.controls = [
            ft.ListView(
                controls=cart_items_controls,
                expand=True,
                spacing=10,
                padding=10,
            ),
            ft.Row([
                ft.ElevatedButton(
                    text="Dejar todo",
                    on_click=self._on_clear_cart,
                    bgcolor=ft.Colors.RED,
                    color=ft.Colors.WHITE,
                    disabled=not bool(cart_items),
                ),
                ft.Text(f"Total: ${total:.2f}", size=18, weight=ft.FontWeight.BOLD),
                ft.ElevatedButton(
                    text="Pedir",
                    on_click=self._on_order_click,
                    disabled=not bool(cart_items),
                    bgcolor=ft.Colors.GREEN,
                    color=ft.Colors.WHITE,
                )
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, spacing=20)
        ]

    def _on_clear_cart(self, e):
        dialog = ft.AlertDialog(
            title=ft.Text("¿Vaciar carrito?", weight=ft.FontWeight.BOLD),
            content=ft.Text("¿Estás seguro de que deseas eliminar todos los productos del carrito?"),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda ev: self.page.close(dialog)),
                ft.TextButton("Sí, vaciar", on_click=lambda ev: self._confirm_clear_cart(dialog)),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        self.page.open(dialog)
        self.page.update()

    def _confirm_clear_cart(self, dialog):
        self.page.cart.clear()
        self.page.close(dialog)
        # Buscar la vista actual y reemplazar el CartView por uno nuevo
        for v in self.page.views:
            for i, c in enumerate(v.controls):
                if isinstance(c, CartView):
                    v.controls[i] = CartView(self.page)
                    self.page.update()
                    return

    def _on_order_click(self, e):
        cart_items = self.page.cart.get_items()
        if not cart_items:
            return
        from collections import defaultdict
        grouped = defaultdict(lambda: {"count": 0, "item": None})
        for item in cart_items:
            pid = item["id"]
            grouped[pid]["count"] += 1
            grouped[pid]["item"] = item

        productos = "\n".join([
            f"- {data['item']['name']} x{data['count']} (${data['item']['price']:.2f} c/u, Subtotal: ${data['item']['price']*data['count']:.2f})"
            for data in grouped.values()
        ])
        total = sum(item['price'] for item in cart_items) if cart_items else 0
        mensaje = f"Hola, quiero pedir lo siguiente:%0A{productos}%0A%0ATotal: ${total:.2f}"
        url = f"https://wa.me/593979795065?text={mensaje}"
        self.page.launch_url(url)