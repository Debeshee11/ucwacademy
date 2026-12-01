"""V-D: V-A mutual fund set (units 1-12) plus equity-derivative set remapped to V-D units 13-17, plus interest-rate items."""
import copy
from auth import nism_v_a as A, nism_viii as D
MAP = {1: 13, 2: 14, 3: 15, 4: 16, 5: 17, 7: 15, 8: 15, 9: 15, 10: 15, 6: 15}
def _q(x): return (MAP.get(x[0], 15),) + tuple(x[1:])
def _c(c): c = copy.deepcopy(c); c["u"] = MAP.get(c["u"], 15); return c
_px, _md, _dy = 100, 6, .5
assert round(_md * _dy / 100 * _px, 2) == 3.0 and round(_px * _md * .0001, 3) == .06
CASES = list(A.CASES) + [_c(c) for c in D.CASES] + [
dict(u=18, lvl=3, text="A bond priced at ₹100 has a modified duration of 6. Market yields rise by 0.50 percentage point.",
 qs=[("The approximate price change is", "A fall of ₹3.00", ["A rise of ₹3.00", "A fall of ₹30", "A fall of ₹0.50"], "Change ≈ 6 × 0.5% × 100 = ₹3.00 fall."),
     ("The price value of a basis point (PVBP) per ₹100 is about", "₹0.06", ["₹0.60", "₹6", "₹0.006"], "100 × 6 × 0.0001 = ₹0.06."),
     ("A bond with a longer duration is", "More sensitive to changes in yield", ["Less sensitive", "Unaffected", "Risk free"], "Duration measures price sensitivity."),
     ("If yields fall, the bond price", "Rises", ["Falls", "Is unchanged", "Is cancelled"], "Price and yield are inversely related.")]),
]
Q = [_q(x) for x in A.Q] + [_q(x) for x in D.Q] + [
(18, 1, "Interest rate risk for a bond holder arises because", "Bond prices fall when market yields rise", ["Coupons are always cancelled", "Bonds are delivered physically", "Yields are fixed for ever"], "Price and yield move in opposite directions."),
(18, 2, "A government security is considered", "Free of default risk but exposed to interest rate risk", ["Free of all risk", "Riskier than equities", "Not tradable"], "The sovereign does not default in its own currency."),
(20, 3, "Exchange-traded interest rate futures in India are based on", "A notional government security or yield", ["The Sensex", "Gold", "USD/INR"], "Contracts track a notional G-sec."),
(20, 4, "A bond portfolio manager fearing a rise in yields could", "Sell interest rate futures to hedge", ["Buy interest rate futures", "Buy more long bonds", "Do nothing"], "A short future gains when yields rise."),
(19, 5, "The yield curve is", "A plot of yields against maturities for similar bonds", ["A plot of prices against time of day", "A chart of NAVs", "A tax table"], "It shows the term structure of interest rates."),
]
