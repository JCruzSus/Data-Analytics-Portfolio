-- Initial relational schema for the Messi vs. Ronaldo project.
-- Club competitions only in this table. International data is stored separately.

CREATE TABLE IF NOT EXISTS player_season_stats (
    player TEXT NOT NULL CHECK (player IN ('Lionel Messi', 'Cristiano Ronaldo')),
    season TEXT NOT NULL,
    club TEXT NOT NULL,
    competition TEXT NOT NULL,
    competition_scope TEXT NOT NULL CHECK (competition_scope IN ('domestic_league', 'domestic_cup', 'continental', 'other_club')),
    appearances INTEGER CHECK (appearances IS NULL OR appearances >= 0),
    starts INTEGER CHECK (starts IS NULL OR starts >= 0),
    minutes INTEGER CHECK (minutes IS NULL OR minutes >= 0),
    goals INTEGER CHECK (goals IS NULL OR goals >= 0),
    assists REAL CHECK (assists IS NULL OR assists >= 0),
    penalty_goals INTEGER CHECK (penalty_goals IS NULL OR penalty_goals >= 0),
    source TEXT NOT NULL,
    source_url TEXT NOT NULL,
    accessed_date TEXT NOT NULL,
    notes TEXT,
    PRIMARY KEY (player, season, club, competition)
);

CREATE TABLE IF NOT EXISTS international_stats (
    player TEXT NOT NULL CHECK (player IN ('Lionel Messi', 'Cristiano Ronaldo')),
    season_or_year TEXT NOT NULL,
    national_team TEXT NOT NULL,
    competition TEXT NOT NULL,
    appearances INTEGER CHECK (appearances IS NULL OR appearances >= 0),
    minutes INTEGER CHECK (minutes IS NULL OR minutes >= 0),
    goals INTEGER CHECK (goals IS NULL OR goals >= 0),
    assists REAL CHECK (assists IS NULL OR assists >= 0),
    source TEXT NOT NULL,
    source_url TEXT NOT NULL,
    accessed_date TEXT NOT NULL,
    notes TEXT,
    PRIMARY KEY (player, season_or_year, national_team, competition)
);

CREATE TABLE IF NOT EXISTS achievements (
    player TEXT NOT NULL CHECK (player IN ('Lionel Messi', 'Cristiano Ronaldo')),
    year INTEGER NOT NULL,
    achievement TEXT NOT NULL,
    organization TEXT NOT NULL,
    achievement_type TEXT NOT NULL CHECK (achievement_type IN ('team_trophy', 'individual_award')),
    source_url TEXT NOT NULL,
    notes TEXT,
    PRIMARY KEY (player, year, achievement, organization)
);
