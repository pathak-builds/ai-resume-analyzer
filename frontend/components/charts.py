import plotly.express as px
import pandas as pd

def ats_chart(score):
    
    df = pd.DataFrame({
        "category": ["ATS Score"],
        "Score": [score]
    })
    
    
    fig = px.bar(df, x="category", y="Score", title="ATS Score"
                )
    
    return fig
    