from tkinter import messagebox
from ipl_player_name_helper import resolve_player
import pandas as pd
import tkinter as tk

ipl = pd.read_csv(r'IPL.csv') # Path of the CSV file after downloading it from this repository

root = tk.Tk()
root.title("IPL Stat Feed Prototype")
root.geometry("3840x2160")

Title=tk.Label(root, text="Enter your favourite player type (batter/bowler):", font=('Arial', 18))
Title.pack(pady=20)

entry= tk.Entry(root, width=45, font=('Arial', 16))
entry.pack(pady=10)

mainscreen_button=tk.Button(root, text="Lock in!", font=('Arial', 16), command=lambda: get_fav_type())
mainscreen_button.pack(padx=10, pady=10,)

exitbutton=tk.Button(root, text="Quit", font=('Arial', 16), command=lambda: exit())
exitbutton.pack(padx=10, pady=10,)

def get_fav_type():
    global fav_type
    fav_type = entry.get()
    
    if fav_type not in ['batter', 'bowler']:
            messagebox.showerror("Error", "Sorry, your favourite player type is not valid. Please check the spelling and try again!")
            exit()
    
    name_label=tk.Label(root, text="enter your favourite "+ fav_type +" name:", font=('Ariral', 18))
    name_label.pack(pady=5)
    
    againentry= tk.Entry(root, width=45, font=('Arial', 16))
    againentry.pack(pady=2)
    
    confirmbutton=tk.Button(root, text="Confirm", font=('Arial', 18), command=lambda: get_fav_name())
    confirmbutton.pack(pady=10)
        
    def get_fav_name():
        global fav
        user_input = againentry.get().strip()
        fav = resolve_player(user_input)

        if fav is None:
            messagebox.showerror("Error", "Player not found. Please check the spelling and try again!")
            return

        if isinstance(fav, list):
            messagebox.showerror("Ambiguous Name", "Multiple players found:\n" + "\n".join(fav) +"\nPlease enter a more specific name.")
            return

        if fav not in ipl[fav_type].unique():
            messagebox.showerror("Error", "This player was not found in the " + fav_type + " records!")
            return
        
        textbox=tk.Label(root, text=fav +" is your favourite " + fav_type + "? Do you confirm?", font=('Arial', 16))
        textbox.pack(pady=0)
        
        lastbutton=tk.Button(root, text="Yes", font=('Arial', 18), command=lambda: proceed())
        lastbutton.pack(pady=2)
        
        nobut=tk.Button(root, text="No", font=('Arial', 18), command=lambda: root.destroy())
        nobut.pack(pady=2)

        if fav == 'V Kohli':
            messagebox.showinfo("Info", "You Chose the GOAT. Not is the mood for being unique eh?")

        if fav == 'JJ Bumrah':
            messagebox.showinfo("Info", "You Chose the GOAT. Guess thats class.")
            
        def proceed():
            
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
                
                favbat=["\nRuns Scored: " + str(runs(fav)), "Times dismissed: " + str(dismissals(fav)), "Batting Average: " + str(average(fav)), "Strike Rate: " + str(strike_rate(fav)), "Appearances: " + str(appearances(fav))]
                
                messagebox.showinfo("Stats", "Here are the stats for your favourite " + fav_type + " " + fav + ":" + "\n".join(favbat))

            else :
                def wickets(fav):
                    player = get_player(fav) 
                    wickets = player[player['wicket_kind'].isin([ 'caught', 'bowled', 'lbw', 'stumped', 'hit wicket', 'caught and bowled'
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
                    wickets_taken = wickets(fav)
                    if wickets_taken == 0:
                        return None
                    avg = runs_conceded(fav) / wickets_taken
                    return round(avg, 2)
            
                def wickets_per_match(fav):
                    matches=appearances(fav)
                    if matches == 0:
                        return None
                    wpm = wickets(fav)/matches
                    return round(wpm,2)
                
                favbowl=["\nWickets Taken: " + str(wickets(fav)), "Runs Conceded: " + str(runs_conceded(fav)), "Bowling Average: " + str(average(fav)), "Economy Rate: " + str(economy_rate(fav)), "Wickets per Match: " + str(wickets_per_match(fav)), "Appearances: " + str(appearances(fav))]
                
                messagebox.showinfo("Stats", "Here are the stats for your favourite " + fav_type + " " + fav + ":" + "\n".join(favbowl))

    
root.mainloop()
