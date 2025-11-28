import os
import subprocess
import sys

def print_banner(text):
    """Print a nice banner"""
    print("\n" + "="*80)
    print(f"  {text}")
    print("="*80 + "\n")

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"📍 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, 
                              capture_output=True, text=True)
        print(f"✅ {description} - SUCCESS\n")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - FAILED")
        print(f"Error: {e.stderr}\n")
        return False

def check_file_exists(filename):
    """Check if a file exists"""
    if os.path.exists(filename):
        print(f"✅ Found: {filename}")
        return True
    else:
        print(f"❌ Missing: {filename}")
        return False

def main():
    """Main automation pipeline"""
    
    print_banner("🚀 WEB SCRAPING & TEXT ANALYSIS - COMPLETE PIPELINE")
    
    print_banner("Step 1: Checking Dependencies")
    
    required_packages = ['requests', 'beautifulsoup4', 'pandas', 'nltk', 'openpyxl']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package if package != 'beautifulsoup4' else 'bs4')
            print(f"✅ {package} installed")
        except ImportError:
            print(f"❌ {package} NOT installed")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("Installing missing packages...")
        run_command(f"pip install {' '.join(missing_packages)}", 
                   "Installing dependencies")
    
    print_banner("Step 2: Checking Input File")
    
    if not check_file_exists('Input.xlsx'):
        print("\n📝 Creating Input.xlsx with sample URLs...")
        run_command("python create_input_file.py", "Creating Input.xlsx")
    else:
        print("✅ Using existing Input.xlsx")
    
    print_banner("Step 3: Scraping and Analyzing Articles")
    
    if not run_command("python main.py", "Running web scraper and analyzer"):
        print("⚠️  Analysis completed with some errors (check logs above)")
    
    print_banner("Step 4: Verifying Outputs")
    
    output_exists = check_file_exists('Output_Data.xlsx')
    articles_exist = os.path.exists('extracted_articles') and \
                    len(os.listdir('extracted_articles')) > 0
    
    if articles_exist:
        article_count = len(os.listdir('extracted_articles'))
        print(f"✅ Found {article_count} extracted articles in extracted_articles/")
    else:
        print("⚠️  No articles found in extracted_articles/")
    
    if output_exists:
        print_banner("Step 5: Displaying Results")
        run_command("python view_results.py", "Generating formatted results")
    
    print_banner("🎉 ANALYSIS COMPLETE!")
    
    print("📊 Generated Files:")
    if output_exists:
        print(f"   ✅ Output_Data.xlsx - Analysis results")
    if articles_exist:
        print(f"   ✅ extracted_articles/ - {article_count} article(s)")
    
    print("\n📁 File Locations:")
    print(f"   • Input:  {os.path.abspath('Input.xlsx')}")
    if output_exists:
        print(f"   • Output: {os.path.abspath('Output_Data.xlsx')}")
    if articles_exist:
        print(f"   • Articles: {os.path.abspath('extracted_articles')}")
    
    print("\n🔍 Next Steps:")
    print("   1. Open Output_Data.xlsx to see analysis results")
    print("   2. Check extracted_articles/ folder for saved articles")
    print("   3. Run 'python view_results.py' for formatted view")
    print("   4. Edit Input.xlsx to analyze different URLs")
    
    print("\n" + "="*80 + "\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Process interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {str(e)}")
        sys.exit(1)