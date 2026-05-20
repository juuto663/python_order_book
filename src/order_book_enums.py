from enum import Enum
import logging

logger = logging.getLogger(__name__)

class OrderType(Enum, str):
    GoodTillCancel,
    FillAndKill

class Side(Enum, str):
    Buy,
    Sell

class LevelInfo:
    def __init__(self, price: int, quantity: int):
        self.price = price
        self.quantity = quantity

class OrderBookLevelInfos
    def __init__(self, bids: LevelInfo, asks: LevelInfo):
        self._bids = bids
        self._asks = asks

    @property
    def bids(self):
        return self._bids

    @property
    def asks(self):
        return self._asks

class Order:
    def __init__(order_type: OrderType, order_id: int, side: Side, price: int, quantity: int):
        self._order_type = order_type
        self._order_id = order_id
        self._side = side
        self._price = price
        self._initial_quantiy = quantity
        self._remaining_quantiy = quantity

    @property
    def order_type(self):
        return self._order_type

    @property
    def order_id(self):
        return self._order_id

    @property
    def side(self):
        return self._side

    @property
    def price(self):
        return self._price

    @property
    def initial_quantity(self):
        return self._initial_quantity

    @property
    def remaining_quantity(self):
        return self._remaining_quantity

    @property
    def filled_quantiy(self):
        return self.initial_quantity - self.remaining_quantity

    def fill(self, quantity: int) -> None:
        if quantity > self.remaining_quantity:
            logger.error(f"Quantity: {quantity} is higher than remaining quantity: {self.remaining_quantity}")
            raise ValueError(f"Quantity: {quantity} is higher than remaining quantity: {self.remaining_quantity}")

        self.remaining_quantiy -= 1
        

class OrderModification:

    def modify_order(order_id: int, side: Side, price: int, quantity: int):

