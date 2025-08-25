import flet as ft
from views.catalog import CatalogView
from views.cart import CartView
from components.cart_storage import CartStorage

def main(page: ft.Page):
    page.cart = CartStorage()
    page.theme_mode = ft.ThemeMode.DARK
    # Estado de búsqueda
    page.search_query = ""

    # Control de estado para el TextField
    search_field = ft.TextField(
        hint_text="Buscar productos...",
        value="",
        on_change=lambda e: on_search_change(e),
        expand=True,
        prefix_icon=ft.Icons.SEARCH,
        filled=True,
        bgcolor=ft.Colors.BLUE,
    )

    def on_search_change(e):
        page.search_query = e.control.value
        search_field.value = page.search_query
        if page.views and len(page.views[0].controls) > 2:
            page.views[0].controls[2] = get_catalog_view()
            page.views[0].controls[1].controls[0] = search_field
            page.views[0].controls[1].controls[1].visible = bool(page.search_query)
            page.update()

    def on_search_clear():
        page.search_query = ""
        search_field.value = ""
        if page.views and len(page.views[0].controls) > 2:
            page.views[0].controls[2] = get_catalog_view()
            page.views[0].controls[1].controls[0] = search_field
            page.views[0].controls[1].controls[1].visible = False
            page.update()

    def get_catalog_view():
        return CatalogView(page, search_query=page.search_query)

    def route_change(route):
        page.views.clear()
        page.views.append(
            ft.View(
                "/",
                [
                    ft.AppBar(
                        title=ft.Text("Tienda de Maquillaje"),
                        center_title=True,
                        bgcolor=ft.Colors.PURPLE,
                        actions=[
                            ft.IconButton(ft.Icons.HELP, on_click=lambda _: page.launch_url("https://wa.me/593979795065?text=Hola,%20necesito%20ayuda%20con%20la%20tienda%20de%20maquillaje.")),
                            ft.IconButton(ft.Icons.SHOPPING_CART_CHECKOUT, on_click=lambda _: page.go("/cart"))
                        ]
                    ),
                    ft.Row([
                        search_field,
                        ft.IconButton(
                            icon=ft.Icons.CLEAR,
                            visible=bool(page.search_query),
                            on_click=lambda e: on_search_clear(),
                            tooltip="Limpiar búsqueda"
                        )
                    ]),
                    get_catalog_view()
                ]
            )
        )
        if page.route == "/cart":
            page.views.append(
                ft.View(
                    "/cart",
                    [
                        ft.AppBar(title=ft.Text("Mi Carrito")),
                        CartView(page)
                    ]
                )
            )
        if page.route == "/product":
            page.views.append(
                ft.View(
                    "/product",
                    [
                        ft.AppBar(title=ft.Text("Nombre del producto"))
                    ]
                )
            )
        page.update()

    def view_pop(view):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.go(page.route)

ft.app(main)
