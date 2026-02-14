from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time

def scrape_smu_profile():
    """Scrape Dr. Michael Zhang's SMU faculty profile - IMPROVED"""
    print("🔍 Scraping SMU website...")
    
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
    
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    
    try:
        smu_url = "https://www.smu.ca/researchers/sobey/profiles/michael-zhang.html"
        print(f"📡 Accessing: {smu_url}")
        driver.get(smu_url)
        time.sleep(5)
        
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        
        interests = []
        papers = []
        
        # Extract all text content
        all_text = soup.get_text()
        
        # Look for research areas/interests keywords
        research_keywords = {
            'supply chain': 'Supply Chain Management',
            'operations research': 'Operations Research',
            'optimization': 'Optimization',
            'inventory': 'Inventory Management',
            'analytics': 'Business Analytics',
            'data': 'Data Analytics'
        }
        
        all_text_lower = all_text.lower()
        for keyword, formal_name in research_keywords.items():
            if keyword in all_text_lower and formal_name not in interests:
                interests.append(formal_name)
        
        # Look for publication/research sections
        headings = soup.find_all(['h2', 'h3', 'h4', 'strong', 'b'])
        for heading in headings:
            heading_text = heading.get_text().lower()
            if any(word in heading_text for word in ['publication', 'research', 'paper', 'article']):
                # Get the next few elements
                next_elem = heading.find_next()
                for _ in range(5):
                    if next_elem:
                        text = next_elem.get_text(strip=True)
                        if len(text) > 30 and len(text) < 300:
                            papers.append(text)
                        next_elem = next_elem.find_next()
        
        print(f"\n📊 SMU RESULTS:")
        print(f"   Interests: {interests}")
        print(f"   Research items: {len(papers)}")
        
        return {
            "interests": interests,
            "papers": papers[:3],
            "source": "SMU Website"
        }
        
    except Exception as e:
        print(f"❌ SMU error: {str(e)}")
        return {"interests": [], "papers": [], "source": "SMU (failed)"}
    finally:
        driver.quit()

def scrape_google_scholar():
    """Scrape Google Scholar profile - IMPROVED VERSION"""
    print("🔍 Scraping Google Scholar...")
    
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    
    try:
        scholar_url = "https://scholar.google.com/citations?user=3s1SfJ4AAAAJ&hl=en"
        print(f"📡 Accessing: {scholar_url}")
        driver.get(scholar_url)
        time.sleep(6)
        
        soup = BeautifulSoup(driver.page_source, 'html.parser')
        
        # Get name
        name = "Dr. Michael Zhang"
        name_elem = soup.find('div', id='gsc_prf_in')
        if name_elem:
            name = name_elem.get_text(strip=True)
            print(f"   ✓ Name: {name}")
        
        # Get affiliation  
        affiliation = "Saint Mary's University"
        aff_elem = soup.find('div', class_='gsc_prf_il')
        if aff_elem:
            affiliation = aff_elem.get_text(strip=True)
            print(f"   ✓ Affiliation: {affiliation}")
        
        # Get interests
        interests = []
        int_container = soup.find('div', id='gsc_prf_int')
        if int_container:
            int_links = int_container.find_all('a', class_='gsc_prf_inta')
            interests = [link.get_text(strip=True) for link in int_links]
            print(f"   ✓ Found {len(interests)} interests (Method A)")
        
        if not interests:
            int_links = soup.find_all('a', class_='gsc_prf_inta')
            interests = [link.get_text(strip=True) for link in int_links]
            print(f"   ✓ Found {len(interests)} interests (Method B)")
        
        # Get papers
        papers = []
        paper_table = soup.find('table', id='gsc_a_t')
        if paper_table:
            rows = paper_table.find_all('tr', class_='gsc_a_tr')
            for row in rows[:5]:
                title_link = row.find('a', class_='gsc_a_at')
                if title_link:
                    title = title_link.get_text(strip=True)
                    if title:
                        papers.append(title)
            print(f"   ✓ Found {len(papers)} papers (Method A)")
        
        if not papers:
            title_links = soup.find_all('a', class_='gsc_a_at')
            papers = [link.get_text(strip=True) for link in title_links[:5] if link.get_text(strip=True)]
            print(f"   ✓ Found {len(papers)} papers (Method B)")
        
        print(f"\n📊 SCHOLAR RESULTS:")
        print(f"   Interests: {interests}")
        print(f"   Papers: {papers[:2] if papers else 'None'}")
        
        return {
            "name": name,
            "affiliation": affiliation,
            "interests": interests,
            "papers": papers,
            "source": "Google Scholar"
        }
        
    except Exception as e:
        print(f"❌ Scholar error: {str(e)}")
        import traceback
        traceback.print_exc()
        return {
            "name": "Dr. Michael Zhang", 
            "affiliation": "Saint Mary's University",
            "interests": [], 
            "papers": [], 
            "source": "Scholar (failed)"
        }
    finally:
        driver.quit()

def research_michael_zhang():
    """
    Scrape BOTH SMU website and Google Scholar for comprehensive information
    """
    print("🔍 Starting comprehensive research on Dr. Michael Zhang...")
    print("="*60)
    
    # Scrape both sources
    scholar_data = scrape_google_scholar()
    smu_data = scrape_smu_profile()
    
    # Combine data intelligently
    all_interests = []
    all_papers = []
    
    # Prioritize real scraped data
    if scholar_data.get("interests"):
        all_interests.extend(scholar_data["interests"])
    if smu_data.get("interests"):
        all_interests.extend([i for i in smu_data["interests"] if i not in all_interests])
    
    if scholar_data.get("papers"):
        all_papers.extend(scholar_data["papers"])
    if smu_data.get("papers"):
        all_papers.extend([p for p in smu_data["papers"] if p not in all_papers])
    
    # Use fallback ONLY if we got nothing from either source
    if not all_interests:
        print("⚠️ No interests found - using educated fallback")
        all_interests = ["Supply Chain Management", "Operations Research", "Business Analytics"]
    
    if not all_papers:
        print("⚠️ No papers found - using educated fallback")
        all_papers = ["Research in supply chain optimization and analytics"]
    
    research_data = {
        "name": scholar_data.get("name", "Dr. Michael Zhang"),
        "affiliation": scholar_data.get("affiliation", "Saint Mary's University"),
        "interests": all_interests[:5],
        "recent_papers": all_papers[:3],
        "sources": f"{scholar_data['source']}, {smu_data['source']}"
    }
    
    print("="*60)
    print("✅ Research Complete!")
    print(f"   📝 Name: {research_data['name']}")
    print(f"   🏛️ Affiliation: {research_data['affiliation']}")
    print(f"   🔬 Interests ({len(research_data['interests'])}): {', '.join(research_data['interests'])}")
    print(f"   📄 Papers: {len(research_data['recent_papers'])}")
    print(f"   📡 Sources: {research_data['sources']}")
    print("="*60)
    
    return research_data