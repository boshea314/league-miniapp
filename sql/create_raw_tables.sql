use league;
GO
create table raw.matches (
    match_id varchar(30) primary key,
    match_data json not null,
    loaded_at datetime2 default sysutcdatetime()
)
GO
create table raw.tracked_players (
    PUUID char(78) primary key,
    game_name nvarchar(16) NOT NULL,
    tag nvarchar(5) not null
)
GO

