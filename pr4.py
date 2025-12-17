# One-hot encode categorical columns
dataset = pd.get_dummies(dataset)

# Train / test split (80 / 20)
train_dataset = dataset.sample(frac=0.8, random_state=0)
test_dataset = dataset.drop(train_dataset.index)

# Separate labels
train_labels = train_dataset.pop('expenses')
test_labels = test_dataset.pop('expenses')
