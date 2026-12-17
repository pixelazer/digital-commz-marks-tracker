import pandas as pan
import matplotlib.pyplot as plt
import seaborn as sns

mark_data = pan.read_csv("./fol-ete.csv")

mark_data = mark_data.fillna(0)

mark_data = mark_data.sort_values(by='ETE')

topper = mark_data.iloc[-1]
print(f"Congrats to the hightest:\n{topper['Name']} ({topper['ETE']})")


userMarks = float(input('Enter your marks:\n'))

count = (mark_data['ETE'] < userMarks).sum()

percentile = count / len(mark_data) * 100

print(f"You got {percentile}%ile with {userMarks} total. ({len(mark_data) - count} got more marks than you out of {len(mark_data)})")

ax = sns.histplot(
    data=mark_data,
    x='ETE',
    bins=50,
    kde=True,
    color='blue',
    alpha=0.2,
    edgecolor='black',
    line_kws={'linewidth': 2.5, 'color': 'darkred'},
)

ax.patches[round(userMarks)].set_facecolor('red')

plt.xlabel('Marks')
plt.ylabel('Count')
plt.show()