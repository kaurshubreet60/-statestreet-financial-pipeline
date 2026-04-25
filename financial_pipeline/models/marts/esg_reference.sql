with esg as (
    select * from `redsox-analytics-pipeline.financial_reference_data.esg_reference_data`
)

select
    ticker,
    company_name,
    sector,
    industry,
    country,
    market_cap,
    employees,
    pe_ratio,
    dividend_yield,
    esg_score,
    environment_score,
    social_score,
    governance_score,
    case
        when esg_score is null then 'NO ESG DATA'
        when cast(esg_score as float64) < 20 then 'HIGH RISK'
        when cast(esg_score as float64) between 20 and 30 then 'MEDIUM RISK'
        when cast(esg_score as float64) > 30 then 'LOW RISK'
        else 'UNRATED'
    end as esg_risk_rating,
    case
        when company_name is null then 'MISSING'
        when sector is null then 'MISSING'
        when market_cap is null then 'MISSING'
        else 'COMPLETE'
    end as reference_data_completeness
from esg
order by market_cap desc