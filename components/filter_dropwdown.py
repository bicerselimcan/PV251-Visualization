
from dash import dcc, html

def filter_dropdown(id:str,label:str,data):
  return html.Div(
    className="contents",
    children=[
      html.Label(
        className="font-bold mt-4 block text-[#2c3e50] mb-2",
        children=label,
      ),
      dcc.Dropdown(
        className="mb-6 bg-white",
        id=id,
        options=[{'label': 'All Types', 'value': 'all'}] + [{'label': a, 'value': a} for a in data],
        value='all',
        clearable=False,
      )
    ]
  )



