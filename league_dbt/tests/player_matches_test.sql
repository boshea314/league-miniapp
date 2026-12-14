    select
    	match_id, 
    	puuid,
        count(CONCAT(match_id, puuid)) as dual_id_count
    from {{ ref('fct_player_matches') }}
    group by match_id, puuid
    having (count(CONCAT(match_id, puuid))>1)