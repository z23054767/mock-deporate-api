from flask import Flask, Response, jsonify, request
from dotenv import load_dotenv
import os

# 載入 .env
load_dotenv()

app = Flask(__name__)


# ===== 測試 API =====
@app.route("/healthCheck", methods=["GET"])
def test_api():
    return jsonify({"message": "Mock Depo Rate API is running!", "status": "OK"})



# ===== Others Depo Rate API =====
@app.route("/RMDS/multiquote", methods=["GET"])
def rmds_multiquote():
    # 取除 QuoteSymbol 尾部等號
    quote_symbol = request.args.get("QuoteSymbol", "").replace("=", "")

    # 組合檔案路徑 xml/TAIFX3.xml
    xml_path = os.path.join("xml", f"{quote_symbol}.xml")

    # 若檔案不存在 → 回傳簡單錯誤 XML
    if not os.path.exists(xml_path):
        return Response(
            f"""<?xml version="1.0"?>
            <Error>
                <Message>XML file not found for QuoteSymbol: {quote_symbol}</Message>
            </Error>
            """,
            mimetype="application/xml",
            status=404,
        )

    # 讀取 XML 內容
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_content = f.read()

    # 回傳 XML
    return Response(xml_content, mimetype="application/xml")


# ===== USD Depo Rate API =====
@app.route("/RMDS/boardinfo", methods=["GET"])
def rmds_boardinfo():
    quote_symbol = request.args.get("QuoteSymbol", "")

    # 組合檔案路徑 xml/TAIFX3.xml
    xml_path = os.path.join("xml", f"{quote_symbol}.xml")

    # 若檔案不存在 → 回傳簡單錯誤 XML
    if not os.path.exists(xml_path):
        return Response(
            f"""<?xml version="1.0"?>
            <Error>
                <Message>XML file not found for QuoteSymbol: {quote_symbol}</Message>
            </Error>
            """,
            mimetype="application/xml",
            status=404,
        )

    # 讀取 XML 內容
    with open(xml_path, "r", encoding="utf-8") as f:
        xml_content = f.read()

    # 回傳 XML
    return Response(xml_content, mimetype="application/xml")


# ===== 啟動 Server =====
if __name__ == "__main__":
    port = int(os.getenv("PORT", 8080))  # 預設 8080
    app.run(host="0.0.0.0", port=port, debug=True)
