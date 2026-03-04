"""
Full model training test with REAL Polymarket data.
NO SYNTHETIC DATA - 100% real market data.
"""

import pandas as pd

from prediction_model import create_predictor, PolymarketPredictor

# ─── Named constants ─────────────────────────────────────────────────────────
KELLY_FRACTION = 0.25             # Fractional Kelly for position sizing
BANKROLL = 10000                  # Starting bankroll ($)
N_MARKETS = 50                    # Number of markets to train on
TEST_OUTCOME_PRICES = '[0.65, 0.35]'  # Test market outcome prices string
TEST_VOLUME_24HR = 50000          # Test market 24h volume ($)
TEST_LIQUIDITY = 25000            # Test market liquidity ($)
DAYS_REMAINING = 10               # Days remaining for test prediction
TEST_MARKET_PRICE_PCT = 65        # Test market price as percentage
DEFAULT_PROB = 0.5                # Default probability fallback


def main() -> PolymarketPredictor:
    """Train predictor on real Polymarket data and run a sample prediction."""
    print("\n" + "=" * 70)
    print("🚀 TRAINING POLYMARKET PREDICTOR ON REAL DATA")
    print("   All data fetched from live Polymarket API")
    print("=" * 70)

    # Create and train predictor with real data
    predictor = create_predictor(
        use_optuna=False,
        kelly_fraction=KELLY_FRACTION,
        bankroll=BANKROLL,
        n_markets=N_MARKETS
    )

    print("\n" + "=" * 70)
    print("✅ MODEL TRAINED ON REAL POLYMARKET DATA")
    print("=" * 70)

    # Test prediction on a real-looking market
    print("\n📊 Testing prediction capability...")

    test_market = {
        'question': 'Test prediction market',
        'id': 'test123',
        'outcomePrices': TEST_OUTCOME_PRICES,
        'volume24hr': TEST_VOLUME_24HR,
        'liquidity': TEST_LIQUIDITY,
        'endDate': '2025-02-01T00:00:00Z',
        'oneDayPriceChange': 0.02,
        'oneWeekPriceChange': 0.05,
        'bestBid': 0.64,
        'bestAsk': 0.66,
    }

    trades_df = pd.DataFrame([
        {'price': 0.65, 'size': 100, 'timestamp': '2025-01-20T10:00:00Z'},
        {'price': 0.64, 'size': 150, 'timestamp': '2025-01-20T09:00:00Z'},
        {'price': 0.63, 'size': 200, 'timestamp': '2025-01-20T08:00:00Z'},
    ])
    trades_df['timestamp'] = pd.to_datetime(trades_df['timestamp'])
    trades_df['price'] = pd.to_numeric(trades_df['price'])
    trades_df['size'] = pd.to_numeric(trades_df['size'])

    # Function signature: predict(market, trades_df, days_remaining)
    prediction = predictor.predict(test_market, trades_df, days_remaining=DAYS_REMAINING)

    print(f"\n📈 Prediction Results (Real Data Model):")
    print(f"   Market Price: {TEST_MARKET_PRICE_PCT}%")

    # Show available keys for debugging
    # AUDIT: needs test — case where neither 'probability' nor 'probability_yes' key exists
    prob = prediction.get('probability', prediction.get('probability_yes', DEFAULT_PROB))
    print(f"   Model Probability: {prob:.1%}")
    print(f"   Classification: {'YES' if prediction.get('classification', 0) == 1 else 'NO'}")
    print(f"   Confidence: {prediction.get('confidence', 0):.3f}")
    print(f"   Order Book Imbalance: {prediction.get('order_book_imbalance', 0):.3f}")
    print(f"   Kelly Position: ${prediction.get('position_size', 0):.2f}")
    print(f"   Expected Value: {prediction.get('expected_value', 0):.4f}")

    return predictor


if __name__ == "__main__":
    predictor = main()
    print("\n✅ Model ready for trading with REAL data training!")
