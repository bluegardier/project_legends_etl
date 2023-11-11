from sqlalchemy import Column, Integer, BigInteger, String, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from database.connections.postgres_conn import engine
from src.settings import Settings

settings = Settings()
Base = declarative_base()


class ParticipantData(Base):
    """
    Object referencing the participant_data table
    """

    __tablename__ = settings.participants_match_summary_table

    match_id = Column("matchId", String, primary_key=True)
    game_id = Column("gameId", BigInteger)
    puuid = Column("puuid", String(255), primary_key=True)
    all_in_pings = Column("allInPings", Integer)
    assist_me_pings = Column("assistMePings", Integer)
    assists = Column("assists", Integer)
    bait_pings = Column("baitPings", Integer)
    baron_kills = Column("baronKills", Integer)
    basic_pings = Column("basicPings", Integer)
    bounty_level = Column("bountyLevel", Integer)
    champ_experience = Column("champExperience", Integer)
    champ_level = Column("champLevel", Integer)
    champion_id = Column("championId", Integer)
    champion_name = Column("championName", String(255))
    champion_transform = Column("championTransform", Integer)
    command_pings = Column("commandPings", Integer)
    consumables_purchased = Column("consumablesPurchased", Integer)
    damage_dealt_to_buildings = Column("damageDealtToBuildings", Integer)
    damage_dealt_to_objectives = Column("damageDealtToObjectives", Integer)
    damage_dealt_to_turrets = Column("damageDealtToTurrets", Integer)
    damage_self_mitigated = Column("damageSelfMitigated", Integer)
    danger_pings = Column("dangerPings", Integer)
    deaths = Column("deaths", Integer)
    detector_wards_placed = Column("detectorWardsPlaced", Integer)
    double_kills = Column("doubleKills", Integer)
    dragon_kills = Column("dragonKills", Integer)
    eligible_for_progression = Column("eligibleForProgression", Boolean)
    enemy_missing_pings = Column("enemyMissingPings", Integer)
    enemy_vision_pings = Column("enemyVisionPings", Integer)
    first_blood_assist = Column("firstBloodAssist", Boolean)
    first_blood_kill = Column("firstBloodKill", Boolean)
    first_tower_assist = Column("firstTowerAssist", Boolean)
    first_tower_kill = Column("firstTowerKill", Boolean)
    game_ended_in_early_surrender = Column(
        "gameEndedInEarlySurrender",
        Boolean
        )
    game_ended_in_surrender = Column("gameEndedInSurrender", Boolean)
    get_back_pings = Column("getBackPings", Integer)
    gold_earned = Column("goldEarned", Integer)
    gold_spent = Column("goldSpent", Integer)
    hold_pings = Column("holdPings", Integer)
    individual_position = Column("individualPosition", String(255))
    inhibitor_kills = Column("inhibitorKills", Integer)
    inhibitor_takedowns = Column("inhibitorTakedowns", Integer)
    inhibitors_lost = Column("inhibitorsLost", Integer)
    item0 = Column("item0", Integer)
    item1 = Column("item1", Integer)
    item2 = Column("item2", Integer)
    item3 = Column("item3", Integer)
    item4 = Column("item4", Integer)
    item5 = Column("item5", Integer)
    item6 = Column("item6", Integer)
    items_purchased = Column("itemsPurchased", Integer)
    killing_sprees = Column("killingSprees", Integer)
    kills = Column("kills", Integer)
    lane = Column("lane", String(255))
    largest_critical_strike = Column("largestCriticalStrike", Integer)
    largest_killing_spree = Column("largestKillingSpree", Integer)
    largest_multi_kill = Column("largestMultiKill", Integer)
    longest_time_spent_living = Column("longestTimeSpentLiving", Integer)
    magic_damage_dealt = Column("magicDamageDealt", Integer)
    magic_damage_dealt_to_champions = Column(
        "magicDamageDealtToChampions",
        Integer
        )
    magic_damage_taken = Column("magicDamageTaken", Integer)
    need_vision_pings = Column("needVisionPings", Integer)
    neutral_minions_killed = Column("neutralMinionsKilled", Integer)
    nexus_kills = Column("nexusKills", Integer)
    nexus_lost = Column("nexusLost", Integer)
    nexus_takedowns = Column("nexusTakedowns", Integer)
    objectives_stolen = Column("objectivesStolen", Integer)
    objectives_stolen_assists = Column("objectivesStolenAssists", Integer)
    on_my_way_pings = Column("onMyWayPings", Integer)
    participant_id = Column("participantId", Integer)
    penta_kills = Column("pentaKills", Integer)
    physical_damage_dealt = Column("physicalDamageDealt", Integer)
    physical_damage_dealt_to_champions = Column(
        "physicalDamageDealtToChampions",
        Integer
        )
    physical_damage_taken = Column("physicalDamageTaken", Integer)
    placement = Column("placement", Integer)
    player_augment1 = Column("playerAugment1", Integer)
    player_augment2 = Column("playerAugment2", Integer)
    player_augment3 = Column("playerAugment3", Integer)
    player_augment4 = Column("playerAugment4", Integer)
    player_subteam_id = Column("playerSubteamId", Integer)
    profile_icon = Column("profileIcon", Integer)
    push_pings = Column("pushPings", Integer)
    quadra_kills = Column("quadraKills", Integer)
    riot_id_name = Column("riotIdName", String(255))
    riot_id_tagline = Column("riotIdTagline", String(255))
    role = Column("role", String(255))
    sight_wards_bought_in_game = Column("sightWardsBoughtInGame", Integer)
    spell1_casts = Column("spell1Casts", Integer)
    spell2_casts = Column("spell2Casts", Integer)
    spell3_casts = Column("spell3Casts", Integer)
    spell4_casts = Column("spell4Casts", Integer)
    subteam_placement = Column("subteamPlacement", Integer)
    summoner1_casts = Column("summoner1Casts", Integer)
    summoner1_id = Column("summoner1Id", Integer)
    summoner2_casts = Column("summoner2Casts", Integer)
    summoner2_id = Column("summoner2Id", Integer)
    summoner_id = Column("summonerId", String(255))
    summoner_level = Column("summonerLevel", Integer)
    summoner_name = Column("summonerName", String(255))
    team_early_surrendered = Column("teamEarlySurrendered", Boolean)
    team_id = Column("teamId", Integer)
    team_position = Column("teamPosition", String(255))
    time_ccing_others = Column("timeCCingOthers", Integer)
    time_played = Column("timePlayed", Integer)
    total_ally_jungle_minions_killed = Column(
        "totalAllyJungleMinionsKilled",
        Integer
        )
    total_damage_dealt = Column("totalDamageDealt", Integer)
    total_damage_dealt_to_champions = Column(
        "totalDamageDealtToChampions",
        Integer
        )
    total_damage_shielded_on_teammates = Column(
        "totalDamageShieldedOnTeammates",
        Integer
        )
    total_damage_taken = Column("totalDamageTaken", Integer)
    total_enemy_jungle_minions_killed = Column(
        "totalEnemyJungleMinionsKilled",
        Integer
        )
    total_heal = Column("totalHeal", Integer)
    total_heals_on_teammates = Column("totalHealsOnTeammates", Integer)
    total_minions_killed = Column("totalMinionsKilled", Integer)
    total_time_cc_dealt = Column("totalTimeCCDealt", Integer)
    total_time_spent_dead = Column("totalTimeSpentDead", Integer)
    total_units_healed = Column("totalUnitsHealed", Integer)
    triple_kills = Column("tripleKills", Integer)
    true_damage_dealt = Column("trueDamageDealt", Integer)
    true_damage_dealt_to_champions = Column(
        "trueDamageDealtToChampions",
        Integer
        )
    true_damage_taken = Column("trueDamageTaken", Integer)
    turret_kills = Column("turretKills", Integer)
    turret_takedowns = Column("turretTakedowns", Integer)
    turrets_lost = Column("turretsLost", Integer)
    unreal_kills = Column("unrealKills", Integer)
    vision_cleared_pings = Column("visionClearedPings", Integer)
    vision_score = Column("visionScore", Integer)
    vision_wards_bought_in_game = Column("visionWardsBoughtInGame", Integer)
    wards_killed = Column("wardsKilled", Integer)
    wards_placed = Column("wardsPlaced", Integer)
    win = Column("win", Boolean)

    def __repr__(self):
        return f'{self.match_id} {self.puuid}'


Base.metadata.create_all(bind=engine)

Session = sessionmaker(bind=engine)
session = Session()
