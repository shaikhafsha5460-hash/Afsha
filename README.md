# Shipment Summary

This project reads `orders.csv` and calculates shipped revenue for each warehouse, pending orders, and cancelled orders. It runs the Python program in your browser using Pyodide and lets you download the generated `summary.txt` file.

## How to open the page

- Keep all five project files in the same folder.
- Open the published GitHub Pages link in a browser.
- To test it on your computer, open a terminal in this folder and run `python -m http.server 8000`. Then visit `http://localhost:8000`.

The page needs an internet connection to load Pyodide.

## How to change the order data

Open `orders.csv` in a text editor or spreadsheet program. Keep the column names in the first row:

`order_id,warehouse,item,quantity,unit_price,status`

Add, edit, or remove order rows. Use `Shipped`, `Pending`, or `Cancelled` for the status. Save the file, reload the page, and run the summary again.
