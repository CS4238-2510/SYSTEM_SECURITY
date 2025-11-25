# Step 2: Basic Dash Layout for Honeypot Telemetry Dashboard
import dash
from dash import dcc, html
app = dash.Dash(__name__)
app.layout = html.Div([
    # Header
    html.Div([
        html.H1("Windows Honeypot Telemetry Dashboard"),
        html.H4("Visual Diary of Sysmon Events and Attacker Provenance")
    ], style={'textAlign': 'center', 'padding': '20px'}),
    # Main content area (split layout: three columns)
    html.Div([ 
        # Left panel: Risk Score & Event Log
        html.Div([
            html.H2("Host Risk Score"),
            html.Div(id='risk-score', style={'fontSize': '32px', 'marginBottom': '16px'}),
            html.Div("Trend: ", id='risk-trend'),
            html.H3("Event Log"),
            dcc.Markdown("Color-coded event details appear here.")
        ], style={'width': '25%', 'padding': '20px', 'display': 'inline-block', 'verticalAlign': 'top', 'backgroundColor': '#f7f7f7'}),
        # Center panel: Process Tree
        html.Div([
            html.H2("Process Tree"),
            dcc.Input(id='process-search', type='text', placeholder='Search for process...'),
            html.Div(id='process-tree', style={'height': '500px', 'backgroundColor': '#fafafa', 'border': '1px solid #ccc', 'marginTop': '16px'})
        ], style={'width': '35%', 'padding': '20px', 'display': 'inline-block', 'verticalAlign': 'top'}),
        # Right panel: Provenance Graph
        html.Div([
            html.H2("Attack Provenance Graph"),
            dcc.Graph(id='provenance-graph'),
            html.Button("Replay Attack", id='replay-button', style={'marginTop': '16px'}),
            html.Div("Color Legend: 🟢 Normal, 🟡 Suspicious, 🔴 Malicious", style={'marginTop': '20px'})
        ], style={'width': '35%', 'padding': '20px', 'display': 'inline-block', 'verticalAlign': 'top'})
    ], style={'width': '100%', 'display': 'flex'})
])
if __name__ == '__main__':
    app.run(debug=True)
