import matplotlib
matplotlib.use('Qt5Agg')
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_openml

# Fetch MNIST dataset
mnist = fetch_openml('mnist_784', as_frame=True)
X, y = mnist.data, mnist.target

def plot_digit(image_data):
    # Convert pandas Series to numpy array and reshape to 28x28
    image = image_data.values.reshape(28, 28)
    plt.imshow(image, cmap="binary")
    plt.axis("off")

# Correctly index the first row
some_digit = X.iloc[0]
plot_digit(some_digit)
plt.show()
