# TARGET — interface yang diharapkan sistem baru
class PaymentProcessor:
    def pay(self, amount: float) -> str:
        raise NotImplementedError

# ADAPTEE — kelas lama dari library pihak ketiga (tidak bisa diubah)
class LegacyPaymentGateway:
    def make_payment(self, usd_amount: float) -> bool:
        print(f"[Legacy] Processing payment of ${usd_amount:.2f}")
        return True

# ADAPTER — menjembatani keduanya
class LegacyPaymentAdapter(PaymentProcessor):
    def __init__(self):
        self._legacy = LegacyPaymentGateway()   # komposisi

    def pay(self, amount: float) -> str:
        success = self._legacy.make_payment(amount)  # terjemahkan panggilan
        return "Payment successful" if success else "Payment failed"

# CLIENT — hanya tahu tentang PaymentProcessor
class OnlineStore:
    def __init__(self, processor: PaymentProcessor):
        self._processor = processor

    def checkout(self, total: float):
        result = self._processor.pay(total)
        print(f"[Store] {result}")

# MAIN
adapter = LegacyPaymentAdapter()
store = OnlineStore(adapter)
store.checkout(150.00)
