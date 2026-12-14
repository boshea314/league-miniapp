with extracted as (
    select
        match_id
        , JSON_VALUE(match_data, '$.info.gameStartTimestamp') as game_start_ms
        , JSON_VALUE(match_data, '$.info.gameEndTimestamp')   as game_end_ms
        , JSON_VALUE(match_data, '$.info.gameDuration')       as game_duration
        , JSON_VALUE(match_data, '$.info.gameMode')           as game_mode
        , JSON_VALUE(match_data, '$.info.queueId')            as queue_id
        , JSON_VALUE(match_data, '$.info.gameVersion')        as game_version
    from {{ source('raw', 'matches') }}
)

select
    match_id
    , DATEADD(second, cast(cast(game_start_ms as bigint) / 1000 as int), cast('1970-01-01' as datetime2)) as game_start
    , DATEADD(second, cast(cast(game_end_ms as bigint) / 1000 as int), cast('1970-01-01' as datetime2)) as game_end
    , cast(game_duration as int) as game_duration
    , game_mode
    , cast(queue_id as int) as queue_id
    , case
        when CHARINDEX('.', game_version, CHARINDEX('.', game_version) + 1) > 0
        then LEFT(game_version, CHARINDEX('.', game_version, CHARINDEX('.', game_version) + 1) - 1)
        else game_version
      end as patch
from extracted