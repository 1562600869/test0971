from ledger import FarmLedger


def _validate_amount(amount):
    if not isinstance(amount, int) or amount <= 0:
        print(f"错误：金额必须为正整数，当前值：{amount}")
        return False
    return True


def add_crop(args):
    ledger = FarmLedger()
    try:
        ledger.add_crop(
            name=args.name,
            crop_type=args.type,
            plot=args.plot,
            plant_date=args.plant_date,
            area=args.area
        )
    except ValueError as e:
        print(f"错误：{e}")
        return False
    print(f"成功添加作物：{args.name} ({args.type})")
    return True


def add_expense(args):
    if not _validate_amount(args.amount):
        return False
    ledger = FarmLedger()
    try:
        ledger.add_expense(
            crop=args.crop,
            exp_type=args.type,
            amount=args.amount,
            date=args.date,
            notes=args.notes if args.notes else ''
        )
    except ValueError as e:
        print(f"错误：{e}")
        return False
    print(f"成功添加支出：{args.crop} - {args.type} - ¥{args.amount}")
    return True


def add_income(args):
    if not _validate_amount(args.amount):
        return False
    ledger = FarmLedger()
    try:
        ledger.add_income(
            crop=args.crop,
            amount=args.amount,
            date=args.date,
            channel=args.channel
        )
    except ValueError as e:
        print(f"错误：{e}")
        return False
    print(f"成功添加收入：{args.crop} - {args.channel} - ¥{args.amount}")
    return True


def show_profit(args):
    ledger = FarmLedger()
    if not ledger.crop_exists(args.crop):
        print(f"未找到作物：{args.crop}，请先添加")
        return False
    
    expenses = ledger.get_crop_expenses(args.crop)
    incomes = ledger.get_crop_incomes(args.crop)
    profit_data = ledger.get_crop_profit(args.crop)
    
    print(f"\n===== {args.crop} 收支明细 =====")
    print(f"\n【支出记录】({len(expenses)} 条)")
    for e in expenses:
        print(f"  {e['date']} | {e['type']:4} | ¥{e['amount']:>8.2f} | {e['notes']}")
    
    print(f"\n【收入记录】({len(incomes)} 条)")
    for i in incomes:
        print(f"  {i['date']} | {i['channel']:4} | ¥{i['amount']:>8.2f}")
    
    print(f"\n【汇总】")
    print(f"  总支出：¥{profit_data['total_expense']:.2f}")
    print(f"  总收入：¥{profit_data['total_income']:.2f}")
    print(f"  毛利润：¥{profit_data['profit']:.2f}")
    if profit_data['total_income'] > 0:
        profit_rate = (profit_data['profit'] / profit_data['total_income']) * 100
        print(f"  利润率：{profit_rate:.1f}%")
    print()
    return True


def show_annual(args):
    ledger = FarmLedger()
    summary = ledger.get_annual_summary(args.year)
    
    print(f"\n===== {summary['year']} 年度收支汇总 =====")
    print(f"\n【总体情况】")
    print(f"  总支出：¥{summary['total_expense']:.2f}")
    print(f"  总收入：¥{summary['total_income']:.2f}")
    print(f"  净利润：¥{summary['net_profit']:.2f}")
    
    print(f"\n【支出分类统计】")
    for exp_type, amount in summary['expense_by_type'].items():
        print(f"  {exp_type:4}：¥{amount:.2f}")
    
    print(f"\n【收入渠道统计】")
    for channel, amount in summary['income_by_channel'].items():
        print(f"  {channel:4}：¥{amount:.2f}")
    
    print(f"\n【明细支出】({len(summary['expenses'])} 条)")
    for e in summary['expenses']:
        print(f"  {e['date']} | {e['crop']:4} | {e['type']:4} | ¥{e['amount']:>8.2f}")
    
    print(f"\n【明细收入】({len(summary['incomes'])} 条)")
    for i in summary['incomes']:
        print(f"  {i['date']} | {i['crop']:4} | {i['channel']:4} | ¥{i['amount']:>8.2f}")
    print()
    return True
