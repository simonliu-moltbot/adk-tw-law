import requests
from bs4 import BeautifulSoup

# Common Law Name to PCode Mapping (Ministry of Justice)
LAW_MAPPING = {
    "憲法": "A0000001",
    "中華民國憲法": "A0000001",
    "民法": "B0000001",
    "刑法": "C0000001",
    "中華民國刑法": "C0000001",
    "勞動基準法": "N0030001",
    "勞基法": "N0030001",
    "道路交通管理處罰條例": "K0040012",
    "道交條例": "K0040012",
    "消費者保護法": "J0170001",
    "消保法": "J0170001",
    "所得稅法": "G0340003",
    "個資法": "I0050021",
    "個人資料保護法": "I0050021",
}

def list_supported_laws() -> str:
    """
    列出目前支援查詢的台灣法律名稱。
    Returns a list of laws supported by this tool.
    """
    return ", ".join(sorted(LAW_MAPPING.keys()))

def get_law_content(law_name: str) -> str:
    """
    根據法律名稱查詢法條內容。
    Fetches the content of a specific law by its common name.
    
    Args:
        law_name: The name of the law (e.g., '憲法', '勞基法', '刑法').
        
    Returns:
        The text content of the law (excerpt), or an error message.
    """
    pcode = LAW_MAPPING.get(law_name)
    if not pcode:
        return f"錯誤：找不到法律 '{law_name}'。請使用 list_supported_laws() 查看支援列表。"

    url = f"https://law.moj.gov.tw/LawClass/LawAll.aspx?PCode={pcode}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Try to find the content container
        # The structure often has 'law-reg-content'
        content_div = soup.find('div', class_='law-reg-content')
        
        # Fallback for some pages
        if not content_div:
            content_div = soup.find('table', class_='law-reg-content')
            
        if not content_div:
            # Fallback 2: grab all text in 'law-content' id
            content_div = soup.find(id='law-content')
            
        if not content_div:
            return f"錯誤：無法從 {url} 解析內容。"
            
        text = content_div.get_text(separator="\n", strip=True)
        
        # Truncate if too long (Civil Code is huge)
        # 3000 chars is a safe starting point for a summary/excerpt
        if len(text) > 3000:
            excerpt = text[:3000] + "\n\n(內容過長，僅顯示前 3000 字... 請訪問連結查看全文)"
        else:
            excerpt = text
            
        return f"法律名稱: {law_name}\n資料來源: {url}\n\n{excerpt}"
        
    except Exception as e:
        return f"查詢失敗: {str(e)}"
