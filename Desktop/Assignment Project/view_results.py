import pandas as pd
import os

def view_results():
    """View analysis results in a formatted way"""
    
    if not os.path.exists('Output_Data.xlsx'):
        print("❌ Output_Data.xlsx not found!")
        print("   Run 'python main.py' first to generate results.")
        return
    
    df = pd.read_excel('Output_Data.xlsx')
    
    print("\n" + "="*100)
    print("📊 WEB SCRAPING & TEXT ANALYSIS RESULTS")
    print("="*100)
    
    print(f"\n✅ Total Articles Processed: {len(df)}")
    print(f"📁 Articles Saved in: extracted_articles/")
    
    for idx, row in df.iterrows():
        print("\n" + "-"*100)
        print(f"\n🔗 Article #{idx + 1}: {row['URL_ID']}")
        print(f"   URL: {row['URL'][:80]}...")
        
        print("\n📈 SENTIMENT ANALYSIS:")
        print(f"   • Positive Score:      {row['POSITIVE SCORE']}")
        print(f"   • Negative Score:      {row['NEGATIVE SCORE']}")
        print(f"   • Polarity Score:      {row['POLARITY SCORE']:.4f} (-1 to +1)")
        print(f"   • Subjectivity Score:  {row['SUBJECTIVITY SCORE']:.4f} (0 to +1)")
        
        print("\n📖 READABILITY METRICS:")
        print(f"   • Avg Sentence Length: {row['AVG SENTENCE LENGTH']:.2f} words")
        print(f"   • Complex Words:       {row['COMPLEX WORD COUNT']} ({row['PERCENTAGE OF COMPLEX WORDS']:.2f}%)")
        print(f"   • Fog Index:           {row['FOG INDEX']:.2f}")
        
        print("\n📝 TEXT STATISTICS:")
        print(f"   • Total Words:         {row['WORD COUNT']}")
        print(f"   • Avg Word Length:     {row['AVG WORD LENGTH']:.2f} characters")
        print(f"   • Syllables/Word:      {row['SYLLABLE PER WORD']:.2f}")
        print(f"   • Personal Pronouns:   {row['PERSONAL PRONOUNS']}")
    
    print("\n" + "-"*100)
    
    print("\n📊 SUMMARY STATISTICS ACROSS ALL ARTICLES:")
    print("-"*100)
    
    numeric_columns = df.select_dtypes(include=['number']).columns
    summary = df[numeric_columns].describe()
    
    key_metrics = ['POSITIVE SCORE', 'NEGATIVE SCORE', 'POLARITY SCORE', 
                   'SUBJECTIVITY SCORE', 'FOG INDEX', 'WORD COUNT']
    
    for metric in key_metrics:
        if metric in summary.columns:
            print(f"\n{metric}:")
            print(f"   Average: {summary[metric]['mean']:.2f}")
            print(f"   Min:     {summary[metric]['min']:.2f}")
            print(f"   Max:     {summary[metric]['max']:.2f}")
    
    print("\n" + "="*100)
    
    avg_polarity = df['POLARITY SCORE'].mean()
    print("\n💡 OVERALL SENTIMENT INTERPRETATION:")
    if avg_polarity > 0.1:
        print("   ✅ Generally POSITIVE tone across articles")
    elif avg_polarity < -0.1:
        print("   ⚠️  Generally NEGATIVE tone across articles")
    else:
        print("   ℹ️  Generally NEUTRAL tone across articles")
    
    avg_fog = df['FOG INDEX'].mean()
    print("\n💡 OVERALL READABILITY INTERPRETATION:")
    if avg_fog < 12:
        print("   ✅ Easy to read (High school level or below)")
    elif avg_fog < 16:
        print("   ℹ️  Moderate difficulty (College level)")
    else:
        print("   ⚠️  Difficult to read (Graduate level or above)")
    
    print("\n" + "="*100)
    print("\n✅ Full results saved in: Output_Data.xlsx")
    print("📁 Article texts saved in: extracted_articles/\n")

if __name__ == "__main__":
    view_results()