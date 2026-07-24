# API

All JSON responses use `{ "ok": boolean, "data": ... }` for success and `{ "ok": false, "error": "message" }` for errors. Item creation accepts only `product_id` and `manufacturer`; static item details are saved from lookup, while production status is refreshed on each read.
