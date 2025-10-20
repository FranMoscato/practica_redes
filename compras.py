from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List
import os
import json


class Context():

    def __init__(self, strategy: Discount_Strategy) -> None:
        """
        Usually, the Context accepts a strategy through the constructor, but
        also provides a setter to change it at runtime.
        """
        self._strategy = strategy

    @property
    def strategy(self) -> Discount_Strategy:
        """
        The Context maintains a reference to one of the Strategy objects. 
        """

        return self._strategy

    @strategy.setter
    def strategy(self, strategy: Discount_Strategy) -> None:
        """
        Usually, the Context allows replacing a Strategy object at runtime.
        """
        self._strategy = strategy

    def do_some_business_logic(self,data,current_dir) -> None:
        """
        The Context delegates some work to the Strategy object instead of
        implementing multiple versions of the algorithm on its own.
        """

        subtotal=0
        discounted=0
        list_item=[]
        total_tax=0

        for items in data:
            subtotal+=float(items['price'])
            price_discounted=self._strategy.apply_discount(items['price'])
            discounted+=price_discounted
            id=items["id"]

            if items["product_category"] in ('imported_car','cellphone','computer '):
                items = Item(IVA_Importado())
            elif items["product_category"]=='food_item':
                items = Item(NoTax())
            else:
                items = Item(IVA())

            prod_tax=items._strategy.apply_tax(price_discounted)
            total_tax+=prod_tax
            
            list_item.append({"id":id,"tax":prod_tax})
        
        final = {
            "subtotal": subtotal,
            "applied_discount": subtotal-discounted,
            "item_taxes": list_item,
            "total_taxes": total_tax,
            "final_total": discounted+total_tax
        }

        return final

# Lo siguiente es un contexto pero para cada articulo en si
class Item():

    def __init__(self, strategy: TaxStrategy) -> None:
        self._strategy = strategy

    @property
    def strategy(self) -> TaxStrategy:
        """
        The Context maintains a reference to one of the Strategy objects. 
        """

        return self._strategy
    

# Estrategias de descuento
class Discount_Strategy(ABC):
    """
    The Strategy interface declares operations common to all supported versions
    of some algorithm.
    """

    @abstractmethod
    def apply_discount(self, data: float):
        pass


class ConcreteStrategyStudent(Discount_Strategy):
    def apply_discount(self, value: float) -> float:
        return value*0.9


class ConcreteStrategyBlackFriday(Discount_Strategy):
    def apply_discount(self, value: float) -> float:
        return value*0.7
    
class ConcreteStrategyNoDiscount(Discount_Strategy):
    def apply_discount(self, value: float) -> float:
        return value
    

    
# Estrategias de impuesto

class TaxStrategy(ABC):
    """
    The Strategy interface declares operations common to all supported versions
    of some algorithm.
    """
    @abstractmethod
    def apply_tax(self, data: float):
        pass


class IVA_Importado(TaxStrategy):
    def apply_tax(self, value: float) -> float:
        return value*0.5

class IVA(TaxStrategy):
    def apply_tax(self, value: float) -> float:
        return value*0.2
    
class NoTax(TaxStrategy):
    def apply_tax(self, value: float) -> float:
        return value*0
    



if __name__ == "__main__":
    current_dir = os.getcwd()
    folder_path = os.path.join(current_dir, "input.json")

    with open(folder_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if data['discount'] == 'student':
        context = Context(ConcreteStrategyStudent())
    elif data['discount'] == 'BlackFriday':
        context = Context(ConcreteStrategyBlackFriday())
    else:
        context = Context(ConcreteStrategyNoDiscount())


    context.do_some_business_logic(data['items'],current_dir)
