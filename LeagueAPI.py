import requests as r
import logging

class apiRequest:
    KEY = "RGAPI-61a8feea-7bd1-4ddb-a756-52b12ef658ed"


    @classmethod
    def getByRiotId(cls, gameName: str, tagLine: str):
        url = f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{gameName}/{tagLine}?api_key={cls.KEY}"
        response = r.get(url)
        return response.json()

    @classmethod
    def getByPuuid(cls, puuid: str):
        url = f"https://na1.api.riotgames.com/lol/summoner/v4/summoners/by-puuid/{puuid}?api_key={cls.KEY}"
        response = r.get(url)
        return response.json()

    @classmethod
    def getChampionMastery(cls, puuid: str):
        url = f"https://na1.api.riotgames.com/lol/champion-mastery/v4/champion-masteries/by-puuid/{puuid}?api_key={cls.KEY}"
        response = r.get(url)
        return response.json()

    @classmethod
    def getRecentMatches(cls, puuid: str, count: int):
        url = f"https://americas.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids?start=0&count={count}&api_key={cls.KEY}"
        response = r.get(url)
        return response.json()

    @classmethod
    def getMatchData(cls, matchID: str):
        url = f"https://americas.api.riotgames.com/lol/match/v5/matches/{matchID}?api_key={cls.KEY}"
        response = r.get(url)
        return response.json()

class championData:

    def __init__(self):
        logging.info("Fetching Riot Data Dragon info...")
        version = r.get("https://ddragon.leagueoflegends.com/api/versions.json").json()[0]
        logging.info(f"Latest version found: {version}")
        url = f"https://ddragon.leagueoflegends.com/cdn/{version}/data/en_US/champion.json"
        data = r.get(url).json()
        self.champion_map = {int(info["key"]): info["name"] for info in data["data"].values()}
        logging.info(f"Loaded {len(self.champion_map)} champions successfully.")

    def get_name(self, champ_id: int) -> str:
        """Return the champion's name given its numeric ID."""
        return self.champion_map.get(champ_id, f"Unknown ({champ_id})")


class driver:
    @staticmethod
    def main():
        # Have user provide account information
        gameName = input("please enter username: ")
        tagLine = input(("please enter tagline (for example NA1): "))
        selection = int(input("1) Get Puuid fro"))
        champData = championData()



        # Get user puuid from RiotId
        riot_id_data = apiRequest.getByRiotId(gameName, tagLine)
        #print(riot_id_data['puuid'])

        # Use the puuid to get user level
        summoner_data = apiRequest.getByPuuid(riot_id_data['puuid'])
        print(f" Account level: {summoner_data['summonerLevel']}\n")

        # Get Champion Mastery Using puuid
        mastery_data = apiRequest.getChampionMastery(riot_id_data['puuid'])
        print(mastery_data)

        #get information of champion master
        championCount = 0
        for vars in range(0,5):

            championInfo = mastery_data[vars]
            championName = champData.get_name(int(championInfo['championId']))
            print (f"Number {championCount} mastery\n champion name: {championName} \n champion level: {championInfo['championLevel']}\n champion points: {championInfo['championPoints']}\n required grade counts: {championInfo['nextSeasonMilestone']['requireGradeCounts']}\n")
            championCount += 1


        #champion_data = {entry['championId']: entry for entry in mastery_data}
        #print(champion_data[17])

        # Get Array of the Last 20 MatchID

        #recent_match_data = apiRequest.getRecentMatches(riot_id_data['puuid'])
        #print(recent_match_data)

        # Get Specific Data from last most recent match

        #match = apiRequest.getMatchData(recent_match_data[0])
        #print(match)
        #for vars in match['metadata']['participants']:
         #print(apiRequest.getChampionMastery(vars))
         # Get and print data

        # Get team information from most recent match


# Run the driver
if __name__ == "__main__":
    driver.main()
