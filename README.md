# 🚀 Crypto Bloomberg-Style Terminal Dashboard (Power BI + Python)

A high-density, dark-themed financial terminal dashboard built using **Python** for data extraction and **Power BI** for visualization, inspired by the Bloomberg Terminal aesthetic.

## 📊 Dashboard Preview
![Dashboard](dashboard.png)

## 🔧 Tech Stack
- **Data Source:** Binance Spot API (public endpoints)
- **Extraction:** Python (`python-binance`, `pandas`)
- **Visualization:** Power BI Desktop
- **DAX Measures:** Latest Open, High, Low, Close

## 🎯 Features
- Multi-asset tracking (BTC, ETH, BNB, SOL, XRP)
- Dark terminal UI with amber accents (`#0A0E1A`, `#FFA02F`)
- Logarithmic price scaling for multi-asset comparison
- Dynamic symbol slicer
- Volume & Price Action charts

## 🚀 How to Run
1. Install Python dependencies:
   ```bash
   pip install python-binance pandas
2. Run the data script:
   ```bash
   python get_data.py
3. Open Crypto_Bloomberg_Terminal.pbix in Power BI Desktop

4. Click Refresh to load latest data
---
## 📈 Key Insights
- BTC volatility vs altcoin movement
- Volume spikes aligned with price drops
- Clean comparison using log scale