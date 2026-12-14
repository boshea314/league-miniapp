select stg_players.match_id,
    lists.puuid,
    lists.riotIdGameName,
    lists.championName,
    lists.teamPosition,
    lists.win,
    lists.kills,
    lists.deaths,
    lists.assists,
    lists.totalMinionsKilled,
    lists.neutralMinionsKilled,
    lists.goldEarned,
    lists.totalDamageDealtToChampions,
    lists.visionScore
from {{ source('raw', 'matches') }} as stg_players
cross apply openjson(stg_players.match_data, '$.info.participants')
    with(
        puuid char(78) '$.puuid' ,
        riotIdGameName nvarchar(16) '$.riotIdGameName',
        championName nvarchar(50) '$.championName' ,
        teamPosition nvarchar(20) '$.teamPosition' ,
        win bit '$.win' ,
        kills int '$.kills' ,
        deaths int '$.deaths' ,
        assists int '$.assists' ,
        totalMinionsKilled int '$.totalMinionsKilled' ,
        neutralMinionsKilled int '$.neutralMinionsKilled',
        goldEarned int '$.goldEarned' ,
        totalDamageDealtToChampions int '$.totalDamageDealtToChampions' ,
        visionScore int '$.visionScore'
    )as lists
