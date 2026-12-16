import pandas as pan
import matplotlib.pyplot as plt
import seaborn as sns

mark_data = pan.read_csv("./DC-marks.csv")

mark_data = mark_data.fillna(0)

mark_data['Total (90)'] = mark_data[['MTE (30)', 'ETE (50)' , 'Quiz (10)']].sum(axis = 1)

mark_data = mark_data.sort_values(by='Total (90)')

topper = mark_data.iloc[-1]
print(f"Congrats to the hightest:\n{topper['Name']} ({topper['Total (90)']})")

mte = float(input('Enter your midsem marks:\n'))
ete = float(input('Enter your endsem marks:\n'))
quiz = float(input('Enter your quiz marks:\n'))

userMarks = mte + ete + quiz

count = (mark_data['Total (90)'] < userMarks).sum()

percentile = count / len(mark_data) * 100

print(f"You got {percentile}%ile with {userMarks} total. ({len(mark_data) - count} got more marks than you out of {len(mark_data)})")

ax = sns.histplot(
    data=mark_data,
    x='Total (90)',
    bins=90,
    kde=True,
    color='blue',
    alpha=0.2,
    edgecolor='black',
    kde_kws={'bw_adjust': 0.2},
    line_kws={'linewidth': 2.5, 'color': 'darkred'},
)

ax.patches[round(userMarks)].set_facecolor('red')

plt.xlabel('Marks')
plt.ylabel('Count')
plt.show()