import argparse
import sys
from commands import add_crop, add_expense, add_income, show_profit, show_annual
from ledger import FarmLedger


def main():
    parser = argparse.ArgumentParser(description='家庭农场账本管理工具')
    subparsers = parser.add_subparsers(dest='command', help='可用命令')

    parser_add_crop = subparsers.add_parser('add-crop', help='添加作物')
    parser_add_crop.add_argument('name', help='作物名称')
    parser_add_crop.add_argument('--type', required=True, choices=FarmLedger.CROP_TYPES, help='作物类型')
    parser_add_crop.add_argument('--plot', required=True, help='种植区域')
    parser_add_crop.add_argument('--plant-date', required=True, help='种植日期')
    parser_add_crop.add_argument('--area', required=True, help='种植面积')

    parser_expense = subparsers.add_parser('expense', help='添加支出')
    parser_expense.add_argument('--crop', required=True, help='作物名称')
    parser_expense.add_argument('--type', required=True, choices=FarmLedger.EXPENSE_TYPES, help='支出类型')
    parser_expense.add_argument('--amount', required=True, type=int, help='支出金额（正整数）')
    parser_expense.add_argument('--date', required=True, help='支出日期')
    parser_expense.add_argument('--notes', help='备注')

    parser_income = subparsers.add_parser('income', help='添加收入')
    parser_income.add_argument('--crop', required=True, help='作物名称')
    parser_income.add_argument('--amount', required=True, type=int, help='收入金额（正整数）')
    parser_income.add_argument('--date', required=True, help='收入日期')
    parser_income.add_argument('--channel', required=True, choices=FarmLedger.SALES_CHANNELS, help='销售渠道')

    parser_profit = subparsers.add_parser('profit', help='查看作物利润')
    parser_profit.add_argument('--crop', required=True, help='作物名称')

    parser_annual = subparsers.add_parser('annual', help='年度汇总')
    parser_annual.add_argument('--year', required=True, help='年份')

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(1)

    if args.command == 'add-crop':
        add_crop(args)
    elif args.command == 'expense':
        add_expense(args)
    elif args.command == 'income':
        add_income(args)
    elif args.command == 'profit':
        show_profit(args)
    elif args.command == 'annual':
        show_annual(args)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()
