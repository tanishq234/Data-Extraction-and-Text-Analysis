import pandas as pd

data = {
    'URL_ID': [
        'blackcoffer37',
        'blackcoffer119',
        'blackcoffer67',
        'blackcoffer121',
        'blackcoffer90'
    ],
    'URL': [
        'https://insights.blackcoffer.com/ai-in-healthcare/',
        'https://insights.blackcoffer.com/rise-of-cybercrime/',
        'https://insights.blackcoffer.com/how-does-marketing-influence-businesses/',
        'https://insights.blackcoffer.com/what-is-the-future-of-natural-language-processing/',
        'https://insights.blackcoffer.com/what-if-the-future-is-a-sentient-machine/'
    ]
}

df = pd.DataFrame(data)

df.to_excel('Input.xlsx', index=False)

print("✅ Input.xlsx created successfully!")
print(f"\n📊 Created file with {len(df)} URLs")
print("\n📋 URLs included:")
for idx, row in df.iterrows():
    print(f"  {row['URL_ID']}: {row['URL']}")

print("\n🚀 Now run: python main.py")