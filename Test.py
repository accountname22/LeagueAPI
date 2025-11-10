import requests as r

class apiRequest:
    KEY = "RGAPI-dafa3dd1-2b05-4871-9907-b987466222c7"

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
    def getRecentMatches(cls, puuid: str):
        url = f"https://americas.api.riotgames.com/lol/match/v5/matches/by-puuid/{puuid}/ids?start=0&count=20&api_key={cls.KEY}"
        response = r.get(url)
        return response.json()

    @classmethod
    def getMatchData(cls, matchID: str):
        url = f"https://americas.api.riotgames.com/lol/match/v5/matches/{matchID}?api_key={cls.KEY}"
        response = r.get(url)
        return response.json()



class driver:
    @staticmethod
    def main():
        # Example Riot ID
        riot_id_data = apiRequest.getByRiotId("Nimrod72", "NA1")
        print(riot_id_data['puuid'])

        # Use the puuid from the previous request
        summoner_data = apiRequest.getByPuuid(riot_id_data['puuid'])
        print(summoner_data)

        # Get Champion Mastery Using puuid
        mastery_data = apiRequest.getChampionMastery(riot_id_data['puuid'])
        champion_data = {entry['championId']: entry for entry in mastery_data}
        print(champion_data[17])

        # Get Array of the Last 20 MatchID
        recent_match_data = apiRequest.getRecentMatches(riot_id_data['puuid'])
        print(recent_match_data)

        # Get Specific Data from last 20 matches
        for item in range (len(recent_match_data)):
            match_data = apiRequest.getMatchData(recent_match_data[item])
            print (match_data)

# Run the driver
if __name__ == "__main__":
    driver.main()
