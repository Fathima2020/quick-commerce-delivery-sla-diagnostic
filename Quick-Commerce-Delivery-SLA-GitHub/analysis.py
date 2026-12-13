import pandas as pd

def add_analysis_columns(cleaned):
    d = cleaned[cleaned['status'].eq('delivered')].copy()
    d['delivery_minutes'] = pd.to_numeric(d['delivery_minutes'])
    d['order_ts'] = pd.to_datetime(d['order_ts'])
    d['hour'] = d['order_ts'].dt.hour
    d['on_time'] = d['delivery_minutes'] <= 10
    d['late'] = d['delivery_minutes'] > 10
    d['week'] = ((d['order_ts'].dt.day - 2) // 7 + 1).astype(int)
    return d

def baseline(cleaned):
    d = add_analysis_columns(cleaned)
    return d['on_time'].mean(), d.groupby('city')['on_time'].mean()

def daypart_summary(cleaned):
    d = add_analysis_columns(cleaned)
    def part(h):
        if 7 <= h <= 10: return 'Morning'
        if 11 <= h <= 14: return 'Midday'
        if 15 <= h <= 18: return 'Afternoon'
        if 19 <= h <= 21: return 'Evening'
        return 'Night'
    d['daypart'] = d.hour.map(part)
    return d.groupby('daypart').agg(orders=('order_id','size'), late=('late','sum'), compliance=('on_time','mean'))

if __name__ == '__main__':
    cleaned = pd.read_csv('orders_clean.csv')
    overall, city = baseline(cleaned)
    print(f'Overall compliance: {overall:.2%}')
    print((city*100).round(2))
    print(daypart_summary(cleaned))
