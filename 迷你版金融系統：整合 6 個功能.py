# ====== 迷你版金融系統：六個功能 + 選單式 system ======
from collections import deque
import heapq

# =========================================================
# 1. Stack 用於交易復原（Undo Trading）
# =========================================================

history = []  # 當作 stack，存放「過去的 position 狀態」
position = {'shares': 0}  # 目前持股狀況


def show_position():
    """印出目前持股"""
    print(f"目前持股 shares = {position['shares']}")


def apply_trade(qty):
    """
    執行一筆交易：
    qty > 0 表示買進，qty < 0 表示賣出
    在修改 position 之前，先把「舊的狀態」推進 stack
    """
    history.append(position.copy())  # 存舊狀態
    position['shares'] += qty
    print(f"執行交易 qty = {qty}")
    show_position()


def undo():
    """
    復原上一個狀態：
    從 stack (history) 把最後一個狀態拿出來，覆蓋回 position
    """
    if not history:
        print("沒有可以復原的紀錄了。")
        return

    last_state = history.pop()
    position.update(last_state)
    print("已復原到上一個狀態：")
    show_position()


def demo_stack_undo():
    """Demo 1：Stack 交易復原"""
    print("\n===== Demo 1：Stack 交易復原 (Undo Trading) =====")

    # 先重設狀態，避免之前 demo 殘留
    history.clear()
    position['shares'] = 0

    show_position()        # 初始 0 股

    apply_trade(10)        # 買 10 股 -> shares = 10
    apply_trade(5)         # 再買 5 股 -> shares = 15
    apply_trade(-3)        # 賣 3 股  -> shares = 12

    print("\n--- 執行一次 undo ---")
    undo()                 # 回到 shares = 15

    print("\n--- 再 undo ---")
    undo()                 # 回到 shares = 10

    print("\n--- 再 undo ---")
    undo()                 # 回到 shares = 0

    print("\n--- 再 undo（已無紀錄） ---")
    undo()                 # 提示沒有可復原的紀錄


# =========================================================
# 2. Queue 模擬訂單排隊
# =========================================================

order_queue = deque()  # 訂單佇列


def new_order(order_id, side, price, qty):
    """
    加入新訂單到 Queue。
    order_id: 訂單 ID
    side: 'BUY' or 'SELL'
    price: 價格
    qty: 數量
    """
    order = {
        'order_id': order_id,
        'side': side,
        'price': price,
        'qty': qty
    }
    order_queue.append(order)
    print(f"[加入訂單] {order}")


def process_order():
    """取出 queue 最前面的訂單。"""
    if not order_queue:
        print("沒有訂單可以處理。")
        return None
    order = order_queue.popleft()
    print(f"[處理訂單] {order}")
    return order


def demo_queue_orders():
    """Demo 2：Queue 訂單排隊"""
    print("\n===== Demo 2：Queue 訂單排隊 =====")

    # 重設 queue
    order_queue.clear()

    new_order(1, 'BUY', 100, 10)
    new_order(2, 'SELL', 101, 5)
    new_order(3, 'BUY', 99, 20)

    print("\n--- 開始依序處理訂單 ---")
    process_order()
    process_order()
    process_order()
    process_order()  # 檢查空 queue


# =========================================================
# 3. Priority Queue + 撮合（Matching）
# =========================================================

# 買單：max-heap，用負價格模擬
buy_heap = []   # 元素格式：(-price, order_id, qty)

# 賣單：min-heap
sell_heap = []  # 元素格式：(price, order_id, qty)


def add_buy(order_id, price, qty):
    """加入一筆買單到 buy_heap（max-heap 模擬）"""
    heapq.heappush(buy_heap, (-price, order_id, qty))
    print(f"[新增買單] id={order_id}, price={price}, qty={qty}")


def add_sell(order_id, price, qty):
    """加入一筆賣單到 sell_heap（min-heap）"""
    heapq.heappush(sell_heap, (price, order_id, qty))
    print(f"[新增賣單] id={order_id}, price={price}, qty={qty}")


def match_orders():
    """
    進行撮合：
    只要最高買價 >= 最低賣價，就持續成交
    """
    trades = []  # 用來記錄所有成交紀錄

    while buy_heap and sell_heap:
        # 取出目前最好的買單與賣單（但先不 pop）
        best_buy_price, buy_id, buy_qty = buy_heap[0]
        best_sell_price, sell_id, sell_qty = sell_heap[0]

        # 注意：best_buy_price 是負的，要轉回正的
        buy_price = -best_buy_price
        sell_price = best_sell_price

        # 如果買價 < 賣價，表示無法成交，直接結束
        if buy_price < sell_price:
            print(f"[不成交] buy_id={buy_id}, sell_id={sell_id}, "
            f"price={trade_price}, qty={trade_qty}")
            break

        # 可以成交！
        trade_qty = min(buy_qty, sell_qty)   # 成交數量
        trade_price = sell_price            # 成交價格用賣方價格

        print(f"[成交] buy_id={buy_id}, sell_id={sell_id}, "
              f"price={trade_price}, qty={trade_qty}")

        trades.append({
            'buy_id': buy_id,
            'sell_id': sell_id,
            'price': trade_price,
            'qty': trade_qty
        })

        # 更新剩餘數量
        buy_qty -= trade_qty
        sell_qty -= trade_qty

        # 先把原本的 heap 頂端 pop 掉
        heapq.heappop(buy_heap)
        heapq.heappop(sell_heap)

        # 如果買單還有剩，就用剩下的數量再 push 回去
        if buy_qty > 0:
            heapq.heappush(buy_heap, (-buy_price, buy_id, buy_qty))

        # 如果賣單還有剩，也 push 回去
        if sell_qty > 0:
            heapq.heappush(sell_heap, (sell_price, sell_id, sell_qty))

    return trades


def demo_priority_matching():
    """Demo 3：Priority Queue 撮合"""
    print("\n===== Demo 3：Priority Queue 撮合 (Order Matching) =====")

    # 重設 heap
    buy_heap.clear()
    sell_heap.clear()

    # 加一些買單與賣單（刻意設計可以成交）
    add_buy(1, 100, 10)   # 買 10 at 100
    add_buy(2, 102, 5)    # 買 5 at 102
    add_buy(3, 101, 8)    # 買 8 at 101

    add_sell(4, 99, 7)    # 賣 7 at 99
    add_sell(5, 101, 3)   # 賣 3 at 101
    add_sell(6, 103, 4)   # 賣 4 at 103 （這張多半不會被成交）

    print("\n=== 開始撮合 ===")
    trades = match_orders()

    print("\n=== 成交紀錄 ===")
    for t in trades:
        print(t)

    print("\n=== 撮合後剩餘掛單 ===")
    print("buy_heap:", buy_heap)
    print("sell_heap:", sell_heap)

    print("\n=== 成交紀錄 ===")
    for t in trades:
        print(t)


# =========================================================
# 4. Hash Table：投資組合管理 (Portfolio Management)
# =========================================================

# 用 dict 當作 Hash Table：symbol -> position
portfolio = {}  # 會在 demo 裡重設


def show_portfolio():
    """印出目前所有部位"""
    print("\n=== 目前投資組合 (portfolio) ===")
    if not portfolio:
        print("(目前沒有任何持股)")
        return
    for symbol, pos in portfolio.items():
        print(f"{symbol}: shares={pos['shares']}, "
              f"avg_cost={pos['avg_cost']:.2f}, "
              f"realized_pnl={pos['realized_pnl']:.2f}")


def apply_trade_to_portfolio(trade):
    """
    根據一筆成交紀錄，更新 portfolio。
    trade 格式：
    {
        'symbol': '2330',
        'side': 'BUY' 或 'SELL',
        'price': 成交價格,
        'qty': 成交股數
    }
    """
    symbol = trade['symbol']
    side = trade['side']
    price = trade['price']
    qty = trade['qty']

    # 如果這個 symbol 還沒出現在 portfolio，先建立一個空的部位
    if symbol not in portfolio:
        portfolio[symbol] = {
            'shares': 0,
            'avg_cost': 0.0,
            'realized_pnl': 0.0
        }

    pos = portfolio[symbol]

    if side == 'BUY':
        # 買進：更新均價與股數
        old_shares = pos['shares']
        old_cost = pos['avg_cost']

        new_shares = old_shares + qty

        if new_shares == 0:
            pos['shares'] = 0
            pos['avg_cost'] = 0.0
        else:
            # 新均價 = (原來持有成本總額 + 新買進金額) / 新股數
            total_cost = old_shares * old_cost + qty * price
            new_avg_cost = total_cost / new_shares

            pos['shares'] = new_shares
            pos['avg_cost'] = new_avg_cost

    elif side == 'SELL':
        # 賣出：股數減少，計算已實現損益
        if qty > pos['shares']:
            print(f"[警告] 賣出股數超過持有股數：symbol={symbol}")
            qty = pos['shares']  # 最多只賣現有股數

        # 已實現損益： (成交價 - 成本價) * 股數
        pnl = (price - pos['avg_cost']) * qty
        pos['realized_pnl'] += pnl

        pos['shares'] -= qty

        # 如果賣到變 0 股，可以視情況把 avg_cost 歸零
        if pos['shares'] == 0:
            pos['avg_cost'] = 0.0

    else:
        print(f"[錯誤] 未知的 side: {side}")


def demo_portfolio():
    """Demo 4：Hash Table 投資組合管理"""
    print("\n===== Demo 4：Hash Table 投資組合管理 (Portfolio Management) =====")

    # 重設 portfolio
    portfolio.clear()

    # 設計幾筆假交易（可以想像是撮合後產生的成交）
    trades = [
        {'symbol': '2330', 'side': 'BUY',  'price': 550, 'qty': 10},
        {'symbol': '2330', 'side': 'BUY',  'price': 560, 'qty': 5},
        {'symbol': '2330', 'side': 'SELL', 'price': 570, 'qty': 8},
        {'symbol': '2317', 'side': 'BUY',  'price': 100, 'qty': 20},
        {'symbol': '2317', 'side': 'SELL', 'price': 95,  'qty': 5},
    ]

    print("=== 逐筆套用成交紀錄 ===")
    for t in trades:
        print(f"\n[套用成交] {t}")
        apply_trade_to_portfolio(t)
        show_portfolio()


# =========================================================
# 5. Deque + Moving Average（移動平均）
# =========================================================

class MovingAverage:
    """
    使用 deque 實作簡單的移動平均 (Moving Average) 指標。
    """

    def __init__(self, window_size):
        self.window_size = window_size          # N 日均線中的 N
        self.window = deque()                   # 存最近 N 筆價格
        self.current_sum = 0.0                  # 窗口內價格總和

    def update(self, price):
        """
        吃進一個新的價格，更新移動平均。
        回傳目前的移動平均值（如果資料數量還不足 N，則回傳 None）
        """
        # 新價加入 deque 和總和
        self.window.append(price)
        self.current_sum += price

        # 如果超過視窗大小，就把最舊的一筆移除
        if len(self.window) > self.window_size:
            oldest = self.window.popleft()
            self.current_sum -= oldest

        # 如果目前資料還不滿 N 筆，回傳 None
        if len(self.window) < self.window_size:
            return None

        # 正常情況：回傳 N 日均線
        return self.current_sum / self.window_size


def demo_moving_average():
    """Demo 5：Deque + Moving Average"""
    print("\n===== Demo 5：Deque + 移動平均 (Moving Average) =====")

    prices = [100, 102, 101, 103, 104, 106, 108]
    ma5 = MovingAverage(window_size=5)

    print("價格\t5日均線")
    for p in prices:
        value = ma5.update(p)
        if value is None:
            print(f"{p}\t資料不足 (尚未形成完整5日均線)")
        else:
            print(f"{p}\t{value:.2f}")


# =========================================================
# 6. Graph：銀行間資金流動網路
# =========================================================

# 用 dict + list 做 adjacency list
bank_graph = {
    # 'BankA': ['BankB', 'BankC']
}


def add_exposure(from_bank, to_bank):
    """加入一條銀行之間的資金曝險（有向邊）"""
    if from_bank not in bank_graph:
        bank_graph[from_bank] = []
    bank_graph[from_bank].append(to_bank)
    print(f"[加入曝險關係] {from_bank} → {to_bank}")


def show_graph():
    print("\n=== 銀行曝險網路（Adjacency List） ===")
    for bank, neighbors in bank_graph.items():
        print(f"{bank} → {neighbors}")


def contagion(start_bank):
    """
    從 start_bank 開始做 DFS，
    找出所有會受到它倒閉影響的銀行。
    """
    visited = set()

    def dfs(bank):
        if bank not in bank_graph:
            return
        for neighbor in bank_graph[bank]:
            if neighbor not in visited:
                visited.add(neighbor)
                dfs(neighbor)

    dfs(start_bank)
    return visited


def demo_bank_graph():
    """Demo 6：Graph 銀行間資金流動網路 + 風險傳染"""
    print("\n===== Demo 6：Graph 銀行間資金流動網路 =====")

    # 重設 graph
    bank_graph.clear()

    # 建立一些銀行之間的曝險關係
    add_exposure("BankA", "BankB")
    add_exposure("BankA", "BankC")
    add_exposure("BankB", "BankE")
    add_exposure("BankC", "BankD")
    add_exposure("BankD", "BankE")

    show_graph()

    print("\n=== 模擬倒閉傳染（BankB 倒閉） ===")
    affected = contagion("BankB")
    print("BankB 倒閉會影響的銀行：",affected )


# =========================================================
# 主程式：選單系統
# =========================================================

def print_menu():
    print("\n========== 迷你版金融系統 ==========")
    print("1. Stack 交易復原 (Undo Trading)")
    print("2. Queue 訂單排隊 (Order Queue)")
    print("3. Priority Queue 撮合 (Order Matching)")
    print("4. Hash Table 投資組合管理 (Portfolio)")
    print("5. Deque + 移動平均 (Moving Average)")
    print("6. Graph 銀行間資金流動網路 (Bank Network)")
    print("end. 結束系統")
    print("====================================")


def main():
    while True:
        print_menu()
        cmd = input("請輸入指令 (1-6 或 end): ").strip().lower()

        if cmd == "1":
            demo_stack_undo()
        elif cmd == "2":
            demo_queue_orders()
        elif cmd == "3":
            demo_priority_matching()
        elif cmd == "4":
            demo_portfolio()
        elif cmd == "5":
            demo_moving_average()
        elif cmd == "6":
            demo_bank_graph()
        elif cmd == "end":
            print("系統結束，再見。")
            break
        else:
            print("無效指令，請重新輸入。")


if __name__ == "__main__":
    main()
