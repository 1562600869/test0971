import json
import os
from typing import Dict, List, Any


class FarmLedger:
    EXPENSE_TYPES = ['种子', '农药', '化肥', '劳工', '农机', '其他']
    CROP_TYPES = ['水果', '蔬菜', '粮食', '经济作物']
    SALES_CHANNELS = ['市场', '直销', '电商']

    def __init__(self, path=None):
        self.path = path or os.path.expanduser('~/.farm_ledger.json')
        self._data = self._load()

    def _load(self) -> Dict[str, Any]:
        if os.path.exists(self.path):
            with open(self.path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {'crops': [], 'expenses': [], 'incomes': []}

    def _save(self) -> None:
        with open(self.path, 'w', encoding='utf-8') as f:
            json.dump(self._data, f, ensure_ascii=False, indent=2)

    def _validate_amount(self, amount: int) -> None:
        if not isinstance(amount, int) or amount <= 0:
            raise ValueError(f'金额必须为正整数，当前值：{amount}')

    def add_crop(self, name: str, crop_type: str, plot: str, plant_date: str, area: str) -> None:
        if crop_type not in self.CROP_TYPES:
            raise ValueError(f'作物类型必须是以下之一：{", ".join(self.CROP_TYPES)}')
        crop = {
            'name': name,
            'type': crop_type,
            'plot': plot,
            'plant_date': plant_date,
            'area': area
        }
        self._data['crops'].append(crop)
        self._save()

    def add_expense(self, crop: str, exp_type: str, amount: int, date: str, notes: str = '') -> None:
        if exp_type not in self.EXPENSE_TYPES:
            raise ValueError(f'支出类型必须是以下之一：{", ".join(self.EXPENSE_TYPES)}')
        self._validate_amount(amount)
        expense = {
            'crop': crop,
            'type': exp_type,
            'amount': amount,
            'date': date,
            'notes': notes
        }
        self._data['expenses'].append(expense)
        self._save()

    def add_income(self, crop: str, amount: int, date: str, channel: str) -> None:
        if channel not in self.SALES_CHANNELS:
            raise ValueError(f'销售渠道必须是以下之一：{", ".join(self.SALES_CHANNELS)}')
        self._validate_amount(amount)
        income = {
            'crop': crop,
            'amount': amount,
            'date': date,
            'channel': channel
        }
        self._data['incomes'].append(income)
        self._save()

    def get_crop_expenses(self, crop_name: str) -> List[Dict]:
        return [e for e in self._data['expenses'] if e['crop'] == crop_name]

    def get_crop_incomes(self, crop_name: str) -> List[Dict]:
        return [i for i in self._data['incomes'] if i['crop'] == crop_name]

    def get_crop_profit(self, crop_name: str) -> Dict[str, float]:
        expenses = self.get_crop_expenses(crop_name)
        incomes = self.get_crop_incomes(crop_name)
        total_expense = sum(e['amount'] for e in expenses)
        total_income = sum(i['amount'] for i in incomes)
        return {
            'total_expense': total_expense,
            'total_income': total_income,
            'profit': total_income - total_expense
        }

    def get_annual_summary(self, year: str) -> Dict[str, Any]:
        year_str = str(year)
        year_expenses = [e for e in self._data['expenses'] if e['date'].startswith(year_str)]
        year_incomes = [i for i in self._data['incomes'] if i['date'].startswith(year_str)]
        
        total_expense = sum(e['amount'] for e in year_expenses)
        total_income = sum(i['amount'] for i in year_incomes)
        
        expense_by_type = {}
        for e in year_expenses:
            expense_by_type[e['type']] = expense_by_type.get(e['type'], 0) + e['amount']
        
        income_by_channel = {}
        for i in year_incomes:
            income_by_channel[i['channel']] = income_by_channel.get(i['channel'], 0) + i['amount']
        
        return {
            'year': year,
            'total_expense': total_expense,
            'total_income': total_income,
            'net_profit': total_income - total_expense,
            'expense_by_type': expense_by_type,
            'income_by_channel': income_by_channel,
            'expenses': year_expenses,
            'incomes': year_incomes
        }

    def crop_exists(self, crop_name: str) -> bool:
        return any(c['name'] == crop_name for c in self._data['crops'])

    def get_all_crops(self) -> List[Dict]:
        return self._data['crops']
