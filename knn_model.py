from sklearn.neighbors import KNeighborsRegressor

def train_knn():
    model = KNeighborsRegressor(n_neighbors=5)
    print("KNN Model Created Successfully!")

train_knn()