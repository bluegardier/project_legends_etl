import pandas as pd
import json
import pandas as pd
from src.constants import (
    teams_data_dataframe_columns,
    participants_match_dataframe_columns,
    match_summary_dataframe_columns,
    participants_ids_dataframe_columns,
)


def create_teams_summary():
    pass


def create_participants_match_data(document: dict) -> pd.DataFrame:
    """
    Parses data from JSON to create document for
    participants_match_summary table

    Args:
        document (dict): JSON from RIOT API request.

    Returns:
        pd.dataFrame: dataframe to be insert into participants_match_id table
    """
    dataframe_data_list = []
    for i in range(len(document["info"]["participants"])):
        dataframe_parsed_data_list = [
            document["metadata"]["matchId"],
            document["info"]["gameId"],
            document["info"]["participants"][i]["puuid"],
            document["info"]["participants"][i]["allInPings"],
            document["info"]["participants"][i]["assistMePings"],
            document["info"]["participants"][i]["assists"],
            document["info"]["participants"][i]["baitPings"],
            document["info"]["participants"][i]["baronKills"],
            document["info"]["participants"][i]["basicPings"],
            document["info"]["participants"][i]["bountyLevel"],
            document["info"]["participants"][i]["champExperience"],
            document["info"]["participants"][i]["champLevel"],
            document["info"]["participants"][i]["championId"],
            document["info"]["participants"][i]["championName"],
            document["info"]["participants"][i]["championTransform"],
            document["info"]["participants"][i]["commandPings"],
            document["info"]["participants"][i]["consumablesPurchased"],
            document["info"]["participants"][i]["damageDealtToBuildings"],
            document["info"]["participants"][i]["damageDealtToObjectives"],
            document["info"]["participants"][i]["damageDealtToTurrets"],
            document["info"]["participants"][i]["damageSelfMitigated"],
            document["info"]["participants"][i]["dangerPings"],
            document["info"]["participants"][i]["deaths"],
            document["info"]["participants"][i]["detectorWardsPlaced"],
            document["info"]["participants"][i]["doubleKills"],
            document["info"]["participants"][i]["dragonKills"],
            document["info"]["participants"][i]["eligibleForProgression"],
            document["info"]["participants"][i]["enemyMissingPings"],
            document["info"]["participants"][i]["enemyVisionPings"],
            document["info"]["participants"][i]["firstBloodAssist"],
            document["info"]["participants"][i]["firstBloodKill"],
            document["info"]["participants"][i]["firstTowerAssist"],
            document["info"]["participants"][i]["firstTowerKill"],
            document["info"]["participants"][i]["gameEndedInEarlySurrender"],
            document["info"]["participants"][i]["gameEndedInSurrender"],
            document["info"]["participants"][i]["getBackPings"],
            document["info"]["participants"][i]["goldEarned"],
            document["info"]["participants"][i]["goldSpent"],
            document["info"]["participants"][i]["holdPings"],
            document["info"]["participants"][i]["individualPosition"],
            document["info"]["participants"][i]["inhibitorKills"],
            document["info"]["participants"][i]["inhibitorTakedowns"],
            document["info"]["participants"][i]["inhibitorsLost"],
            document["info"]["participants"][i]["item0"],
            document["info"]["participants"][i]["item1"],
            document["info"]["participants"][i]["item2"],
            document["info"]["participants"][i]["item3"],
            document["info"]["participants"][i]["item4"],
            document["info"]["participants"][i]["item5"],
            document["info"]["participants"][i]["item6"],
            document["info"]["participants"][i]["itemsPurchased"],
            document["info"]["participants"][i]["killingSprees"],
            document["info"]["participants"][i]["kills"],
            document["info"]["participants"][i]["lane"],
            document["info"]["participants"][i]["largestCriticalStrike"],
            document["info"]["participants"][i]["largestKillingSpree"],
            document["info"]["participants"][i]["largestMultiKill"],
            document["info"]["participants"][i]["longestTimeSpentLiving"],
            document["info"]["participants"][i]["magicDamageDealt"],
            document["info"]["participants"][i]["magicDamageDealtToChampions"],
            document["info"]["participants"][i]["magicDamageTaken"],
            document["info"]["participants"][i]["needVisionPings"],
            document["info"]["participants"][i]["neutralMinionsKilled"],
            document["info"]["participants"][i]["nexusKills"],
            document["info"]["participants"][i]["nexusLost"],
            document["info"]["participants"][i]["nexusTakedowns"],
            document["info"]["participants"][i]["objectivesStolen"],
            document["info"]["participants"][i]["objectivesStolenAssists"],
            document["info"]["participants"][i]["onMyWayPings"],
            document["info"]["participants"][i]["participantId"],
            document["info"]["participants"][i]["pentaKills"],
            document["info"]["participants"][i]["physicalDamageDealt"],
            document["info"]["participants"][i][
                "physicalDamageDealtToChampions"
                ],
            document["info"]["participants"][i]["physicalDamageTaken"],
            document["info"]["participants"][i]["placement"],
            document["info"]["participants"][i]["playerAugment1"],
            document["info"]["participants"][i]["playerAugment2"],
            document["info"]["participants"][i]["playerAugment3"],
            document["info"]["participants"][i]["playerAugment4"],
            document["info"]["participants"][i]["playerSubteamId"],
            document["info"]["participants"][i]["profileIcon"],
            document["info"]["participants"][i]["pushPings"],
            document["info"]["participants"][i]["quadraKills"],
            document["info"]["participants"][i]["riotIdName"],
            document["info"]["participants"][i]["riotIdTagline"],
            document["info"]["participants"][i]["role"],
            document["info"]["participants"][i]["sightWardsBoughtInGame"],
            document["info"]["participants"][i]["spell1Casts"],
            document["info"]["participants"][i]["spell2Casts"],
            document["info"]["participants"][i]["spell3Casts"],
            document["info"]["participants"][i]["spell4Casts"],
            document["info"]["participants"][i]["subteamPlacement"],
            document["info"]["participants"][i]["summoner1Casts"],
            document["info"]["participants"][i]["summoner1Id"],
            document["info"]["participants"][i]["summoner2Casts"],
            document["info"]["participants"][i]["summoner2Id"],
            document["info"]["participants"][i]["summonerId"],
            document["info"]["participants"][i]["summonerLevel"],
            document["info"]["participants"][i]["summonerName"],
            document["info"]["participants"][i]["teamEarlySurrendered"],
            document["info"]["participants"][i]["teamId"],
            document["info"]["participants"][i]["teamPosition"],
            document["info"]["participants"][i]["timeCCingOthers"],
            document["info"]["participants"][i]["timePlayed"],
            document["info"]["participants"][i]["totalAllyJungleMinionsKilled"],
            document["info"]["participants"][i]["totalDamageDealt"],
            document["info"]["participants"][i]["totalDamageDealtToChampions"],
            document["info"]["participants"][i][
                "totalDamageShieldedOnTeammates"
                ],
            document["info"]["participants"][i]["totalDamageTaken"],
            document["info"]["participants"][i]["totalEnemyJungleMinionsKilled"],
            document["info"]["participants"][i]["totalHeal"],
            document["info"]["participants"][i]["totalHealsOnTeammates"],
            document["info"]["participants"][i]["totalMinionsKilled"],
            document["info"]["participants"][i]["totalTimeCCDealt"],
            document["info"]["participants"][i]["totalTimeSpentDead"],
            document["info"]["participants"][i]["totalUnitsHealed"],
            document["info"]["participants"][i]["tripleKills"],
            document["info"]["participants"][i]["trueDamageDealt"],
            document["info"]["participants"][i]["trueDamageDealtToChampions"],
            document["info"]["participants"][i]["trueDamageTaken"],
            document["info"]["participants"][i]["turretKills"],
            document["info"]["participants"][i]["turretTakedowns"],
            document["info"]["participants"][i]["turretsLost"],
            document["info"]["participants"][i]["unrealKills"],
            document["info"]["participants"][i]["visionClearedPings"],
            document["info"]["participants"][i]["visionScore"],
            document["info"]["participants"][i]["visionWardsBoughtInGame"],
            document["info"]["participants"][i]["wardsKilled"],
            document["info"]["participants"][i]["wardsPlaced"],
            document["info"]["participants"][i]["win"]
            ]

        dataframe_data_list.append(dataframe_parsed_data_list)

    dataframe_participants = pd.DataFrame(
        data=dataframe_data_list,
        columns=participants_match_dataframe_columns
    )

    return dataframe_participants


def create_match_summary_data(document: dict) -> pd.DataFrame:
    """
    Parses data from JSON to create data for
    match_summary table

    Args:
        document (dict): JSON from RIOT API request.

    Returns:
        pd.DataFrame: Dataframe to be inserted into match_summary table
    """

    dataframe_parsed_data_list = [
        [
            document["metadata"]["matchId"],
            document["info"]["gameId"],
            document["info"]["gameCreation"],
            document["info"]["gameDuration"],
            document["info"]["gameEndTimestamp"],
            document["info"]["gameMode"],
            document["info"]["gameName"],
            document["info"]["gameStartTimestamp"],
            document["info"]["gameType"],
            document["info"]["gameVersion"],
            document["info"]["mapId"],
            document["info"]["platformId"],
            document["info"]["queueId"],
            document["info"]["tournamentCode"]
            ]
        ]

    dataframe_participants = pd.DataFrame(
        data=dataframe_parsed_data_list,
        columns=match_summary_dataframe_columns
    )

    return dataframe_participants


def create_participants_ids_data(document: dict) -> pd.DataFrame:
    """
    Parses data from JSON to create data for
    participants_match_id table

    Args:
        document (dict): JSON from RIOT API request.

    Returns:
        pd.DataFrame: Dataframe to be insert into participants_match_id table
    """
    dataframe_data_list = []
    for i in range(len(document["metadata"]["participants"])):
        dataframe_parsed_data_list = [
            document["metadata"]["dataVersion"],
            document["metadata"]["matchId"],
            document["metadata"]["participants"][i],
        ]

        dataframe_data_list.append(dataframe_parsed_data_list)

    dataframe_participants = pd.DataFrame(
        data=dataframe_data_list,
        columns=participants_ids_dataframe_columns
    )

    return dataframe_participants
