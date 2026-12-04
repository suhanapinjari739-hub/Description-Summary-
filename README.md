# Shipment Summary

This project reads order records from `orders.csv` and creates a shipment summary. It shows shipped revenue for each warehouse, counts cancelled and pending orders, and finds the warehouse with the most pending orders.

## How to open it

1. Keep all five project files together in the same folder.
2. Publish the folder using the steps in `PUBLISHING.md`, or open the page through a local web server.
3. Open `index.html` through the web server.
4. Wait until the page says it is ready.
5. Select **Run the summary** to run the Python program.
6. Select **Download summary.txt** to download the report.

An internet connection is needed to load Pyodide from its CDN.

## How to change the order data

1. Open `orders.csv` in a text editor or spreadsheet program.
2. Keep the column names in the first row: `order_id,warehouse,item,quantity,unit_price,status`.
3. Add, edit, or remove order rows. Use `Shipped`, `Pending`, or `Cancelled` for the status.
4. Save the file as `orders.csv` in the same folder as `index.html` and `shipment_summary.py`.
5. Refresh the page and run the summary again.
