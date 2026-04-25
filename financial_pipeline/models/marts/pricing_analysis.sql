with pricing as (
    select * from `redsox-analytics-pipeline.financial_reference_data.pricing_data`
)

select
    ticker,
    date,
    open_price,
    close_price,
    high_price,
    low_price,
    volume,
    price_change,
    price_change_pct,
    case
        when price_change_pct > 5 then 'SIGNIFICANT GAIN'
        when price_change_pct < -5 then 'SIGNIFICANT LOSS'
        when price_change_pct between 2 and 5 then 'MODERATE GAIN'
        when price_change_pct between -5 and -2 then 'MODERATE LOSS'
        else 'STABLE'
    end as price_movement_flag,
    case
        when close_price is null then 'MISSING PRICE'
        when volume = 0 then 'ZERO VOLUME'
        when open_price <= 0 then 'INVALID PRICE'
        else 'VALID'
    end as data_quality_flag
from pricing
order by ticker, date desc