import matplotlib.pyplot as plt
import numpy as np

subjects = ["AI","ML","Python","Math"]
average = [82,76,88,71]
grades = ["A","B","C","D"]
grade_counts = [12,9,5,2]
percentages = np.array([78,85,91,64,73,88,56,95,69,82,77,61,90,84,72])

fig,ax = plt.subplots()
bars=ax.bar(subjects,average,label="Average marks")
ax.set(title="Average Marks by Subject",ylabel="Marks",ylim=(0,100))
ax.bar_label(bars); ax.legend(); fig.tight_layout(); fig.savefig("bar_chart.png"); plt.close(fig)

fig,ax = plt.subplots()
explode=[0.08,0,0,0]
ax.pie(grade_counts,labels=grades,autopct="%1.1f%%",explode=explode,startangle=90)
ax.set_title("Grade Distribution"); fig.tight_layout(); fig.savefig("pie_chart.png"); plt.close(fig)

fig,ax = plt.subplots()
ax.hist(percentages,bins=6,edgecolor="black",label="Students")
ax.set(title="Distribution of Overall Percentages",xlabel="Percentage",ylabel="Frequency")
ax.legend(); fig.tight_layout(); fig.savefig("histogram.png"); plt.close(fig)
print("Saved bar_chart.png, pie_chart.png and histogram.png")
