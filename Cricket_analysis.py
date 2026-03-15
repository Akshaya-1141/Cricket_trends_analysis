import pandas as pd
import matplotlib.pyplot as plt


# 1. Load the data
df = pd.read_csv('matches.csv')


# --- CHART 1: MOST WINS ---
plt.figure(figsize=(7, 6))
df['match_winner'].value_counts().plot(kind='bar', color='skyblue')
plt.title('1. Total Match Wins by Team')
plt.show()


# --- CHART 2: TOSS SUCCESS RATE ---
toss_success = (df['toss_winner'] == df['match_winner']).value_counts()
plt.figure(figsize=(7, 6))
toss_success.plot(kind='pie', labels=['Toss Winner Lost Match', 'Toss Winner Won Match'], autopct='%1.1f%%')
plt.title('2. Success Rate of Toss Winners')
plt.ylabel('')
plt.show()


# --- CHART 3: VENUE USAGE ---
plt.figure(figsize=(6, 6))
df['venue'].value_counts().head(5).plot(kind='barh', color='lightgreen')
plt.title('3. Top 5 Match Venues')
plt.show()


# --- STRATEGIC CONCLUSION TO TEAMS ---
top_team = df['match_winner'].value_counts().index[0]
win_pct = (toss_success[True] / len(df)) * 100


print("\n--- STRATEGIC CONCLUSION ---\n")
print(f"1. The most successful team is {top_team}.")
print(f"2. Teams winning the toss win the match {win_pct:.1f}% of the time.")

if(win_pct)>50:
    print(f"3. STRATEGY: Since the toss win rate is {win_pct:.1f}%,")
    print("   teams should focus on adapting to situations of the toss")
else:
    print(f"3. STRATEGY: Since the toss win rate is {win_pct:.1f}%,")
    print("   teams should focus on player performance rather than the toss.")
print("--------------------------")