from itertools import groupby

import pandas as pd


goalscorers = pd.read_csv('goalscorers.csv', parse_dates=['date'])
results = pd.read_csv('results/results.csv', parse_dates=['date'])
shootouts = pd.read_csv('results/shootouts.csv', parse_dates=['date'])


choose_result = (results['date'] >= '1900-01-01') & (results['date'] < '2001-01-01')
period = results.loc[choose_result]
avg_goals = (period['home_score'] + period['away_score']).mean()

shootouts_wins = shootouts.groupby('winner').size()
shootouts_wins = shootouts_wins.reset_index(name='shootout_wins')
shootouts_wins = shootouts_wins.sort_values('winner')
shootouts_wins = shootouts_wins.reset_index(drop=True)

key_cols = ['date', 'home_team', 'away_team']

draw_1_1 = results[(results['home_score'] == 1) & (results['away_score'] == 1)]
Q4 = draw_1_1.merge(shootouts, how='inner')
Q4 = Q4[['date','home_team', 'away_team', 'winner']]
Q4 = Q4.sort_values('date')
Q4 = Q4.reset_index(drop=True)
print(Q4.to_string(index=False))

results_with_total = results.copy()
results_with_total['total_goals'] = results_with_total['home_score'] + results_with_total['away_score']
tournament_total_goals = results_with_total.groupby('tournament')['total_goals'].sum()

merged = results.merge(goalscorers, how='inner', on = key_cols)
merged = merged[merged['own_goal'] == 0]





