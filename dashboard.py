import streamlit as st

st.set_page_config(
    page_title="FX & Metals Dashboard",
    page_icon="💹",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---- PAGE STYLE ----
dark_css = """
<style>
body {
    background-color: #0e1117;
    color: white;
}
header, footer {
    visibility: hidden;
}
</style>
"""
st.markdown(dark_css, unsafe_allow_html=True)

# ---- HEADER ----
st.markdown("<h1 style='text-align:center;'>EUR/USD & XAU/USD Dashboard</h1>", unsafe_allow_html=True)
st.markdown("---")

# ---- TRADINGVIEW WIDGETS ----
st.markdown("### 📈 EUR/USD Chart")
st.components.v1.html(
    """
    <div class="tradingview-widget-container">
      <div id="tradingview_eurusd"></div>
      <script type="text/javascript" src="[s3.tradingview.com](https://s3.tradingview.com/tv.js)"></script>
      <script type="text/javascript">
      new TradingView.widget({
          "width": "100%",
          "height": 500,
          "symbol": "OANDA:EURUSD",
          "interval": "60",
          "timezone": "Etc/UTC",
          "theme": "dark",
          "style": "1",
          "enable_publishing": false,
          "hide_top_toolbar": false,
          "hide_legend": false,
          "save_image": false,
          "container_id": "tradingview_eurusd"
      });
      </script>
    </div>
    """,
    height=520,
)

st.markdown("### 🪙 Gold (XAU/USD) Chart")
st.components.v1.html(
    """
    <div class="tradingview-widget-container">
      <div id="tradingview_gold"></div>
      <script type="text/javascript" src="[s3.tradingview.com](https://s3.tradingview.com/tv.js)"></script>
      <script type="text/javascript">
      new TradingView.widget({
          "width": "100%",
          "height": 500,
          "symbol": "OANDA:XAUUSD",
          "interval": "60",
          "timezone": "Etc/UTC",
          "theme": "dark",
          "style": "1",
          "enable_publishing": false,
          "hide_top_toolbar": false,
          "hide_legend": false,
          "save_image": false,
          "container_id": "tradingview_gold"
      });
      </script>
    </div>
    """,
    height=520,
)

st.markdown("---")
st.caption("Live charts powered by TradingView | Built with Streamlit")
