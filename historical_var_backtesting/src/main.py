from data_loader import download_prices, validate_prices, to_log_returns
from var_models import historical_var, filtered_hs_var
from backtests import breaches, kupiec_pof_test, christoffersen_independence_test, basel_traffic_light

def main():
    prices = download_prices()
    print(validate_prices(prices).to_string())
    rets = to_log_returns(prices)
    for col in rets.columns:
        s = rets[col].dropna()
        var = historical_var(s)
        b, _ = breaches(s, var)
        print(col, kupiec_pof_test(b), christoffersen_independence_test(b), basel_traffic_light(int(b.sum())))

if __name__ == "__main__":
    main()
