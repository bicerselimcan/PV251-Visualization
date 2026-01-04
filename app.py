"""
Czechia Road Safety Dashboard
Main Dash application for interactive road accident analysis
"""

import dash
from dash import Dash, html

external_scripts = [{'src': 'https://cdn.tailwindcss.com'}]

# Initialize Dash app
app = Dash(__name__,use_pages=True,external_scripts=external_scripts)
app.title = "Czechia Road Safety Dashboard"
# Browser tab title
app.layout = html.Div([
    dash.page_container
], className="font-sans")
# Custom HTML template for consistent font rendering
#app.index_string =
'''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>{%title%}</title>
        {%favicon%}
        {%css%}
        <style>
            body {
                margin: 0;
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''


# Expose server for gunicorn
server = app.server

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8050)
