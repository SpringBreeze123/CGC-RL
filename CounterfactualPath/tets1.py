b = [
    [(1, 0), (1, 1), (0, 1), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 2)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (0, 1)],
    [(1, 0), (1, 1), (2, 1), (2, 1)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (1, 2), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (0, 1)],
    [(1, 0), (1, 1), (0, 1), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (1, 2)],
    [(1, 0), (1, 1), (2, 1), (2, 1)],
    [(1, 0), (1, 1), (1, 2), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)]
]

unique_sublists = []
indices = []
for i, sublist in enumerate(b):
    if sublist not in uniquae_sublists:
        unique_sublists.append(sublist)
        indices.append([i])
    else:
        idx = unique_sublists.index(sublist)
        indices[idx].append(i)

print("Unique Sublists:")
for sublist in unique_sublists:
    print(sublist)

print("\nIndices associated with each unique sublist:")
for sublist, idx_list in zip(unique_sublists, indices):
    print(sublist, ":", idx_list)

b = [
    [(1, 0), (1, 1), (0, 1), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 2)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (0, 1)],
    [(1, 0), (1, 1), (2, 1), (2, 1)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (1, 2), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (0, 1)],
    [(1, 0), (1, 1), (0, 1), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (1, 2)],
    [(1, 0), (1, 1), (2, 1), (2, 1)],
    [(1, 0), (1, 1), (1, 2), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)]
]

n = [1, 4, 2, 3, 2, 2, 3, 3, 2, 3, 2, 1, 3, 4, 1, 3, 4, 3, 1, 1]

unique_sublists = []
indices = []
for i, sublist in enumerate(b):
    if sublist not in unique_sublists:
        unique_sublists.append(sublist)
        indices.append([i])
    else:
        idx = unique_sublists.index(sublist)
        indices[idx].append(i)

sums = []
for sublist_indices in indices:
    sublist_sum = sum(n[i] for i in sublist_indices)
    sums.append(sublist_sum)


b = [
    [(1, 0), (1, 1), (0, 1), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 2)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (0, 1)],
    [(1, 0), (1, 1), (2, 1), (2, 1)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (1, 2), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (0, 1)],
    [(1, 0), (1, 1), (0, 1), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)],
    [(1, 0), (1, 1), (2, 1), (1, 1), (1, 2)],
    [(1, 0), (1, 1), (2, 1), (2, 1)],
    [(1, 0), (1, 1), (1, 2), (1, 2)],
    [(1, 0), (1, 1), (1, 2), (1, 1), (2, 1)]
]

n = [1, 4, 2, 3, 2, 2, 3, 3, 2, 3, 2, 1, 3, 4, 1, 3, 4, 3, 1, 1]

unique_sublists = []
indices = []
for i, sublist in enumerate(b):
    if sublist not in unique_sublists:
        unique_sublists.append(sublist)
        indices.append([i])
    else:
        idx = unique_sublists.index(sublist)
        indices[idx].append(i)

sums = []
for sublist_indices, sublist in zip(indices, unique_sublists):
    sublist_sum = sum(n[i] for i in sublist_indices)
    sums.append(sublist_sum)
    print("Sublist:", sublist)
    print("Sum:", sublist_sum)
    print()

print("All sums:", sums)
