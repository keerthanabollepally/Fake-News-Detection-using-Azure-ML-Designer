import pandas as pd

# Load CSV files
politifact_fake = pd.read_csv("PolitiFact_fake_news_content.csv")
politifact_real = pd.read_csv("PolitiFact_real_news_content.csv")
buzzfeed_fake = pd.read_csv("BuzzFeed_fake_news_content.csv")
buzzfeed_real = pd.read_csv("BuzzFeed_real_news_content.csv")

# Add label columns
politifact_fake["label"] = "fake"
politifact_real["label"] = "real"
buzzfeed_fake["label"] = "fake"
buzzfeed_real["label"] = "real"

# Combine datasets
combined_df = pd.concat([politifact_fake, politifact_real, buzzfeed_fake, buzzfeed_real], ignore_index=True)

# Keep only required columns (adjust these based on actual column names)
combined_df = combined_df[["title", "text", "label"]]

# Save to a single CSV
combined_df.to_csv("FakeNewsNet_cleaned.csv", index=False)

print("Merged dataset saved as FakeNewsNet_cleaned.csv")
