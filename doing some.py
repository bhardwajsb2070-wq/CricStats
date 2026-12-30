import pandas as pd
ipl = pd.read_csv(r'C:\Users\lenovo\Desktop\SB\Practice\IPL.csv')

fav_type = input("Enter your favourite player type (batter/bowler): ")

if fav_type not in ['batter', 'bowler']:
    print("Sorry, your favourite player type is not valid. Please check the spelling and try again!")
    exit()
    
fav = input("Enter your favourite " + fav_type + " name: ")
    
if fav not in ipl[fav_type].unique():
    print("Sorry, your favourite " + fav_type + " does not play in the IPL. Please check the spelling and try again!")
    exit()

if fav == 'V Kohli':
    print("You Chose the GOAT. Not is the mood for being unique eh?")

if fav == 'JJ Bumrah':
    print("You Chose the GOAT. Guess thats class.")

def get_player(fav):
    player=ipl[ipl[fav_type] == fav]
    return player

def appearances(fav):
    player = get_player(fav)
    matches = player['match_id'].nunique()
    return matches

if fav_type == 'batter':
    
    def runs(fav):
        player = get_player(fav)
        runs = player['runs_batter'].sum()
        return runs

    def dismissals(fav):
        dismissals = ipl[(ipl['player_out'] == fav) & (ipl['wicket_kind'].notna())].shape[0]
        return dismissals

    def average(fav):
        out = dismissals(fav)
        if out == 0:
            return None
        avg = runs(fav) / out
        return round(avg, 2)

    def strike_rate(fav):
        player = get_player(fav)
        balls_faced = player['balls_faced'].sum()
        if balls_faced == 0:
            return None
        sr = runs(fav) / (balls_faced) * 100
        return round(sr,2)

    print("You Chose a batter. Let's see how he has performed in the IPL.")
    print("\nYour fav has " + str(appearances(fav)) + " appearances in the IPL." + " He has scored " + str(runs(fav)) +
         " runs with an batting average of " + str(average(fav)) + " runs.")
    print('He has scored with a strike rate of ' + str(strike_rate(fav)) + ' in his IPL career.')

else :
    def wickets(fav):
        player = get_player(fav) 
        wickets = player[player['wicket_kind'].isin([
            'caught', 'bowled', 'lbw', 'stumped', 'hit wicket', 'caught and bowled'
            ])].shape[0]
        return wickets
    
    def economy_rate(fav):
        player = get_player(fav)
        runs_conceded = player['runs_bowler'].sum()
        balls_bowled = player['valid_ball'].sum()
        if balls_bowled == 0:
            return None
        economy = (runs_conceded / balls_bowled) * 6
        return round(economy, 2)
    
    def runs_conceded(fav):
        player = get_player(fav)
        runs_conceded = player['runs_bowler'].sum()
        return runs_conceded
    
    def average(fav):
        player = get_player(fav)
        wickets_taken = wickets(fav)
        if wickets_taken == 0:
            return None
        avg = runs_conceded(fav) /wickets_taken
        return round(avg, 2)
    
    def wickets_per_match(fav):
        player=get_player(fav)
        matches=appearances(fav)
        if matches == 0:
            return None
        wpm = wickets(fav)/matches
        return round(wpm,2)
    
    print("You Chose a bowler. Let's see how he has performed in the IPL.")
    print("\nYour fav has " + str(appearances(fav)) + " appearances in the IPL." + "He has conceeded " 
          + str(runs_conceded(fav)) + " runs in his career. " + " and has taken " + str(wickets(fav)) + 
          " wickets with an bowling average of " + str(average(fav)) + " runs thoughout his career.")
    print('He has bowled with an economy rate of ' + str(economy_rate(fav)) + ' in his IPL career.')
    print('\nHe takes ' + str(wickets_per_match(fav)) + ' wickets for each match he plays on average!')
    print("Isn't That incredible?")