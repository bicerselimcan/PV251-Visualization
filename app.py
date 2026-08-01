"""
Czechia Road Safety Dashboard
Main Dash application for interactive road accident analysis
"""
import dash
import dash_mantine_components as dmc
from dash import Dash, html

external_scripts = [{'src': 'https://cdn.tailwindcss.com'}]
external_stylesheets = [
    'https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Outfit:wght@400;500;600;700&display=swap'
]

# Initialize Dash app
app = Dash(
    __name__,
    use_pages=True,
    external_scripts=external_scripts,
    external_stylesheets=external_stylesheets
)
app.title = "Czechia Road Safety Analytics"

app.layout = dmc.MantineProvider(
    html.Div(
        className="font-sans h-screen w-screen flex flex-col overflow-hidden bg-slate-900",
        children=[
            dash.page_container
        ],
    )
)

server = app.server

if __name__ == '__main__':
    # Binding to 127.0.0.1 guarantees seamless browser access at http://127.0.0.1:8050 or http://localhost:8050
    app.run(host='127.0.0.1', port=8050, debug=True, dev_tools_ui=False)
