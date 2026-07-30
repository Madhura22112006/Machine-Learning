print("===== DATA COMPRESSION SIMULATOR =====")

original_size = float(input("Enter original data size (MB): "))
compression_ratio = float(input("Enter compression ratio (0 to 1): "))

if compression_ratio < 0 or compression_ratio > 1:
    print("Invalid compression ratio!")
else:
    compressed_size = original_size * compression_ratio
    saved_space = original_size - compressed_size

    print("\n--- RESULT ---")
    print("Original Size:", original_size, "MB")
    print("Compressed Size:", compressed_size, "MB")
    print("Space Saved:", saved_space, "MB")