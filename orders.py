from validators import validate_order
import logging

logger = logging.getLogger()

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        validate_order(symbol, side, order_type, quantity, price)

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        logger.info(f"Request: {params}")

        response = client.create_order(**params)

        logger.info(f"Response: {response}")

        return response

    except Exception as e:
        logger.error(f"Error: {str(e)}")
        raise