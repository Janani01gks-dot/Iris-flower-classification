import seaborn as sns
import matplotlib.pyplot as plt

iris = sns.load_dataset("iris")

sns.pairplot(iris, hue="species")
plt.savefig("screenshots/pairplot.png")
plt.show()