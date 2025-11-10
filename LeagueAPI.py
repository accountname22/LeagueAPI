import requests as r

class apiRequest:
    KEY = "RGAPI-f84ccb8b-23d0-443c-81b8-9d460408871c"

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
        # Have user provide account information
        gameName = input("please enter username: ")
        tagLine = input(("please enter tagline (for example NA1): "))
        selection = input("Options \n 1. Champion Mastery\n 2. Last 20 matches\n 3. Get match data\n")


        # Example Riot ID
        riot_id_data = apiRequest.getByRiotId(gameName, tagLine)
        print(riot_id_data['puuid'])

        # Use the puuid from the previous request
        summoner_data = apiRequest.getByPuuid(riot_id_data['puuid'])
        print(summoner_data)

        # Get Champion Mastery Using puuid
        while selection == 1:
            mastery_data = apiRequest.getChampionMastery(riot_id_data['puuid'])
            champion_data = {entry['championId']: entry for entry in mastery_data}
            print(champion_data[17])

        # Get Array of the Last 20 MatchID
        while selection == 2:
            recent_match_data = apiRequest.getRecentMatches(riot_id_data['puuid'])
            print(recent_match_data)

        # Get Specific Data from last most recent match
        while selection == 3:
            match = apiRequest.getMatchData(recent_match_data[0])
            print(match)
            for vars in match['metadata']['participants']:
                print(apiRequest.getChampionMastery(vars))
         # Get and print data

        # Get team information from most recent match


# Run the driver
if __name__ == "__main__":
    driver.main()
