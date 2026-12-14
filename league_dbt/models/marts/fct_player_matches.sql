select sp.match_id,
    sp.puuid,
    rp.game_name,
    sp.championName,
    sp.teamPosition,
    sp.win,
    sm.game_start,
    sm.game_duration,
    sm.game_mode,
    sm.queue_id,
    (sp.totalMinionsKilled + sp.neutralMinionsKilled) / (sm.game_duration/60.0) as CS_per_min,
    sp.kills,
    sp.deaths,
    sp.assists,
    CASE 
        WHEN sp.deaths != 0 
        THEN 1.0 * (sp.kills + sp.assists) / sp.deaths
        ELSE 1.0 * (sp.kills + sp.assists) 
    END as KDA,
    sp.totalDamageDealtToChampions / (sm.game_duration/60.0) as dmg_per_min
from {{source('raw', 'tracked_players')}} rp
join {{ref('stg_players')}} sp
on sp.puuid = rp.puuid
join {{ref('stg_matches')}} sm
on sm.match_id = sp.match_id


