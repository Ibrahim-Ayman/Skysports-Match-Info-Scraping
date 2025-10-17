import requests
from bs4 import BeautifulSoup
import csv
import re

linkDetails = 'https://www.skysports.com/football/villarreal-vs-real-madrid/485864'
try : 
    infoMatch = requests.get(f'{linkDetails}').content
except EnvironmentError : 
    print("There is an error getting the info of match")
soupMatch = BeautifulSoup(infoMatch , 'lxml')
allDeatilsContent = soupMatch.find('div' , {'class' : 'sdc-site-match-header'}).find('div' , {'class' : 'sdc-site-match-header__wrapper'}).find('div' , {'class' : 'sdc-site-match-header__body'})

matchStatus = allDeatilsContent.find('div' , {'class' : 'sdc-site-match-header__status'}).find('span' , {'class' : 'sdc-site-match-header__match-status--ft'}).find_all('span')[1].text
matchPTHA = allDeatilsContent.find('div' , {'class' : 'sdc-site-match-header__detail'})
matchHeader = matchPTHA.find('p' , {'class' : 'sdc-site-match-header__detail-fixture'}).text
matchHeaderPlay = matchHeader.split('.')[1].strip()
# print(matchHeaderPlay)
matchDateTime = allDeatilsContent.find_all('p')[1].text.strip().split(', ')
matchTime = matchDateTime[0]
matchDate = matchDateTime[1]
matchStadiumAttnede = allDeatilsContent.find_all('p')[3].find_all('span')
matchStadium = matchStadiumAttnede[0].text
matchAttnede = matchStadiumAttnede[1].text.split('Attendance')[2].split('.')[0]


#match goals time and How scores it :
matchGoalsTime = allDeatilsContent.find('div' , {'class' : 'sdc-site-match-header__content'}).find('div' , {'class' : 'sdc-site-match-header__content-inner'}).find('div' , {'class' : 'sdc-site-match-header__teams'}).find_all('ul' , {'class' : 'sdc-site-match-header__team-synopsis'})

#defineing main global variables
HomeGoalsText , AwayGoalsText  , HomeTimesText , AwayTimesText= 'No Goals' , 'No Goals' , 'No Goals' , 'No Goals'

#teams text to use it in the function 
HomeScoresTime = matchGoalsTime[0].get_text().replace('minute' , '').strip('')

AwayScoresTime = matchGoalsTime[1].get_text().replace('minute' , '').strip('')

def scoresNameTime(text) :
    if text : 
        global finalPlayerNames 
        global finalMinutesGoals 
        timeGoals = []
        namesGoals = []
        results = []
        lines = text.split('\n')
        for line in lines:
            if line :

                # Extract the name
                playerName = re.match(r"([\w\sÀ-ÖØ-öø-ÿ]+)\s\(", line, re.UNICODE)
                playerName = playerName.group(1).strip() if playerName else ""
                
                # getting the minutes
                minGoal = re.findall(r"\d+'\d+th", line)
                cleaned_numbers = [re.sub(r'th', '', number.split("'")[1]) for number in minGoal]
                
                # adding the names and minutes in the list
                namesGoals.append(f'({playerName})')
                timeGoals.extend(cleaned_numbers)

                # Format the final result
                result = f"[{playerName} ({'-'.join(cleaned_numbers)})]"
                results.append(result)

        # Join all results into a single line
        final_output = ' '.join(results).strip()
        finalPlayerNames = ' '.join(namesGoals)
        finalMinutesGoals = ' '.join(timeGoals)
        # print(final_output)
        return final_output

#home score name and times
HomeGoalsTimeNames = scoresNameTime(HomeScoresTime) 
HomeGoalsText = finalPlayerNames
HomeTimesText = finalMinutesGoals

if not HomeGoalsTimeNames : 
    HomeGoalsTimeNames = 'No Goals'

#away score name and times
AwayGoalsTimeNames = scoresNameTime(AwayScoresTime)
AwayGoalsText = finalPlayerNames
AwayTimesText = finalMinutesGoals

if not HomeGoalsTimeNames : 
    AwayGoalsTimeNames = 'No Goals'