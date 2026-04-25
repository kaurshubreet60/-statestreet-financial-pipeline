with pricing as (
    select * from `redsox-analytics-pipeline.financial_reference_data.pricing_data`
),

esg as (
    select * from `redsox-analytics-pipeline.financial_reference_data.esg_reference_data`
),

pricing_quality as (
    select
        ticker,
        count(*) as total_records,
        sum(case when close_price is null then 1 else 0 end) as missing_prices,
        sum(case when volume = 0 then 1 else 0 end) as zero_volume_records,
        sum(case when price_change_pct > 20 or price_change_pct < -20 then 1 else 0 end) as anomaly_flags,
        round(sum(case when close_price is null then 1 else 0 end) * 100.0 / count(*), 2) as missing_price_pct,
        min(date) as earliest_date,
        max(date) as latest_date
    from pricing
    group by ticker
),

esg_quality as (
    select
        ticker,
        case when company_name is null then 1 else 0 end as missing_name,
        case when sector is null then 1 else 0 end as missing_sector,
        case when esg_score is null then 1 else 0 end as missing_esg_score,
        case when market_cap is null then 1 else 0 end as missing_market_cap
    from esg
)

select
    p.ticker,
    p.total_records,
    p.missing_prices,
    p.zero_volume_records,
    p.anomaly_flags,
    p.missing_price_pct,
    p.earliest_date,
    p.latest_date,
    e.missing_name,
    e.missing_sector,
    e.missing_esg_score,
    e.missing_market_cap,
    case
        when p.missing_price_pct > 10 then 'HIGH RISK'
        when p.anomaly_flags > 5 then 'MEDIUM RISK'
        when e.missing_esg_score = 1 then 'INCOMPLETE'
        else 'HEALTHY'
    end as overall_data_health
from pricing_quality p
left join esg_quality e on p.ticker = e.ticker
order by p.anomaly_flags desc