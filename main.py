# Sample data: 1 = blue eyes, 0 = hazel eyes
puppy_sample = [1,0,1,1,1,1,0,0,0,0,1,1,1,1,1,1,1,1,1,1]

# Number of puppies in sample
n = len(puppy_sample)

# Calculate proportion of blue-eyed puppies
blue_eye_proportion = sum(puppy_sample) / n

print("Sample size:", n)
print("Number of blue-eyed puppies:", sum(puppy_sample))
print("Proportion of blue-eyed puppies:", blue_eye_proportion)
