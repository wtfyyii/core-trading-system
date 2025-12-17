# 簡易版證券商核心交易系統

> **資料結構期末專題｜Data Structures Final Project**  
> 以「證券商核心交易系統（Core Trading System）」為藍本，示範經典資料結構在金融系統中的實際應用。

---

## 📌 專題簡介（Project Overview）

本專題模擬金融業中常見的「證券商核心交易系統」，透過 **Python** 建構一個簡化但結構完整的模型，展示資料結構（Data Structures）如何支撐金融交易、投資組合管理與風險控管。

系統設計聚焦於三大核心子系統：

- **訂單管理系統（Order Management System, OMS）**
- **投資組合管理系統（Portfolio Management System, PMS）**
- **風險管理系統（Risk Management System, RMS）**

每一個子系統皆對應課程中所學的經典資料結構，並搭配具體金融情境進行說明與實作。

---

## 🏗 系統架構總覽（System Architecture）

```
簡易版證券商核心交易系統
│
├─ OMS（訂單管理系統）
│   ├─ Queue：訂單排隊（時間順序）
│   ├─ Priority Queue（Heap）：價格優先排序與撮合
│   └─ Stack：交易復原（Undo Trading）
│
├─ PMS（投資組合管理系統）
│   └─ Hash Table（dict）：持股、成本、損益管理
│
└─ RMS（風險管理系統）
    ├─ Deque：移動平均（Moving Average）
    └─ Graph：銀行間資金曝險與風險傳染
```

---

## 🔧 功能模組與資料結構說明

### 1️⃣ 訂單管理系統（OMS）

#### Queue：訂單排隊
- **資料結構特性**：FIFO（First-In-First-Out）
- **金融應用**：模擬訂單進入撮合引擎前的等待區

#### Priority Queue（Heap）：訂單撮合
- **資料結構特性**：O(log n) 插入與取出最優先元素
- **金融應用**：
  - 買單：價格高者優先（Max-Heap）
  - 賣單：價格低者優先（Min-Heap）
  - 模擬限價單市場（Limit Order Book）撮合邏輯

#### Stack：交易復原（Undo Trading）
- **資料結構特性**：LIFO（Last-In-First-Out）
- **金融應用**：模擬錯誤下單後的交易回復機制

---

### 2️⃣ 投資組合管理系統（PMS）

#### Hash Table（dict）：投資組合管理
- **資料結構特性**：平均 O(1) 查詢效率
- **金融應用**：
  - 以股票代碼（symbol）快速查詢持股
  - 計算加權平均成本（Average Cost）
  - 記錄已實現損益（Realized PnL）

---

### 3️⃣ 風險管理系統（RMS）

#### Deque：移動平均（Moving Average）
- **資料結構特性**：頭尾新增與刪除皆為 O(1)
- **金融應用**：即時計算 5 日、10 日等技術指標

#### Graph：銀行間資金曝險網路
- **資料結構特性**：Adjacency List 表示網路關係
- **金融應用**：
  - 模擬銀行間資金往來
  - 以 DFS 示範系統性風險與倒閉傳染

---

## ▶️ 執行方式（How to Run）

1. 確保已安裝 Python 3.x
2. 執行主程式：

```bash
python main.py
```

3. 依照終端機顯示的選單，輸入 `1–6` 體驗各功能模組

---

## 🎯 專題學習重點（Learning Outcomes）

- 將抽象的資料結構概念，對應至真實金融系統設計
- 理解「為什麼不同金融問題需要不同資料結構」
- 體會資料結構選擇對系統效率與可擴充性的影響

---

## 📚 使用技術（Technologies Used）

- Python 3
- Data Structures：Stack、Queue、Priority Queue、Hash Table、Deque、Graph

---

## 📌 備註

本專題為資料結構課程之期末專題，重點不在於完整重現真實交易所系統，而在於**清楚展示資料結構在金融場景中的角色與設計邏輯**。

