# Clean, Pastel-Themed Superstore Dashboard
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Superstore Mega Dashboard", layout="wide")

# Optional clean theme background
st.markdown(
    """
    <style>
    body {
        background-color: #fafafa;
    }
    .block-container {
        padding: 2rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

@st.cache_data
def load_data():
    df = pd.read_csv("data/Superstore_CLEANED.csv", parse_dates=["Order Date", "Ship Date"])
    df['Order Month'] = df['Order Date'].dt.to_period('M').dt.to_timestamp()
    return df

df = load_data()

# Sidebar
with st.sidebar:
    st.header("🔎 Filters")
    region = st.selectbox("Region", df['Region'].unique())
    category = st.multiselect("Category", df['Category'].unique(), default=df['Category'].unique())
    min_month = df['Order Month'].min().to_pydatetime()
    max_month = df['Order Month'].max().to_pydatetime()
    month_range = st.slider("Month Range", min_value=min_month, max_value=max_month, value=(min_month, max_month))

df_filtered = df[
    (df['Region'] == region) &
    (df['Category'].isin(category)) &
    (df['Order Month'] >= pd.to_datetime(month_range[0])) &
    (df['Order Month'] <= pd.to_datetime(month_range[1]))
]

# KPI Cards
st.title("📊 Superstore Business Dashboard")
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${df_filtered['Sales'].sum():,.0f}")
col2.metric("Total Orders", df_filtered.shape[0])
col3.metric("Cities Covered", df_filtered['City'].nunique())

# Monthly Sales Trend
st.subheader("1. 📈 Monthly Sales Trend (Line Chart)")
monthly = df_filtered.groupby("Order Month")['Sales'].sum().reset_index()
st.plotly_chart(px.line(monthly, x='Order Month', y='Sales', markers=True, template='simple_white'), use_container_width=True)

# Pie Chart - Category Sales
st.subheader("2️. 🧭 Sales by Category (Pie Chart)")
cat_sales = df_filtered.groupby("Category")['Sales'].sum().reset_index()
st.plotly_chart(px.pie(cat_sales, names='Category', values='Sales', hole=0.4,
                       color_discrete_sequence=px.colors.qualitative.Pastel), use_container_width=True)

# Bar - Sales by Category
st.subheader("3. 📊 Sales by Category and by Segment & Ship Mode")
cat_sales = df_filtered.groupby("Category")['Sales'].sum().reset_index()
st.plotly_chart(px.bar(cat_sales, x='Sales', y='Category', orientation='h',
                       color='Category', text_auto=True,
                       color_discrete_sequence=px.colors.qualitative.Pastel,
                       template='simple_white'), use_container_width=True)

stacked_df = df_filtered.groupby(["Segment", "Ship Mode"])["Sales"].sum().reset_index()
st.plotly_chart(px.bar(stacked_df, x='Segment', y='Sales', color='Ship Mode', text_auto=True,
                       color_discrete_sequence=px.colors.qualitative.Pastel,
                       template='simple_white'), use_container_width=True)

# Top 10 Cities
st.subheader("4. 🏙️ Top 10 Cities by Sales")
top_cities = df_filtered.groupby('City')['Sales'].sum().sort_values(ascending=False).head(10).reset_index()
st.plotly_chart(px.bar(top_cities, x='City', y='Sales', color='City', text_auto=True,
                       color_discrete_sequence=px.colors.qualitative.Pastel,
                       template='simple_white'), use_container_width=True)

# Treemap - Sub-Category Sales
st.subheader("5. 🌿 Product Sales Treemap by Sub-Category")
treemap_df = df_filtered.groupby(['Category', 'Sub-Category'])['Sales'].sum().reset_index()
st.plotly_chart(px.treemap(treemap_df, path=['Category', 'Sub-Category'], values='Sales', color='Category',
                           color_discrete_sequence=px.colors.qualitative.Pastel), use_container_width=True)

# Most Frequently Ordered Products
st.subheader("6. 🛒 Most Frequently Ordered Products")
top_products = df_filtered['Product Name'].value_counts().head(10).reset_index()
top_products.columns = ['Product Name', 'Order Count']
st.plotly_chart(px.bar(top_products, x='Product Name', y='Order Count', color='Product Name', text_auto=True,
                       color_discrete_sequence=px.colors.qualitative.Pastel,
                       template='simple_white'), use_container_width=True)

# Sales Map
# Sales Map
st.subheader("7. 🗺️ Sales Distribution Across US States (Map)")

# State to abbreviation mapping
us_state_abbrev = {
    'Alabama': 'AL', 'Alaska': 'AK', 'Arizona': 'AZ', 'Arkansas': 'AR',
    'California': 'CA', 'Colorado': 'CO', 'Connecticut': 'CT', 'Delaware': 'DE',
    'Florida': 'FL', 'Georgia': 'GA', 'Hawaii': 'HI', 'Idaho': 'ID',
    'Illinois': 'IL', 'Indiana': 'IN', 'Iowa': 'IA', 'Kansas': 'KS',
    'Kentucky': 'KY', 'Louisiana': 'LA', 'Maine': 'ME', 'Maryland': 'MD',
    'Massachusetts': 'MA', 'Michigan': 'MI', 'Minnesota': 'MN', 'Mississippi': 'MS',
    'Missouri': 'MO', 'Montana': 'MT', 'Nebraska': 'NE', 'Nevada': 'NV',
    'New Hampshire': 'NH', 'New Jersey': 'NJ', 'New Mexico': 'NM', 'New York': 'NY',
    'North Carolina': 'NC', 'North Dakota': 'ND', 'Ohio': 'OH', 'Oklahoma': 'OK',
    'Oregon': 'OR', 'Pennsylvania': 'PA', 'Rhode Island': 'RI', 'South Carolina': 'SC',
    'South Dakota': 'SD', 'Tennessee': 'TN', 'Texas': 'TX', 'Utah': 'UT',
    'Vermont': 'VT', 'Virginia': 'VA', 'Washington': 'WA', 'West Virginia': 'WV',
    'Wisconsin': 'WI', 'Wyoming': 'WY'
}

# Multicolor Pastel Gradient (Custom Continuous Scale)
pastel_multicolor = [
    "#fbb4ae",  # soft red
    "#b3cde3",  # soft blue
    "#ccebc5",  # soft green
    "#decbe4",  # soft purple
    "#fed9a6",  # soft orange
    "#ffffcc",  # soft yellow
    "#e5d8bd",  # soft beige
    "#fddaec"   # soft pink
]

# Dropdown for selecting color scale
color_scale_option = st.selectbox(
    "🎨 Select Map Color Scale",
    ["Pastel", "Blues", "Viridis"]
)

# Define color scales
color_scales = {
    "Pastel": pastel_multicolor,
    "Blues": "Blues",
    "Viridis": "Viridis"
}

# Prepare map data
map_df = df_filtered.groupby("State")['Sales'].sum().reset_index()
map_df['State Code'] = map_df['State'].map(us_state_abbrev)

# Create map
fig_map = px.choropleth(
    map_df,
    locations="State Code",
    locationmode="USA-states",
    scope="usa",
    color="Sales",
    color_continuous_scale=color_scales[color_scale_option],
    hover_name="State",
    hover_data={"Sales": ":,.0f", "State Code": False},
    title=f"Sales Distribution Across US States ({color_scale_option} Scale)"
)

# Layout styling
fig_map.update_layout(
    geo=dict(bgcolor='rgba(0,0,0,0)'),
    paper_bgcolor='rgba(0,0,0,0)',
    margin=dict(l=0, r=0, t=50, b=0),
    coloraxis_colorbar=dict(
        title="Sales ($)",
        thickness=15,
        len=0.6,
        bgcolor='white'
    )
)

st.plotly_chart(fig_map, use_container_width=True)

# Sales vs Discount
st.subheader("8. 🎯 Sales vs Discount")
if 'Discount' in df_filtered.columns:
    st.plotly_chart(px.scatter(df_filtered, x='Discount', y='Sales', color='Category', size='Sales',
                               color_discrete_sequence=px.colors.qualitative.Pastel,
                               template='simple_white'), use_container_width=True)
elif 'Profit' in df_filtered.columns:
    st.plotly_chart(px.scatter(df_filtered, x='Profit', y='Sales', color='Category', size='Sales',
                               color_discrete_sequence=px.colors.qualitative.Pastel,
                               template='simple_white'), use_container_width=True)
else:
    st.warning("Neither 'Discount' nor 'Profit' columns are available for plotting.")

# Data Table
st.subheader("9. 📋 Interactive Sales Table")
columns_to_show = ['Order ID', 'Product Name', 'Category', 'Sales', 'Order Date']
if 'Discount' in df_filtered.columns:
    columns_to_show.insert(columns_to_show.index('Sales') + 1, 'Discount')
st.dataframe(df_filtered[columns_to_show])

# Forecast
st.subheader("10. 🔮 Sales Forecast and Sales by Category Over Time")
months = st.slider("Months Ahead", 1, 6, 3)
latest_sales = monthly['Sales'].iloc[-1]
avg_growth = monthly['Sales'].pct_change().mean()
forecast_vals = [latest_sales * (1 + avg_growth) ** i for i in range(1, months + 1)]
forecast_df = pd.DataFrame({'Month': [f"Month {i}" for i in range(1, months+1)], 'Forecast Sales': forecast_vals})
st.plotly_chart(px.bar(forecast_df, x='Month', y='Forecast Sales', text_auto=True,
                       color_discrete_sequence=px.colors.qualitative.Pastel,
                       template='simple_white'), use_container_width=True)

area_df = df_filtered.groupby(["Order Month", "Category"])["Sales"].sum().reset_index()
fig_area = px.area(area_df, x="Order Month", y="Sales", color="Category",
                   color_discrete_sequence=px.colors.qualitative.Pastel,
                   template='simple_white')
st.plotly_chart(fig_area, use_container_width=True)

# Insights
st.subheader("11. 💡 Insights Summary")
# st.markdown(f"""
# - **Top Categories**: `{', '.join(cat_sales.sort_values('Sales', ascending=False).head(2)['Category'])}`
# - **Strong Growth Region**: `{region}`
# - **Predicted next-month sales**: `${int(forecast_vals[0]):,}`
# - **High discount zones** tend to show reduced profitability in scatter plot
# """)

st.markdown(f"""
- **Top Performing Categories**: `{', '.join(cat_sales.sort_values('Sales', ascending=False).head(2)['Category'])}`
- **Top City by Sales**: `{top_cities.iloc[0]['City']}`
- **Forecasted Sales Next Month**: `${forecast_df.iloc[0]['Forecast Sales']:,.0f}`
- **Shipping Mode Trends**: Vary by segment, with **{df_filtered['Ship Mode'].mode()[0]}** most popular.
""")
