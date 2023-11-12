import pandas as pd
import pandas as pd
from src.constants import (
    bans_columns,
    teams_summary_dataframe_columns,
    participants_match_dataframe_columns,
    match_summary_dataframe_columns,
    participants_ids_dataframe_columns,
    champions_columns
)


def create_champions_data(document: dict) -> pd.DataFrame:
    """
    Parses data from JSON to create data for
    champions table

    Args:
        document (dict): JSON from RIOT API request.

    Returns:
        pd.DataFrame: Dataframe to be insert into champions table
    """
    dataframe_data_list = []
    champions_info = document["data"]

    for champion in champions_info:
        champion_list = [
            champions_info[champion]["id"],
            champions_info[champion]["key"],
            champions_info[champion]["version"]
        ]

        dataframe_data_list.append(champion_list)

    champions_dataframe = pd.DataFrame(
        data=dataframe_data_list,
        columns=champions_columns
        )

    return champions_dataframe



def create_bans_data(document: dict) -> pd.DataFrame:
    """
    Parses data from JSON to create data for
    bans table

    Args:
        document (dict): JSON from RIOT API request.

    Returns:
        pd.DataFrame: Dataframe to be insert into bans table
    """
    dataframe_data_list = []
    teams_info = document["info"]["teams"]

    for i in range(len(teams_info)):
        for j in range(len(teams_info[i]["bans"])):
            dataframe_parsed_data_list = [
                document["metadata"]["matchId"],
                teams_info[i]["bans"][j]["pickTurn"],
                teams_info[i]["bans"][j]["championId"],
                ]

            dataframe_data_list.append(dataframe_parsed_data_list)

    parsed_dataframe = pd.DataFrame(
        data=dataframe_data_list,
        columns=bans_columns
    )

    return parsed_dataframe


def create_teams_summary_data(document: dict) -> pd.DataFrame:
    """
    Parses data from JSON to create data for
    teams_summary table

    Args:
        document (dict): JSON from RIOT API request.

    Returns:
        pd.DataFrame: Dataframe to be insert into teams_summary table
    """
    dataframe_data_list = []
    teams_info = document["info"]["teams"]

    for i in range(len(teams_info)):
        dataframe_parsed_data_list = [
            document["metadata"]["matchId"],
            document["info"]["gameId"],
            teams_info[i]["teamId"],
            teams_info[i]["win"],
            teams_info[i]["objectives"]["baron"]["first"],
            teams_info[i]["objectives"]["baron"]["kills"],
            teams_info[i]["objectives"]["champion"]["first"],
            teams_info[i]["objectives"]["champion"]["kills"],
            teams_info[i]["objectives"]["dragon"]["first"],
            teams_info[i]["objectives"]["dragon"]["kills"],
            teams_info[i]["objectives"]["inhibitor"]["first"],
            teams_info[i]["objectives"]["inhibitor"]["kills"],
            teams_info[i]["objectives"]["riftHerald"]["first"],
            teams_info[i]["objectives"]["riftHerald"]["kills"],
            teams_info[i]["objectives"]["tower"]["first"],
            teams_info[i]["objectives"]["tower"]["kills"],
        ]

        dataframe_data_list.append(dataframe_parsed_data_list)

    parsed_dataframe = pd.DataFrame(
        data=dataframe_data_list,
        columns=teams_summary_dataframe_columns
    )

    return parsed_dataframe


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
    participants_info = document["info"]["participants"]

    for i in range(len(participants_info)):
        dataframe_parsed_data_list = [
            document["metadata"]["matchId"],
            document["info"]["gameId"],
            participants_info[i]["puuid"],
            participants_info[i]["allInPings"],
            participants_info[i]["assistMePings"],
            participants_info[i]["assists"],
            participants_info[i]["baitPings"],
            participants_info[i]["baronKills"],
            participants_info[i]["basicPings"],
            participants_info[i]["bountyLevel"],
            participants_info[i]["champExperience"],
            participants_info[i]["champLevel"],
            participants_info[i]["championId"],
            participants_info[i]["championName"],
            participants_info[i]["championTransform"],
            participants_info[i]["commandPings"],
            participants_info[i]["consumablesPurchased"],
            participants_info[i]["damageDealtToBuildings"],
            participants_info[i]["damageDealtToObjectives"],
            participants_info[i]["damageDealtToTurrets"],
            participants_info[i]["damageSelfMitigated"],
            participants_info[i]["dangerPings"],
            participants_info[i]["deaths"],
            participants_info[i]["detectorWardsPlaced"],
            participants_info[i]["doubleKills"],
            participants_info[i]["dragonKills"],
            participants_info[i]["eligibleForProgression"],
            participants_info[i]["enemyMissingPings"],
            participants_info[i]["enemyVisionPings"],
            participants_info[i]["firstBloodAssist"],
            participants_info[i]["firstBloodKill"],
            participants_info[i]["firstTowerAssist"],
            participants_info[i]["firstTowerKill"],
            participants_info[i]["gameEndedInEarlySurrender"],
            participants_info[i]["gameEndedInSurrender"],
            participants_info[i]["getBackPings"],
            participants_info[i]["goldEarned"],
            participants_info[i]["goldSpent"],
            participants_info[i]["holdPings"],
            participants_info[i]["individualPosition"],
            participants_info[i]["inhibitorKills"],
            participants_info[i]["inhibitorTakedowns"],
            participants_info[i]["inhibitorsLost"],
            participants_info[i]["item0"],
            participants_info[i]["item1"],
            participants_info[i]["item2"],
            participants_info[i]["item3"],
            participants_info[i]["item4"],
            participants_info[i]["item5"],
            participants_info[i]["item6"],
            participants_info[i]["itemsPurchased"],
            participants_info[i]["killingSprees"],
            participants_info[i]["kills"],
            participants_info[i]["lane"],
            participants_info[i]["largestCriticalStrike"],
            participants_info[i]["largestKillingSpree"],
            participants_info[i]["largestMultiKill"],
            participants_info[i]["longestTimeSpentLiving"],
            participants_info[i]["magicDamageDealt"],
            participants_info[i]["magicDamageDealtToChampions"],
            participants_info[i]["magicDamageTaken"],
            participants_info[i]["needVisionPings"],
            participants_info[i]["neutralMinionsKilled"],
            participants_info[i]["nexusKills"],
            participants_info[i]["nexusLost"],
            participants_info[i]["nexusTakedowns"],
            participants_info[i]["objectivesStolen"],
            participants_info[i]["objectivesStolenAssists"],
            participants_info[i]["onMyWayPings"],
            participants_info[i]["participantId"],
            participants_info[i]["pentaKills"],
            participants_info[i]["physicalDamageDealt"],
            participants_info[i][
                "physicalDamageDealtToChampions"
                ],
            participants_info[i]["physicalDamageTaken"],
            participants_info[i]["placement"],
            participants_info[i]["playerAugment1"],
            participants_info[i]["playerAugment2"],
            participants_info[i]["playerAugment3"],
            participants_info[i]["playerAugment4"],
            participants_info[i]["playerSubteamId"],
            participants_info[i]["profileIcon"],
            participants_info[i]["pushPings"],
            participants_info[i]["quadraKills"],
            participants_info[i]["riotIdName"],
            participants_info[i]["riotIdTagline"],
            participants_info[i]["role"],
            participants_info[i]["sightWardsBoughtInGame"],
            participants_info[i]["spell1Casts"],
            participants_info[i]["spell2Casts"],
            participants_info[i]["spell3Casts"],
            participants_info[i]["spell4Casts"],
            participants_info[i]["subteamPlacement"],
            participants_info[i]["summoner1Casts"],
            participants_info[i]["summoner1Id"],
            participants_info[i]["summoner2Casts"],
            participants_info[i]["summoner2Id"],
            participants_info[i]["summonerId"],
            participants_info[i]["summonerLevel"],
            participants_info[i]["summonerName"],
            participants_info[i]["teamEarlySurrendered"],
            participants_info[i]["teamId"],
            participants_info[i]["teamPosition"],
            participants_info[i]["timeCCingOthers"],
            participants_info[i]["timePlayed"],
            participants_info[i]["totalAllyJungleMinionsKilled"],
            participants_info[i]["totalDamageDealt"],
            participants_info[i]["totalDamageDealtToChampions"],
            participants_info[i][
                "totalDamageShieldedOnTeammates"
                ],
            participants_info[i]["totalDamageTaken"],
            participants_info[i]["totalEnemyJungleMinionsKilled"],
            participants_info[i]["totalHeal"],
            participants_info[i]["totalHealsOnTeammates"],
            participants_info[i]["totalMinionsKilled"],
            participants_info[i]["totalTimeCCDealt"],
            participants_info[i]["totalTimeSpentDead"],
            participants_info[i]["totalUnitsHealed"],
            participants_info[i]["tripleKills"],
            participants_info[i]["trueDamageDealt"],
            participants_info[i]["trueDamageDealtToChampions"],
            participants_info[i]["trueDamageTaken"],
            participants_info[i]["turretKills"],
            participants_info[i]["turretTakedowns"],
            participants_info[i]["turretsLost"],
            participants_info[i]["unrealKills"],
            participants_info[i]["visionClearedPings"],
            participants_info[i]["visionScore"],
            participants_info[i]["visionWardsBoughtInGame"],
            participants_info[i]["wardsKilled"],
            participants_info[i]["wardsPlaced"],
            participants_info[i]["win"]
            ]

        dataframe_data_list.append(dataframe_parsed_data_list)

    parsed_dataframe = pd.DataFrame(
        data=dataframe_data_list,
        columns=participants_match_dataframe_columns
    )

    return parsed_dataframe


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

    parsed_dataframe = pd.DataFrame(
        data=dataframe_parsed_data_list,
        columns=match_summary_dataframe_columns
    )

    return parsed_dataframe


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
    participants_ids = document["metadata"]["participants"]

    for i in range(len(participants_ids)):
        dataframe_parsed_data_list = [
            document["metadata"]["dataVersion"],
            document["metadata"]["matchId"],
            document["metadata"]["participants"][i],
        ]

        dataframe_data_list.append(dataframe_parsed_data_list)

    parsed_dataframe = pd.DataFrame(
        data=dataframe_data_list,
        columns=participants_ids_dataframe_columns
    )

    return parsed_dataframe
