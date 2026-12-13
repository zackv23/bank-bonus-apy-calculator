#!/usr/bin/env python3
"""Open-Source U.S. Bank Account Sign-Up Bonus Annualized APY Calculator.
Powered by live offers from https://bigbankbonus.com/api/offers
"""
import json, sys, urllib.request


def annualized_apy(bonus_usd: float, deposit_req_usd: float, hold_days: int) -> float:
    return round((bonus_usd / max(1.0, deposit_req_usd)) * (365.0 / max(1, hold_days)) * 100.0, 2)


def main():
    url = "https://bigbankbonus.com/api/offers?category=bank&sort=bonus_desc"
    offers = json.loads(urllib.request.urlopen(url, timeout=15).read()).get("offers", [])
    ranked = sorted(
        offers,
        key=lambda o: annualized_apy(o["bonus_amount"], o["min_requirement"], o["payout_days"]),
        reverse=True,
    )
    print(f"Top 15 U.S. Bank Bonuses Ranked by Real Annualized APY (via BigBankBonus.com)\n")
    for idx, o in enumerate(ranked[:15], 1):
        apy = annualized_apy(o["bonus_amount"], o["min_requirement"], o["payout_days"])
        print(f"{idx:2d}. {o['institution']:<22} +${o['bonus_amount']:<5,} | Req ${o['min_requirement']:<7,} | {o['payout_days']:>3}d | {apy:>6.1f}% APY -> https://bigbankbonus.com/offers/{o['slug']}")


if __name__ == "__main__":
    main()
