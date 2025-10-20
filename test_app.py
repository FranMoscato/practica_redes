import unittest
import os
from compras import *
import json

class TestApp(unittest.TestCase):

    def test_compras(self):

        expected_output={
        "subtotal": 30.0,
        "applied_discount": 3.0,
        "item_taxes": [
            {
                "id": 1,
                "tax": 1.8
            },
            {
                "id": 2,
                "tax": 3.6
            }
        ],
        "total_taxes": 5.4,
        "final_total": 32.4
        }

        current_dir = os.getcwd()
        folder_path = os.path.join(current_dir,"files","input_test.json")

        with open(folder_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        if data['discount'] == 'student':
            context = Context(ConcreteStrategyStudent())
        elif data['discount'] == 'BlackFriday':
            context = Context(ConcreteStrategyBlackFriday())
        else:
            context = Context(ConcreteStrategyNoDiscount())

        self.assertDictEqual(expected_output,context.do_some_business_logic(data['items']))

if __name__ == '__main__':
    unittest.main()