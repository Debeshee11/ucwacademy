"""Numeric generators per exam, keyed by the CURRENT unit numbers."""
MF = ["nav", "units", "ter", "exit", "stamp", "ret_div"]
NUM = {
 "nism-v-a": {1: ["nav", "units"], 5: ["nav", "units"], 7: MF, 8: ["stcg", "ltcg"], 9: ["units", "sip", "avgcost", "stamp"], 10: ["abs", "cagr", "sharpe"], 11: ["abs", "cagr", "ret_div", "twr"], 12: ["sip", "cagr", "sharpe"]},
 "nism-v-d": {1: ["nav", "units"], 7: MF, 8: ["stcg", "ltcg"], 9: ["units", "sip", "avgcost", "stamp"], 10: ["abs", "cagr", "sharpe"], 11: ["abs", "cagr", "twr"], 12: ["sip", "cagr"], 15: ["fut_pnl", "contract", "margin", "fpx", "beta", "mtm"], 16: ["opt_net", "breakeven"], 17: ["opt_net", "breakeven", "beta"], 18: ["dur", "pvbp", "ytmr"], 19: ["ytmr"], 20: ["pvbp", "dur", "fut_pnl"], 21: ["opt_net"], 22: ["pvbp", "dur"]},
 "nism-xii": {2: ["mcap", "pe", "eps", "divy", "bonus", "split"], 3: ["ipo"], 5: ["nav", "ter", "exit", "sip"], 6: ["contract", "margin", "fut_pnl", "breakeven", "fpx"]},
 "nism-i": {2: ["fwd"], 3: ["cfut", "fut_pnl", "margin", "cpt", "hedge", "mtm", "fwd"], 4: ["cpt", "opt_net", "breakeven"], 5: ["opt_net", "breakeven", "hedge"], 7: ["margin", "mtm"]},
 "nism-vi": {},
 "nism-xxi-b": {3: ["pe", "eps", "roe", "ev", "ratio"], 4: ["pv", "ytmr", "dur"], 6: ["nav", "units"], 10: ["stcg", "ltcg"], 15: ["capm", "sharpe"], 16: ["capm"], 17: ["sharpe", "capm"], 18: ["pe", "roe"], 19: ["dur", "ytmr", "pvbp"], 20: ["twr", "sharpe", "abs", "cagr"]},
 "nism-viii": {1: ["contract"], 3: ["fut_pnl", "contract", "margin", "fpx", "beta", "mtm"], 4: ["opt_net", "breakeven"], 5: ["opt_net", "breakeven"], 7: ["margin", "fut_pnl", "mtm"]},
 "nism-x-a": {3: ["nav", "ter", "units", "sip"], 6: ["fv", "pv", "cagr", "abs", "twr"], 4: ["pe", "divy"], 7: ["fv"], 10: ["fv", "pv"], 8: ["fv"], 5: ["sharpe", "capm"]},
 "nism-xv": {3: ["mcap"], 8: ["pe", "eps", "roe", "dscr", "ev", "ratio"], 9: ["bonus", "split", "divy"], 10: ["pe", "ev", "capm", "fv", "pv"], 12: ["sharpe", "capm", "twr"], 2: ["mcap"]},
 "nism-xxi-a": {3: ["mcap", "pe", "eps", "roe", "divy"], 9: ["fv"], 10: ["twr", "sharpe", "abs", "cagr"], 1: ["fv", "pv"]},
 "nism-xix-a": {3: ["moic", "mgmtfee", "carry", "pref", "dpi"], 6: ["moic", "dpi", "cagr"], 8: ["mgmtfee", "moic"], 4: ["mgmtfee"]},
 "nism-xb": {2: ["fv", "pv", "sip"], 3: ["stcg", "ltcg"], 6: ["fv", "cagr", "sharpe", "capm", "twr"]},
 "nism-xi": {3: ["ipo"], 5: ["mcap", "pe", "divy"], 6: ["margin", "contract"], 4: ["mcap"]},
}
