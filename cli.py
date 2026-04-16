import argparse
from client import BinanceClient
from orders import place_order
from logging_config import setup_logger

logger = setup_logger()

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    client = BinanceClient()

    try:
        response = place_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n=== ORDER SUMMARY ===")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.type}")
        print(f"Quantity: {args.quantity}")
        
        if args.price:
            print(f"Price: {args.price}")

        print("\n=== RESPONSE ===")
        print("\nFULL RESPONSE:")
        print(response)

        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice', 'N/A')}")

        print("\n Order placed successfully")

    except Exception as e:
        print(f"\n Failed: {str(e)}")

if __name__ == "__main__":
    main()

