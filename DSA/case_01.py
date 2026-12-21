def case_01(visitor_ids):
    dict = {}
    for visitor_id in visitor_ids:
        if visitor_id not in dict:
            dict[visitor_id] = 1
        else:
            return visitor_id


visitor_ids = [4,7,2,7,9]
print(case_01(visitor_ids))