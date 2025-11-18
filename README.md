📘 Mock Depo Rate API

這個專案是一個使用 Flask 建立的輕量級 Mock Server，用來模擬客戶端呼叫的
Depo Rate API。
依照使用者傳入的 QuoteSymbol（例如：TAIFX3、USD3M⋯）回傳對應的 Mock XML
報價。

可用於：

-   本地端測試
-   API 行為模擬
-   避免依賴正式 Depo Rate Server
-   前後端整合測試
-   自動化測試時的 Mock Service

------------------------------------------------------------------------

🚀 功能簡介

✔ 1. 模擬 Depo Rate API

路由格式參考：

-   USD → boardinfo
    /RMDS/boardinfo?QuoteSymbol=TAIFX3

-   其他幣別 → multiquote
    /RMDS/multiquote?QuoteSymbol=EUR3M

✔ 2. 依照 QuoteSymbol 回傳 XML

伺服器會根據傳入的 QuoteSymbol 自動組出對應 XML。

✔ 3. 支援自訂 XML Mock

可在 xml/ 資料夾新增或修改 XML 檔案，立即生效。

------------------------------------------------------------------------

📁 專案構造（建議）

    mock-deporate-api/
    │
    ├── app.py                 # Flask 主程式
    ├── requirements.txt       # 所需套件
    ├── README.md              # 本文件
    │
    └── xml/                   # XML 模板資料夾
        ├── TAIFX3.xml
        ├── USD1M.xml
        └── EUR1W.xml

------------------------------------------------------------------------

🔧 安裝流程

1️⃣ 安裝 Python（若尚未安裝）

檢查版本：

    python --version

------------------------------------------------------------------------

🐍 建立虛擬環境 .venv

2️⃣ 建立 .venv

Windows：

    python -m venv .venv

Mac / Linux：

    python3 -m venv .venv

------------------------------------------------------------------------

3️⃣ 啟動虛擬環境

Windows：

    .venv\Scripts\activate

Mac / Linux：

    source .venv/bin/activate

成功後你會看到：

    (.venv)

------------------------------------------------------------------------

4️⃣ 安裝套件

    pip install -r requirements.txt

------------------------------------------------------------------------

▶️ 啟動 Mock Server

    python main.py

預設服務位置：

    http://localhost:5000

------------------------------------------------------------------------

🧪 測試 API

🔹 USD 報價 (boardinfo)

    http://localhost:5000/RMDS/boardinfo?QuoteSymbol=TAIFX3

範例回傳：

    <?xml version="1.0" encoding="UTF-8"?>
    <QuoteReturn>
        <Header>
            <Time>10:07</Time>
            <Date>18NOV2025</Date>
            <Source>Taipei Forex Inc.</Source>
            <Symbol>TAIFX3</Symbol>
            <Product>USD DEPO</Product>
        </Header>

        <Rates>
            <Rate Tenor="O/N"  Bid="3.920" Ask="3.970"/>
            <Rate Tenor="1W"   Bid="3.970" Ask="4.020"/>
            <Rate Tenor="1M"   Bid="4.010" Ask="4.110"/>
            <Rate Tenor="2M"   Bid="4.130" Ask="4.230"/>
            <Rate Tenor="3M"   Bid="4.130" Ask="4.230"/>
            <Rate Tenor="6M"   Bid="3.890" Ask="3.990"/>
            <Rate Tenor="12M"  Bid="3.840" Ask="3.940"/>
        </Rates>

        <TWDInfo>
            <Last>31.188</Last>
            <Open>31.210</Open>
            <High>31.235</High>
            <Low>31.173</Low>
            <Close>31.200</Close>
        </TWDInfo>
    </QuoteReturn>

------------------------------------------------------------------------

🔹 其他幣別報價 (multiquote)

    http://localhost:5000/RMDS/multiquote?QuoteSymbol=USD3M

範例回傳：

    <?xml version="1.0" encoding="UTF-8"?>
    <Exchange>
        <Cur>
            <GMTtime>02:12</GMTtime>
            <Name>EURSWD</Name>
            <ASK>+2.12</ASK>
            <BID>+1.87</BID>
            <HIGH>+1.95</HIGH>
            <LOW>+1.87</LOW>
            <PCTCHNG>-0.00</PCTCHNG>
            <PRIMACT_1>+1.87</PRIMACT_1>
        </Cur>
    </Exchange>

------------------------------------------------------------------------

🧩 自訂 Mock XML

XML 檔案放置規則：

-   USD：

    xml/TAIFX3.xml

-   其他幣別：

    xml/{Currency}{Tenor}.xml

程式會自動依據 QuoteSymbol 載入 XML。

------------------------------------------------------------------------
