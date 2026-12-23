# 班級：行銷二乙
# 姓名：鐘葦軒
# 學號：D1446021

ads = [
    {"campaign": " A_Search ", "impressions": 1000,
     "clicks": 30, "cost": 600, "orders": 6},
    {"campaign": "B_Social", "impressions": 2000,
     "clicks": 40, "cost": 600, "orders": 3},
    {"campaign": "C_Video", "impressions": 0,
     "clicks": 0, "cost": 0, "orders": 0},
    {"campaign": "D_Email", "impressions": 500,
     "clicks": 20, "cost": 200, "orders": 0},
    {"campaign": "E_Retarget", "impressions": 1000,
     "clicks": 40, "cost": 900, "orders": 6},
    {"campaign": "F_Event", "impressions": 1000,
     "clicks": 0, "cost": 0, "orders": 0},
]
CTR_MIN = 0.03
CPA_LIMIT = 100


def calc_metrics(impressions, clicks, cost, orders):
    # 分母為零時，以 None 表示無法計算
    ctr = clicks / impressions if impressions != 0 else None
    cpa = cost / orders if orders != 0 else None
    return ctr, cpa


def decide(impressions, ctr, cpa, ctr_min=0.03, cpa_limit=100):
    if impressions == 0:
        return "尚無曝光"
    elif ctr >= ctr_min and cpa is not None and cpa <= cpa_limit:
        return "加碼"
    elif ctr >= ctr_min:
        return "觀察轉換"
    else:
        return "換素材"


def show_ctr(ctr):
    return "NA" if ctr is None else f"{ctr:.2%}"


def show_cpa(cpa):
    return "NA" if cpa is None else f"{cpa:.2f}"


def analyze_ads(test_name, records, ctr_min, cpa_limit):
    # 每次測試都重新初始化
    add_list = []
    counts = {"尚無曝光": 0, "加碼": 0, "觀察轉換": 0, "換素材": 0}
    total_impressions = 0
    total_clicks = 0
    total_cost = 0
    total_orders = 0

    print(f"===== {test_name} =====")
    print(f"門檻：CTR_MIN={ctr_min:.2f}（{ctr_min:.2%}），CPA_LIMIT={cpa_limit:.2f}")

    for ad in records:
        campaign = ad["campaign"].strip().lower()
        impressions = ad["impressions"]
        clicks = ad["clicks"]
        cost = ad["cost"]
        orders = ad["orders"]

        ctr, cpa = calc_metrics(impressions, clicks, cost, orders)
        suggestion = decide(impressions, ctr, cpa, ctr_min, cpa_limit)
        counts[suggestion] += 1
        if suggestion == "加碼":
            add_list.append(campaign)

        total_impressions += impressions
        total_clicks += clicks
        total_cost += cost
        total_orders += orders
        print(f"{campaign}  CTR={show_ctr(ctr)}  CPA={show_cpa(cpa)}  建議={suggestion}")

    overall_ctr, overall_cpa = calc_metrics(
        total_impressions, total_clicks, total_cost, total_orders
    )
    print("----- 整體摘要 -----")
    print(f"廣告數：{len(records)}")
    for suggestion, count in counts.items():
        print(f"{suggestion}：{count} 支")
    print(f"分類合計：{sum(counts.values())}")
    print(f"加碼名單：{add_list}")
    print(f"總曝光：{total_impressions}")
    print(f"總點擊：{total_clicks}")
    print(f"總花費：{total_cost} 元")
    print(f"總訂單：{total_orders}")
    print(f"整體 CTR：{show_ctr(overall_ctr)}")
    print(f"整體 CPA：{show_cpa(overall_cpa)}")


analyze_ads("測試一", ads, CTR_MIN, CPA_LIMIT)

analyze_ads("測試二", ads, 0.04, CPA_LIMIT)

analyze_ads("測試三", [ads[2]], CTR_MIN, CPA_LIMIT)

analyze_ads("測試四", [], CTR_MIN, CPA_LIMIT)
