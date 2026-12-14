with summary as (
    select
        puuid,
        game_name,
        count(distinct match_id) as total_games,
        avg(cast(win as float)) as win_rate,
        avg(CS_per_min) as avg_CS_per_min,
        avg(KDA) as avg_KDA,
        avg(dmg_per_min) as avg_dmg_per_min,
        avg(case when teamPosition = 'JUNGLE' then 1.0 else 0.0 end) as pct_jungle,
        avg(case when teamPosition = 'TOP' then 1.0 else 0.0 end) as pct_top,
        avg(case when teamPosition = 'MIDDLE' then 1.0 else 0.0 end) as pct_mid,
        avg(case when teamPosition = 'BOTTOM' then 1.0 else 0.0 end) as pct_bottom,
        avg(case when teamPosition = 'UTILITY' then 1.0 else 0.0 end) as pct_support
    from {{ ref('fct_player_matches') }}
    group by puuid, game_name
),

position_ranks as (
    select
        puuid,
        teamPosition,
        rank() over (partition by puuid order by count(*) desc) as order_rank
    from {{ ref('fct_player_matches') }}
    group by puuid, teamPosition
),

main_positions as (
    select
        puuid,
        string_agg(teamPosition, ', ') as main_positions
    from position_ranks
    where order_rank = 1
    group by puuid
)

select s.*, mp.main_positions
from summary s
join main_positions mp on s.puuid = mp.puuid