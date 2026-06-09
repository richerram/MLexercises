import kagglehub

# Download latest version
path = kagglehub.dataset_download("brendan45774/test-file",
force_download=True)

print("Path to dataset files:", path)