# NumPy Tree Data Explorer to practice creating, slicing, indexing, filtering arrays
# Abinash Patti

import numpy as np

# Sample tree data - [ID, Species, Height, Age, Diameter]
tree_data = np.array([
    [1, 0, 10.5, 5, 12],
    [2, 1, 8.0, 10, 9],
    [3, 0, 12.0, 7, 15],
    [4, 2, 7.5, 12, 8],
    [5, 1, 9.0, 6, 10]
])

# Dictionary to map species names
species_map = {0: 'Oak', 1: 'Maple', 2: 'Pine'}

# Select trees taller than threshold (9)
tall_trees = tree_data[tree_data[:,2] > 9]

# Filter trees by species (Maple/1)
maple_trees = tree_data[tree_data[:,1] == 1]

# Calculate average height for maple/1 species
avg_height_maple = np.mean(maple_trees[:,2])

# Add a new column: Age Category - 'Young' if age < 8, 'Old' if age >= 8 
age_catgory = np.where(tree_data[:,3] < 8, "Young", "Old")


# Add age category to tree data
tree_data_with_age_category = np.column_stack((tree_data, age_catgory))

# Print final results
print(tall_trees)
print(maple_trees)
print(avg_height_maple)
print(age_catgory)
print(tree_data_with_age_category)
